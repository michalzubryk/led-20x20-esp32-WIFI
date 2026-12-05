import json,sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from app import validate_shape
from render import frame_index,render,DEFAULT
import test_app
ROOT=Path(__file__).resolve().parents[1]
class TimingTest(unittest.TestCase):
 def test_new_year_timeline(self):
  shape=json.loads((ROOT/'newyear/shapes.json').read_text())[0]
  validate_shape(shape);self.assertEqual(sum(shape['durationsMs']),17000)
  for n in range(11):
   self.assertEqual(frame_index(shape,n),n)
   self.assertEqual(frame_index(shape,n+.999),n)
  for t,index in [(11,11),(12.999,11),(13,12),(13.2,13),(16.999,31),(17,0)]:
   self.assertEqual(frame_index(shape,t),index)
  c={**DEFAULT,'mode':'custom','shapeId':'x','direction':'none','brightness':255}
  for t in (0,1,10,11,13,16.9,17):
   self.assertEqual(render(c,t,{'x':shape}),bytes(shape['frames'][frame_index(shape,t)]))
  self.assertEqual(render({**c,'animate':False},16,{'x':shape}),bytes(shape['frames'][0]))
 def test_invalid_times(self):
  base=dict(name='x',frames=[[0]*1200,[255]*1200],durationMs=200)
  for times in ([],[100],[100,True],[100,0],[100,2001],None,'100,200'):
   with self.assertRaises(ValueError):validate_shape({**base,'durationsMs':times})
  self.assertNotIn('durationsMs',validate_shape(base))
 def test_all_bundled_animation_frames_and_wrap(self):
  for file in ('christmas/shapes.json','christmas/animated-shapes.json','halloween/shapes.json','newyear/shapes.json'):
   for s in json.loads((ROOT/file).read_text()):
    with self.subTest(shape=s['name']):
     validated=validate_shape(s)
     if len(s['frames'])==1:continue
     self.assertGreater(len({bytes(f) for f in s['frames']}),1)
     times=s.get('durationsMs',[s['durationMs']]*len(s['frames']));at=0
     for index,duration in enumerate(times):
      self.assertEqual(frame_index(s,at/1000),index);at+=duration
     self.assertEqual(frame_index(s,at/1000),0)
 def test_tree_palette_changes_only_lamps(self):
  base=next(s for s in json.loads((ROOT/'christmas/shapes.json').read_text()) if s['name']=='Święta · Choinka')['frames'][0]
  tree=json.loads((ROOT/'christmas/animated-shapes.json').read_text())[0]
  changed=set();allowed={(255,0,0),(20,170,255),(255,166,0),(255,70,200)}
  for frame in tree['frames']:
   for i in range(0,1200,3):
    if frame[i:i+3]!=base[i:i+3]:changed.add(i//3);self.assertIn(tuple(frame[i:i+3]),allowed)
  self.assertEqual(len(changed),7)

class TimingAPI(unittest.IsolatedAsyncioTestCase):
 asyncSetUp=test_app.AppTest.asyncSetUp
 asyncTearDown=test_app.AppTest.asyncTearDown
 async def test_store_edit_play_preserve_timing(self):
  shape=json.loads((ROOT/'newyear/shapes.json').read_text())[0]
  response=await self.client.post('/api/shapes',headers=self.auth,json=shape)
  self.assertEqual(response.status,200);saved=await response.json();sid=saved.pop('id')
  self.assertEqual(saved,shape)
  saved['name']='Edited';response=await self.client.put('/api/shapes/'+sid,headers=self.auth,json=saved)
  self.assertEqual((await response.json())['durationsMs'],shape['durationsMs'])
  await self.client.post('/api/shapes/'+sid+'/play',headers=self.auth,json={})
  self.assertTrue(self.app['studio'].scene['animate'])
  from app import Studio
  self.assertEqual(Studio(self.tmp.name).shapes[sid]['durationsMs'],shape['durationsMs'])
