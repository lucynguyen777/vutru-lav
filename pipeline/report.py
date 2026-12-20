"""Join editorial QA, technical evidence and episode priorities into CSV."""
from collections import Counter, defaultdict
import csv
import hashlib
import json

from engine.studio import component_id, NAMES
from pipeline.inventory import ROOT, workbook
from pipeline.studio import BUILD, fingerprint
from pipeline.media import MEDIA, cache

CODE={
    'PL':'assets/space.py#planet','AST':'assets/space.py#astro','EQ':'assets/hardware.py#hardware',
    'BIO':'assets/biology.py#biology','GEO':'assets/hardware.py#sample','GFX':'assets/graphics.py#diagram',
    'FX':'assets/effects.py#effects','SC':'scenes/sets.py#draw_set','CAM':'engine/camera.py#pose',
    'SFX':'assets/sound.py#synthesize',
}
LIMITS={
    'PL':('Bề mặt thủ tục, tỷ lệ sân khấu','Thêm bản đồ địa hình hoặc mô tả mức độ chắc chắn'),
    'AST':('Cấu trúc và trường hạt sơ đồ','Tăng chiều sâu, tương phản và mô hình đặc trưng'),
    'EQ':('Chi tiết kết cấu và tỷ lệ linh kiện giản lược','Đối chiếu sơ đồ nhà sản xuất rồi bổ sung hình học'),
    'BIO':('Phục dựng lớp hình thái đơn giản','Đối chiếu mẫu chuyên ngành và bổ sung giải phẫu theo taxon'),
    'GEO':('Mẫu dựng tổng hợp, vật liệu ít chi tiết','Thêm dấu vết phân loại và thước tỷ lệ kiểm chứng được'),
    'GFX':('Biểu đồ định tính hoặc dữ liệu tổng hợp','Tăng cỡ chữ và bổ sung trục, chú giải, dữ liệu nguồn'),
    'FX':('Hạt và nét vẽ thủ tục, chưa có thể tích','Điều chỉnh mật độ, ánh tán xạ và độ chuyển cảnh'),
    'SC':('Bài trí và vật liệu nền tảng','Tăng lớp chiều sâu và đối chiếu tỷ lệ với shot ưu tiên'),
    'CAM':('Chuyển động kiểm trên bối cảnh và khung thử','Kiểm vùng an toàn với các bố cục tập thật'),
    'SFX':('Chờ nghe trực tiếp để xác nhận chất âm','Nghe khớp cảnh, chỉnh EQ, gain và thời lượng'),
}
SPECIAL={
    'AST007':('Đĩa và cung sáng còn nét hạt','VT01: kiểm hướng vùng sáng và góc nhìn bằng mốc EHT'),
    'AST008':('Vùng sáng mô phỏng, thiếu hiệu ứng biến thiên','VT04: tách bóng và vật chất bồi tụ khỏi quỹ đạo S2'),
    'AST015':('Dải sao còn thưa và thiếu dải bụi','VT02/VT05: thêm cấu trúc đĩa nghiêng và hai nhánh bụi'),
    'AST018':('Màu giả lập, thiếu phép chiếu bản đồ quan sát','VT07: thêm một bản CMB có nguồn dữ liệu rõ'),
    'PL010':('Rãnh băng thủ tục','VT03: đưa vân băng có hướng và không lạm dụng hố'),
    'PL011':('Bề mặt băng sơ đồ','VT06: đánh dấu các rãnh ở cực nam làm điểm phát cột phun'),
    'PL024':('Hình thái và màu đều giả định','VT50: đưa biến thể giả định có chú giải'),
    'BIO001':('Hình thái LUCA chưa biết','VT33: ưu tiên nhánh di truyền chung và sơ đồ suy luận'),
    'GEO004':('Độ dày lớp tương đối, không theo tỷ lệ','VT03: ghi rõ lớp băng, nước và đá với khoảng bất định'),
    'GEO005':('Mặt cắt chưa để lộ đường đi của cột phun','VT06: bổ sung khe nứt và đường vận chuyển vật chất'),
    'SC001':('Cảnh minh họa, chưa căn phép chiếu EHT','VT01: tách rõ ảnh quan sát, vòng sáng và bóng'),
    'SC007':('Ảnh minh họa một kịch bản gặp gần','VT05: thêm quỹ đạo tiếp cận và đi lướt qua được gắn nhãn'),
    'SC017':('Độ dày các lớp chưa theo dữ liệu','VT03: dựng trình tự đi qua mặt băng và đại dương giả định'),
    'SC018':('Cột phun chưa gắn chi tiết địa hình cực nam','VT06: thêm dấu khe nứt và hướng tàu lấy mẫu'),
    'CAM018':('Chuyển bằng phối cảnh và dissolve','Dựng đường máy liên tục trên bề mặt cầu'),
    'CAM024':('Giả lập độ sâu trường ảnh bằng vùng nét 2D','Dùng bản đồ chiều sâu khi có cảnh quay phù hợp'),
    'CAM030':('Ảnh tham chiếu tổng hợp','Kiểm khớp với ảnh quan sát có quyền khi dựng tập'),
}
GRADE4=set('PL003 PL005 PL006 PL007 PL010 PL014 AST006 AST007 AST009 AST014 AST015 AST017 EQ001 EQ002 EQ005 EQ022 GEO004 GEO005 GEO008 GEO026 BIO008 BIO011 BIO025 BIO029 BIO030 BIO038 BIO042 BIO049 GFX001 GFX003 GFX004 GFX009 GFX010 GFX016 GFX017 GFX018 GFX020 GFX024 GFX030 GFX034 GFX035 FX003 FX007 FX013 FX015 FX017 FX020 SC001 SC006 SC014 SC016 SC017 SC018 SC024 SC025 SC032 SC037 SC045 SC049 SC052 SC055 SC058 SC069 SC070 SC072 SC076 SC086 CAM006 CAM007 CAM010 CAM011 CAM013 CAM014 CAM016 CAM020 CAM021 CAM025 CAM028 CAM029'.split())


def usage():
    _,episodes=workbook()
    by_asset=defaultdict(list)
    records={}
    for line in (ROOT/'scenes/episodes.tsv').read_text().splitlines():
        key, values=line.split('\t')
        if key in records:
            raise ValueError(key)
        keys=values.split()
        for item in keys:
            if item not in NAMES:
                raise ValueError((key,item))
            by_asset[item].append(key)
        records[key]=keys
    assert list(records)==list(episodes)
    return episodes,records,by_asset


def file_path(p):
    return str(p.relative_to(ROOT))


def write_csv(path,rows):
    with path.open('w', newline='',encoding='utf-8-sig') as stream:
        writer=csv.DictWriter(stream,fieldnames=list(rows[0]),lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def load_listening():
    path=ROOT/'qa/listening.csv'
    if not path.exists():
        return {}
    rows={}
    with path.open(encoding='utf-8-sig',newline='') as file:
        for row in csv.DictReader(file):
            key=row['id']
            assert component_id(key)[0]=='SFX' and key not in rows
            score=int(row['score'])
            assert 0<=score<=10 and row['notes'].strip()
            rows[key]=score,row['notes']
    return rows


def main():
    from scenes.sets import SETS
    from engine.camera import DURATION
    episodes,_,by_asset=usage()
    listening=load_listening()
    rows=[]
    manifests=[]
    tech={}
    for key,name in NAMES.items():
        group,n=component_id(key)
        visual=group!='SFX'
        clip=group=='CAM'
        issues,plan=SPECIAL.get(key,LIMITS[group])
        if group in ('CAM','SFX'):
            path,_,_,data=cache(key,'mp4' if clip else 'wav')
            if not data:
                raise ValueError(f'Cần tạo lại bằng chứng: {key}')
        else:
            path=BUILD/f'{key}.png'
            data=json.loads(path.with_suffix('.json').read_text())
            assert data['inputs']==fingerprint(key),key
            assert hashlib.sha256(path.read_bytes()).hexdigest()==data['sha256'],key
        tech[key]=data
        if group=='SFX':
            evidence=f'qa/SFX-analysis-{(n-1)//10+1:02d}.jpg'
            listen=f'qa/SFX-listen-{(n-1)//10+1:02d}.mp3'
            score,notes=listening.get(key,('',''))
            status='HOLD_LISTEN' if score=='' else ('PASS' if score>=3 else 'FAIL')
            review=notes or 'Phổ và dạng sóng đã xem; chưa nghe trực tiếp'
        elif clip:
            evidence=f'qa/CAM-motion-{(n-1)//10+1:02d}.jpg'
            listen=''
            score=4 if key in GRADE4 else 3
            review='Đã xem ba mốc và kiểm chuỗi khung hình'
            status='PASS'
        else:
            evidence=f'qa/{group}-{(n-1)//20+1:02d}.jpg'
            listen=''
            score=4 if key in GRADE4 else 3
            review='Đã xem ảnh thử và kiểm nội dung theo ID'
            status='PASS'
        assert (ROOT/evidence).is_file(),evidence
        linked=' '.join(by_asset[key])
        rows.append(dict(id=key,name_vi=name,category=group,implementation=CODE[group],
                         local_artifact=file_path(path),github_evidence=evidence,listen_preview=listen,
                         qa_score=score,technical_score=3 if not visual else score,status=status,issues=issues,
                         upgrade_plan=plan,qa_review=review,episodes=linked,sha256=data['sha256']))
        props=' '.join(v[0] for v in SETS[n-1].props) if group=='SC' else ''
        boards=' '.join(f'GFX{i:03d}' for i in SETS[n-1].board) if group=='SC' else ''
        space=SETS[n-1].space if group=='SC' else ''
        duration=(DURATION[n-1] if clip else data.get('duration',''))
        manifests.append(dict(id=key,title=name,implementation=CODE[group],stage_unit='đơn vị sân khấu' if visual else 's',
            space=space,props=props,graphics=boards,default_camera='Stage' if group=='SC' else '',
            duration_seconds=duration,sample_rate=data.get('sample_rate',''),true_peak_dbtp=data.get('true_peak_dbtp',''),
            origin='Tạo thủ tục trong repo',source_reference='docs/SOURCES.md',rights='docs/LICENSES.md',
            representation='Tái dựng bằng mã' if visual else 'SFX tổng hợp, không phải chuyển âm dữ liệu',
            resolution='Ảnh thử 448 × 252' if not clip and visual else '',episodes=linked,evidence=evidence,qa=status))
    write_csv(ROOT/'MASTER_ASSET_QA.csv',rows)
    write_csv(ROOT/'assets/manifest.csv',[row for row in manifests if component_id(row['id'])[0] not in ('SC','CAM')])
    write_csv(ROOT/'scenes/manifest.csv',[row for row in manifests if component_id(row['id'])[0] in ('SC','CAM')])
    (ROOT/'qa/technical.json').write_text(json.dumps(tech,ensure_ascii=False,separators=(',',':'))+'\n')
    print(dict(Counter(r['status'] for r in rows)))
    for group in CODE:
        values=[r for r in rows if r['category']==group]
        print(group,len(values),dict(Counter(r['qa_score'] for r in values)))
    sfx=[tech[k] for k in tech if k.startswith('SFX')]
    print(f'SFX dBTP: {min(v["true_peak_dbtp"] for v in sfx)} đến {max(v["true_peak_dbtp"] for v in sfx)}')
    print(f'Đã ánh xạ {len(episodes)} tập')


if __name__=='__main__':
    main()
