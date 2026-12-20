"""Read the canonical foundation IDs and the five workbook sheets."""
import re
from pathlib import Path

from openpyxl import load_workbook

ROOT = Path(__file__).resolve().parents[1]
TOTALS = dict(PL=40, AST=35, EQ=25, BIO=60, GEO=35, GFX=35, FX=20, SC=90, CAM=30, SFX=40)
ALIASES = {
    'vi khuẩn và cổ khuẩn minh họa riêng (2 ID)': ['Vi khuẩn', 'Cổ khuẩn'],
    'TRAPPIST-1 b/c/d/e/f/g/h (7 ID)': [f'TRAPPIST-1 {p}' for p in 'bcdefgh'],
}


def inventory():
    items = {}
    for line in (ROOT / 'AGENTS.md').read_text().splitlines():
        match = re.match(r'\| ([A-Z]+)(\d+)–[A-Z]+(\d+) \|', line)
        if not match or match[1] not in TOTALS:
            continue
        prefix, first, last = match.groups()
        names = []
        column = line.split('|')[-2].strip().rstrip('.')
        if column.startswith('Mặt Trời được'):
            column = column.split('gồm ', 1)[1]
        for value in column.split('; ' if '; ' in column else ', '):
            names.extend(ALIASES.get(value, [value]))
        numbers = range(int(first), int(last) + 1)
        if len(names) != len(numbers):
            raise ValueError((prefix, first, last, names))
        for n, name in zip(numbers, names, strict=True):
            key = f'{prefix}{n:03d}'
            if key in items:
                raise ValueError(key)
            items[key] = name[0].upper() + name[1:]
    assert set(items) == {f'{p}{n:03d}' for p, count in TOTALS.items() for n in range(1, count + 1)}
    return dict(sorted(items.items()))


def workbook():
    book = load_workbook(ROOT / 'Phong-Lab-Vu-Tru-50-video-dai.xlsx', read_only=True, data_only=True)
    try:
        sheets = {s.title: list(s.values) for s in book}
    finally:
        book.close()
    assert list(sheets) == ['50 video', 'Đề cương', 'SEO video', 'SEO kênh', 'vidIQ']
    episode_ids = [f'VT{i:02d}' for i in range(1, 51)]
    episode_tables = []
    for name in list(sheets)[:3]:
        rows = {r[1]: r for r in sheets[name] if r[1] in episode_ids}
        assert list(rows) == episode_ids
        episode_tables.append(rows)
    minutes = [r[6] for r in episode_tables[0].values()]
    assert [sum(minutes[a:b]) for a, b in [(0,10),(10,20),(20,30),(30,50)]] == [96,179,322,996]
    return sheets, {key: [table[key] for table in episode_tables] for key in episode_ids}


if __name__ == '__main__':
    entries = inventory()
    sheets, episodes = workbook()
    print(f'{len(entries)} ID; {len(episodes)} tập; {sum(r[0][6] for r in episodes.values())} phút')
    for name, rows in sheets.items():
        print(f'{name}: {len(rows)} hàng')
