"""Read-only PIL text preflight for still asset previews (no scores changed).

Use an isolated CLI process: trace uses temporary monkey patches of Pillow
during rendering. It measures text bounds, not contrast, visual content, or
film crops. Insets are project conventions, not platform guarantees.
"""
import argparse
from collections import defaultdict
from contextlib import contextmanager
from dataclasses import asdict, dataclass, replace
from itertools import combinations
import inspect
import json
from unittest.mock import patch

from PIL import Image, ImageDraw


FORMATS = {
    '16:9': ((1280,720),(.04,.04,.04,.035)),
    '9:16': ((720,1280),(.055,.06,.055,.065)),
}
# Hints only. Approximate collision threshold excludes incidental edge contact.
MIN_SHARED_PIXELS=6
MIN_SHARED_FRACTION=.08


@dataclass(frozen=True)
class TextBox:
    text: str
    rect: tuple[float,float,float,float]
    clipped_in_composite: bool=False

    def shifted(self,x,y):
        a,b,c,d=self.rect
        return replace(self,rect=(a+x,b+y,c+x,d+y))

    def scaled(self,x,y):
        a,b,c,d=self.rect
        return replace(self,rect=(a*x,b*y,c*x,d*y))


def edges(rect,container,tolerance=1):
    l,t,r,b=rect
    x,y,u,v=container
    return tuple(label for label,out in zip(('left','top','right','bottom'),
                 (l<x-tolerance,t<y-tolerance,r>u+tolerance,b>v+tolerance)) if out)


def intersect(a,b):
    return (max(a[0],b[0]),max(a[1],b[1]),min(a[2],b[2]),min(a[3],b[3]))


def area(a):
    return max(0.,a[2]-a[0])*max(0.,a[3]-a[1])


def audit(records,size,insets):
    width,height=size
    left,top,right,bottom=insets
    frame=(0,0,width,height)
    zone=(width*left,height*top,width*(1-right),height*(1-bottom))
    issues=[]
    for i,item in enumerate(records):
        clipped=edges(item.rect,frame)
        unsafe=edges(item.rect,zone)
        if clipped or item.clipped_in_composite:
            issues.append(dict(kind='clipped',index=i,edges=clipped,source_cut=item.clipped_in_composite))
        elif unsafe:
            issues.append(dict(kind='outside_safe_area',index=i,edges=unsafe))
    for (i,a),(j,b) in combinations(enumerate(records),2):
        # Identical shadow/overlay passes are not distinct labels.
        if a.text==b.text and sum(abs(x-y) for x,y in zip(a.rect,b.rect))<=8:
            continue
        shared=intersect(a.rect,b.rect)
        smaller=min(area(a.rect),area(b.rect))
        if smaller<=0 or shared[2]-shared[0]<MIN_SHARED_PIXELS or shared[3]-shared[1]<3:
            continue
        fraction=area(shared)/smaller
        if fraction>=MIN_SHARED_FRACTION:
            issues.append(dict(kind='text_overlap',index=i,other=j,overlap=round(fraction,4)))
    return dict(size=size,insets=insets,safe_rect=zone,boxes=[asdict(r) for r in records],issues=issues)


@contextmanager
def trace_text():
    """Trace text, simple image paste/crop/resize only. Never use for concurrent renders."""
    records=defaultdict(list)
    keep={}
    metrics_skipped=[]
    original_text=ImageDraw.ImageDraw.text
    original_paste=Image.Image.paste
    original_resize=Image.Image.resize
    original_crop=Image.Image.crop
    sig=inspect.signature(original_text)
    supported=set(inspect.signature(ImageDraw.ImageDraw.textbbox).parameters)-{'self','xy','text'}

    def items(image):
        if image is None:
            return []
        keep[id(image)]=image  # avoid id reuse while tracing
        return records[id(image)]

    def text(draw,xy,phrase,*args,**kwargs):
        if isinstance(phrase,(str,bytes)) and phrase.strip():
            try:
                bind=sig.bind(draw,xy,phrase,*args,**kwargs)
                style={k:v for k,v in bind.arguments.items() if k in supported}
                style.update({k:v for k,v in bind.arguments.get('kwargs',{}).items() if k in supported})
                bbox=tuple(draw.textbbox(xy,phrase,**style))
                value=phrase.decode('utf-8','replace') if isinstance(phrase,bytes) else phrase
                if area(bbox)>0:
                    items(getattr(draw,'_image',None)).append(TextBox(value,bbox))
            except (TypeError, ValueError, AttributeError):
                metrics_skipped.append(str(phrase)[:140])
        return original_text(draw,xy,phrase,*args,**kwargs)

    def paste(dest,src,box=None,mask=None):
        rv=original_paste(dest,src,box,mask)
        if isinstance(src,Image.Image) and mask is None:
            pt=(0,0) if box is None else box
            if isinstance(pt,(tuple,list)) and len(pt) in (2,4):
                x,y=pt[:2]
                items(dest).extend(r.shifted(x,y) for r in list(items(src)))
        return rv

    def cropped(src,result,box):
        x,y,u,v=box
        for rec in items(src):
            im=intersect(rec.rect,box)
            if area(im)>0:
                items(result).append(replace(rec.shifted(-x,-y),
                                            clipped_in_composite=rec.clipped_in_composite or area(im)<area(rec.rect)))

    def crop(src,box=None):
        out=original_crop(src,box)
        cropped(src,out,box or (0,0,*src.size))
        return out

    def resize(src,size,resample=None,box=None,reducing_gap=None):
        out=original_resize(src,size,resample,box,reducing_gap)
        if box is None:
            a=list(items(src))
            factors=(size[0]/src.width,size[1]/src.height)
            items(out).extend(r.scaled(*factors) for r in a)
        else:
            x,y,u,v=box
            for rec in list(items(src)):
                im=intersect(rec.rect,box)
                if area(im)>0:
                    r=rec.shifted(-x,-y).scaled(size[0]/(u-x),size[1]/(v-y))
                    items(out).append(replace(r,clipped_in_composite=rec.clipped_in_composite or area(im)<area(rec.rect)))
        return out

    with patch.object(ImageDraw.ImageDraw,'text',text), patch.object(Image.Image,'paste',paste), \
         patch.object(Image.Image,'crop',crop), patch.object(Image.Image,'resize',resize):
        yield items,metrics_skipped


def preflight(key,layout,time=.4):
    from engine.studio import render
    size,insets=FORMATS[layout]
    with trace_text() as (items,skipped):
        image=render(key,size,time)
    return dict(id=key,layout=layout,time=time,unsupported_text_metrics=skipped,
                **audit(items(image),size,insets))


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('ids',nargs='+',help='Asset IDs')
    parser.add_argument('--layout',choices=(*FORMATS,'both'),default='both')
    parser.add_argument('--time',type=float,default=.4)
    parser.add_argument('--strict',action='store_true',help='Nonzero exit on findings; not used by default')
    args=parser.parse_args()
    layouts=FORMATS if args.layout=='both' else [args.layout]
    batch=[preflight(key,f,args.time) for key in args.ids for f in layouts]
    print(json.dumps(batch,indent=2,ensure_ascii=False))
    return int(args.strict and bool(any(result['issues'] or result['unsupported_text_metrics'] or not result['boxes']
                                        for result in batch)))


if __name__=='__main__':
    raise SystemExit(main())
