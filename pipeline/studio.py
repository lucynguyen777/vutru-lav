"""Render individual evidence, run resumable batches and assemble QA sheets."""
import argparse
import hashlib
import itertools
import json
import os
from pathlib import Path
from time import perf_counter

import numpy as np
from PIL import Image, ImageDraw

from engine.canvas import font
from engine.studio import BENNU_LABELS, EXPEDITION_LABELS, STELLAR_LABELS, TRAPPIST_LABELS, NAMES, component_id, render
from pipeline.inventory import ROOT

BUILD = ROOT / 'build' / 'foundation'
SIZE = (448,252)


def fingerprint(key):
    prefix, _ = component_id(key)
    asset_modules = {'PL':'space','AST':'space','EQ':'hardware','GEO':'hardware',
                     'BIO':'biology','FX':'effects','GFX':'graphics','SFX':'sound'}
    if prefix=='SFX':
        files=['assets/sound.py']
    else:
        files=['engine/canvas.py','engine/studio.py','pipeline/studio.py']
        if key in ('SC060','AST002','SC010','AST012','GFX013'):
            files.append('assets/vt47_50_qa.py')
        if key in ('PL014','SC037','FX015','GEO030','BIO008'):
            files.extend(['assets/vt45_46_qa.py','assets/vt44_45_qa.py'])
        if key in ('SC026','FX008','PL013','CAM030','SC027'):
            files.append('assets/vt44_45_qa.py')
        if key in ('GEO003','SC082','EQ013','FX003','AST020'):
            files.append('assets/vt41_43_qa.py')
        if key=='FX007':
            files.append('assets/atmosphere_limb_qa.py')
        if key in ('BIO025','BIO056','BIO057','BIO058','BIO059','BIO060'):
            files.append('assets/hominin_vt39_qa.py')
        if prefix in ('CAM','SC'):
            files.append('scenes/sets.py')
            files.extend(str(p.relative_to(ROOT)) for p in ROOT.glob('assets/*.py') if p.stem!='sound')
            if prefix=='CAM':
                files.append('engine/camera.py')
        else:
            files.append(f'assets/{asset_modules[prefix]}.py')
            if key in ('BIO001','BIO004','BIO026'):
                files.append('assets/microbes_vt13_33.py')
            if key in ('GFX015','GFX029'):
                files.append('assets/science_maps_vt28_33.py')
            if key in ('BIO021','BIO023','BIO024','BIO051'):
                files.extend(['assets/aves_vt36_qa.py','assets/whale_vt19_qa.py'])
            if key in ('PL010','GEO004'):
                files.append('assets/europa.py')
            if key in ('PL001','PL002','PL003','PL004'):
                files.append('assets/inner_planet_qa.py')
            if prefix=='EQ' and key in ('EQ001','EQ002','EQ004','EQ005','EQ006'):
                files.append('assets/space_gear_qa.py')
            if key in EXPEDITION_LABELS:
                files.extend(['assets/space_gear_qa.py','assets/vlti_gear_qa.py'])
            if key in ('PL005','PL006','PL012'):
                files.append('assets/giants_qa.py')
            if key=='AST008':
                files.extend(['assets/sgr_a.py','assets/m87.py','assets/andromeda.py'])
            if key in ('PL011','FX009','GEO005'):
                files.append('assets/enceladus_qa.py')
            if key in ('AST018','AST019','GFX002'):
                files.append('assets/early_universe_qa.py')
            if key in ('EQ007','EQ008','EQ020','EQ021','EQ022'):
                files.extend(['assets/civil_orbiters_qa.py','assets/space_gear_qa.py'])
            if key in ('EQ012','PL023','PL024'):
                files.append('assets/astronomy_vt34_35_qa.py')
            if key in ('FX001','FX006'):
                files.append('assets/interstellar_vt37_qa.py')
            if key in ('GFX021','GFX022','GFX026'):
                files.extend(['assets/maps_scales_vt31.py','assets/galaxy_pair.py','assets/stellar_views.py'])
            if key in ('FX016','GEO031','GFX027'):
                files.append('assets/snowball_vt26_qa.py')
            if key in ('AST009','GFX017'):
                files.append('assets/merger_vt27_qa.py')
            if key in ('BIO014','BIO015','BIO016'):
                files.extend(['assets/devonian_vt29_qa.py','assets/whale_vt19_qa.py'])
            if key in ('EQ011','GFX020','GFX028','GFX034'):
                files.extend(['assets/observatory_vt27_30.py','assets/stellar_views.py'])
            if key in ('GEO012','BIO010','BIO011','BIO012'):
                files.append('assets/ediacara_vt23_qa.py')
            if key in ('AST006','AST026'):
                files.append('assets/neutron_vt24_qa.py')
            if key in ('EQ014','GFX009'):
                files.extend(['assets/transit_vt25_qa.py','assets/space_gear_qa.py'])
            if key in ('BIO053','GEO033','GFX035'):
                files.append('assets/exhibit_vt16_22.py')
            if key in ('PL018','PL019','PL020','PL021','PL022'):
                files.extend(['assets/trappist_outer_qa.py','assets/trappist_qa.py','assets/stellar_views.py'])
            if key in ('GEO013','GFX016','BIO017','BIO018','BIO019','BIO020'):
                files.append('assets/whale_vt19_qa.py')
            if key in ('AST011','GFX033'):
                files.append('assets/supernova_vt20_qa.py')
            if key in ('GFX018','GFX024','PL009'):
                files.extend(['assets/moon_hubble.py','assets/stellar_views.py'])
            if key in ('GFX008','GFX010'):
                files.append('assets/spectra_vt17_qa.py')
            if key in ('FX017','GEO008','GEO029'):
                files.append('assets/kpg_geology_qa.py')
            if key=='GFX025':
                files.extend(['assets/venus_mercury_qa.py','assets/mars_vt08_qa.py'])
            if key in TRAPPIST_LABELS:
                files.extend(['assets/trappist_qa.py','assets/stellar_views.py'])
            if key=='AST028':
                files.append('assets/stellar_hole_qa.py')
            if key=='GEO009':
                files.append('assets/geology_vt13_qa.py')
            if key in ('FX011','GEO006'):
                files.extend(['assets/titan_atmosphere_qa.py','assets/mars_vt08_qa.py'])
            if key in STELLAR_LABELS:
                files.append('assets/stellar_views.py')
            if key in BENNU_LABELS:
                files.extend(['assets/bennu_qa.py','assets/space_gear_qa.py'])
            if key in ('GEO001','GEO007'):
                files.append('assets/mars_vt08_qa.py')
            if key=='FX018':
                files.append('assets/lensing_qa.py')
            if key=='FX012':
                files.append('assets/titan_shore.py')
            if key in ('AST035','GFX019'):
                files.extend(['assets/reference_views.py','assets/galaxy_pair.py'])
            if key in ('AST014','GFX005'):
                files.append('assets/galaxy_pair.py')
            if key=='AST015':
                files.append('assets/andromeda.py')
            if key=='AST007':
                files.append('assets/m87.py')
            if prefix in ('EQ','GEO','FX'):
                files.append('assets/space.py')
    digest = hashlib.sha256(key.encode())
    for f in sorted(files):
        digest.update((ROOT/f).read_bytes())
    digest.update(NAMES[key].encode())
    return digest.hexdigest()


def atomic_image(image, path):
    temp = path.with_name(path.stem + '.part' + path.suffix)
    image.save(temp)
    os.replace(temp,path)


def run_item(key, target, size=SIZE):
    target.mkdir(parents=True, exist_ok=True)
    prefix, n = component_id(key)
    path = target / f'{key}.png'
    metrics = target / f'{key}.json'
    revision = fingerprint(key)
    try:
        old = json.loads(metrics.read_text())
        if old['inputs']==revision and old['size']==list(size) and hashlib.sha256(path.read_bytes()).hexdigest()==old['sha256']:
            return old
    except (OSError, ValueError, KeyError):
        pass
    start = perf_counter()
    image = render(key,size)
    image.verify()
    array = np.asarray(image)[:int(size[1]*.817)]
    spread = float(array.std(axis=(0,1)).mean())
    unique = len(np.unique(array.reshape(-1,3),axis=0))
    if spread < 4 or unique < 52:
        raise ValueError(f'{key}: nội dung hình quá đồng nhất ({spread:.2f}, {unique})')
    atomic_image(image,path)
    result = dict(id=key,engine='CPU Pillow/NumPy',size=list(size),time=.4,seed=n+73,inputs=revision,
                  seconds=round(perf_counter()-start,4),spread=round(spread,2),colors=unique,
                  sha256=hashlib.sha256(path.read_bytes()).hexdigest(),file=path.name)
    tmp = metrics.with_suffix('.part')
    tmp.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    os.replace(tmp,metrics)
    return result


def sheets(keys, source, target, title):
    target.mkdir(parents=True,exist_ok=True)
    for index in itertools.count(1):
        group = list(itertools.islice(keys,20))
        if not group:
            return
        tiles = (270,152)
        sheet = Image.new('RGB',(tiles[0]*4,34+tiles[1]*((len(group)+3)//4)),(14,24,40))
        ImageDraw.Draw(sheet).text((12,7),f'{title}  ·  {group[0]}–{group[-1]}',
                                   fill=(216,235,247),font=font(17,True))
        for i,key in enumerate(group):
            with Image.open(source/f'{key}.png') as im:
                sheet.paste(im.resize(tiles,Image.Resampling.LANCZOS),((i%4)*tiles[0],34+(i//4)*tiles[1]))
        atomic_image(sheet,target/f'{title}-{index:02d}.jpg')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command',required=True)
    single = sub.add_parser('render')
    single.add_argument('id',choices=sorted(NAMES))
    single.add_argument('--width',type=int,default=448)
    batch = sub.add_parser('batch')
    batch.add_argument('prefix',nargs='+')
    batch.add_argument('--sheets',type=Path)
    args = parser.parse_args()
    if args.command=='render':
        if args.width < 240:
            parser.error('--width phải từ 240')
        target=BUILD if args.width==SIZE[0] else BUILD/'renders'/str(args.width)
        print(json.dumps(run_item(args.id,target,(args.width,args.width*9//16)),ensure_ascii=False))
        return
    failures = []
    for prefix in args.prefix:
        keys = [key for key in NAMES if component_id(key)[0]==prefix]
        if not keys:
            parser.error(f'Nhóm chưa biết: {prefix}')
        good = []
        for key in keys:
            try:
                run_item(key,BUILD)
                good.append(key)
            except (OSError,ValueError,RuntimeError) as error:
                failures.append(f'{key}: {error}')
        if args.sheets:
            sheets(iter(good),BUILD,args.sheets,prefix)
        print(f'{prefix} {len(good)}/{len(keys)} đã render/kiểm kỹ thuật',flush=True)
    if failures:
        parser.exit(1,'\n'.join(failures)+'\n')


if __name__=='__main__':
    main()
