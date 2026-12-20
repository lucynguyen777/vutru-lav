"""Unit and render evidence for the optional text-safe-area QA pass."""
import unittest

from PIL import Image,ImageDraw

from engine.canvas import font
from pipeline.text_safe_area import TextBox,audit,preflight,trace_text


class TextSafeAreaTest(unittest.TestCase):
    def test_bad_and_safe_rectangles_are_separate(self):
        a=TextBox('A',(26,32,98,77))
        b=TextBox('B',(47,41,102,79))
        c=TextBox('C',(-2,70,10,95))
        d=TextBox('D',(108,12,129,21))
        box=audit([a,b,c,d],(134,100),(.10,.10,.10,.10))
        self.assertEqual([i['kind'] for i in box['issues']],
                         ['clipped','outside_safe_area','text_overlap'])
        self.assertEqual(box['issues'][2]['other'],1)

    def test_pillow_metrics_capture_anchor_stroke_and_composition(self):
        with trace_text() as (boxes,skipped):
            src=Image.new('RGB',(300,150))
            draw=ImageDraw.Draw(src)
            draw.text((151,54),'Vũ Trụ',anchor='mm',font=font(28),stroke_width=2,fill='white')
            box=draw.textbbox((151,54),'Vũ Trụ',anchor='mm',font=font(28),stroke_width=2)
            self.assertEqual(boxes(src)[0].rect,box)
            part=src.crop((140,16,242,119)).resize((204,206))
            frame=Image.new('RGB',(300,210))
            frame.paste(part,(22,4))
            caption=boxes(frame)[0]
            self.assertEqual(caption.rect,tuple((q-(140 if i%2==0 else 16))*2+(22 if i%2==0 else 4)
                                                for i,q in enumerate(box)))
            self.assertTrue(caption.clipped_in_composite)
            self.assertFalse(skipped)
        self.assertEqual(boxes(Image.new('RGB',(300,210))),[])

    def test_live_preview_inspects_real_labels_without_fake_clipping(self):
        for ratio in ('16:9','9:16'):
            result=preflight('GFX008',ratio)
            self.assertGreaterEqual(len(result['boxes']),20)
            self.assertTrue(all(x['kind']=='outside_safe_area' for x in result['issues']))
            self.assertFalse(result['unsupported_text_metrics'])


if __name__=='__main__':
    unittest.main()
