import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from asset_palette import correct_frame

class PaletteTest(unittest.TestCase):
    def color(self,rgb,profile,x=9,y=3):
        frame=[0]*1200;i=(y*20+x)*3;frame[i:i+3]=rgb
        result=correct_frame(frame,profile)
        self.assertEqual(len(result),1200)
        self.assertEqual(correct_frame(result,profile),result)
        self.assertTrue(all(v==0 for n,v in enumerate(result) if n not in range(i,i+3)))
        return result[i:i+3]
    def test_warm_yellow_but_preserve_other_hues(self):
        self.assertEqual(self.color([255,255,48],'gold'),[255,166,0])
        for rgb in ([0,0,0],[200,200,200],[255,245,210],[10,230,30],[20,70,255],[180,70,255],[126,95,15]):
            self.assertEqual(self.color(rgb,'gold'),rgb)
    def test_santa_red_not_face(self):
        self.assertEqual(self.color([214,48,40],'santa'),[214,0,0])
        self.assertEqual(self.color([214,48,40],'santa',y=8),[214,48,40])
    def test_tree_branches_and_candle_body(self):
        for profile in ('tree','flame'):
            self.assertEqual(self.color([255,255,48],profile,y=15),[255,255,48])
            self.assertEqual(self.color([255,255,48],profile,y=3),[255,166,0])
