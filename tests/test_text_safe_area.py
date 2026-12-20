"""Unit and render evidence for the optional text-safe-area QA pass."""
import unittest

from PIL import Image,ImageDraw

from assets.spectra_vt17_qa import CARBON
from engine.canvas import font
from engine.studio import render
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

    def test_clipped_child_pixels_do_not_reappear_after_paste(self):
        with trace_text() as (boxes,skipped):
            src=Image.new('RGB',(80,50))
            ImageDraw.Draw(src).text((65,6),'Cut text',font=font(18),fill='white')
            frame=Image.new('RGB',(250,120))
            frame.paste(src,(34,24))
            box=boxes(frame)[0]
            report=audit(boxes(frame),frame.size,(.05,.05,.05,.05))
            self.assertEqual(report['issues'],[dict(kind='clipped',index=0,edges=(),source_cut=True)])
            self.assertGreater(box.rect[2],114)
            self.assertEqual(box.visible[2],114)
            self.assertFalse(skipped)

    def test_intermediate_canvas_clip_survives_crop_resize_and_reposition(self):
        with trace_text() as (boxes,_):
            src=Image.new('RGB',(100,60))
            ImageDraw.Draw(src).text((4,5),'Missing start',font=font(20),fill='white')
            middle=Image.new('RGB',(115,70))
            middle.paste(src,(-20,5))
            self.assertEqual(boxes(middle)[0].visible[0],0)
            selected=middle.crop((0.4,0.4,99.6,60.1)).resize((200,120),box=(0,0,100,60))
            frame=Image.new('RGB',(400,250))
            frame.paste(selected,(60,40,260,160))
            b=boxes(frame)[0]
            self.assertEqual(b.visible[0],60)
            self.assertLess(b.rect[0],60)
            self.assertTrue(b.clipped_in_composite)
            self.assertEqual([i['kind'] for i in audit(boxes(frame),frame.size,(0,0,0,0))['issues']],
                             ['clipped'])

    def test_clipped_offscreen_fragments_do_not_create_ghost_overlap(self):
        a=TextBox('first',(0,12,60,44)).bounded((0,0,20,100))
        b=TextBox('second',(21,12,79,44))
        report=audit([a,b],(100,100),(0,0,0,0))
        self.assertEqual([i['kind'] for i in report['issues']],['clipped'])

    def test_gfx008_wavelength_tick_row_is_free_of_leader_pixels(self):
        for size in ((1280,720),(720,1280)):
            with self.subTest(size=size), trace_text() as (boxes,_):
                preview=render('GFX008',size,.4)
                tick=next(x for x in boxes(preview) if x.text=='10⁻⁶')
                bounds=tuple(round(pos) for pos in tick.rect)
                pixels=preview.load()
                self.assertFalse(any(pixels[x,y]==CARBON
                                     for x in range(bounds[0],bounds[2])
                                     for y in range(bounds[1],bounds[3])))

    def test_live_preview_inspects_real_labels_without_fake_clipping(self):
        for ratio in ('16:9','9:16'):
            result=preflight('GFX008',ratio)
            self.assertGreaterEqual(len(result['boxes']),20)
            self.assertTrue(all(x['kind']=='outside_safe_area' for x in result['issues']))
            self.assertFalse(result['unsupported_text_metrics'])


if __name__=='__main__':
    unittest.main()
