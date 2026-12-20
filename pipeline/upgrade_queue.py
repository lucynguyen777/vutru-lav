"""Read-only queue for all 410 foundation assets and evidence-backed regrades."""
import argparse
import csv
import json
from collections import Counter
from pathlib import Path

from pipeline.inventory import ROOT


def read(path):
    with path.open(encoding='utf-8-sig',newline='') as f:
        return list(csv.DictReader(f))


def queue(root=ROOT):
    rows=read(root/'MASTER_ASSET_QA.csv')
    if len(rows)!=410 or len({r['id'] for r in rows})!=410:
        raise ValueError('Exactly 410 unique baseline IDs are required')
    revisions=read(root/'qa/ASSET_UPGRADES.csv')
    latest={}
    for r in revisions:
        path=Path(r['evidence'])
        if path.is_absolute() or '..' in path.parts or not (root/path).is_file():
            raise ValueError(f'Evidence missing/invalid: {r["id"]}')
        if int(r['review_score']) not in range(11):
            raise ValueError(f'Invalid score: {r["id"]}')
        latest[r['id']]=r
    if set(latest)-{r['id'] for r in rows}:
        raise ValueError('Unknown upgrade ID')
    usage={}
    for line in (root/'scenes/episodes.tsv').read_text().splitlines():
        episode,codes=line.split('\t')
        for code in codes.split():
            usage.setdefault(code,int(episode[2:]))
    category_order=['CAM','SC','FX','AST','PL','EQ','GEO','GFX','BIO','SFX']
    work=[]
    for r in rows:
        key=r['id']; proof=latest.get(key,{})
        score=int(proof['review_score']) if proof else None
        status=proof.get('status', 'HOLD_LISTEN' if r['category']=='SFX' else 'QUEUED')
        evidence_valid = status in ('PROTOTYPE_VISUAL_REVIEWED','PROTOTYPE_AUDIO_LISTENED')
        if status=='PROTOTYPE_VISUAL_REVIEWED' and r['category']=='SFX':
            raise ValueError(f'Audio requires listening: {key}')
        if status=='PROTOTYPE_AUDIO_LISTENED' and r['category']!='SFX':
            raise ValueError(f'Status not appropriate: {key}')
        verified = bool(evidence_valid and score is not None and score>=5)
        work.append(dict(id=key,name=r['name_vi'],group=r['category'],earliest_episode=usage.get(key),
                         baseline_score=r['qa_score'] or None,review_score=score,
                         status=status,verified_target=verified,evidence=proof.get('evidence','')))
    return sorted(work,key=lambda r:(r['earliest_episode'] or 99,category_order.index(r['group']),r['id']))


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--limit',type=int,default=12)
    p.add_argument('--json',type=Path)
    a=p.parse_args()
    if a.limit<0:
        p.error('limit must be nonnegative')
    rows=queue()
    if a.json:
        out=a.json.resolve()
        if out.is_relative_to(ROOT) and not out.is_relative_to(ROOT/'build'):
            p.error('Within repo, place generated queue only inside build/')
        out.parent.mkdir(parents=True,exist_ok=True)
        out.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
    count=Counter(r['status'] for r in rows)
    print('410 IDs; >=5 verified:',sum(r['verified_target'] for r in rows),dict(sorted(count.items())))
    for r in [r for r in rows if not r['verified_target']][:a.limit]:
        episode=f'VT{r["earliest_episode"]:02d}' if r['earliest_episode'] else 'backlog'
        print(r['id'],episode,r['status'],r['name'])


if __name__=='__main__':
    main()
