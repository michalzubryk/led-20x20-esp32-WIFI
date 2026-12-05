"""Original pixel-art countdown and fireworks, generated for 20x20 LEDs."""
import json,math
from pathlib import Path
from PIL import Image,ImageDraw
ROOT=Path(__file__).resolve().parent
DIGITS=['111101101101111','010110010010111','111001111100111','111001111001111',
        '101101111001001','111100111001111','111100111101111','111001001001001','111101111101111','111101111001111']
COLORS=[(255,0,0),(255,166,0),(0,90,255),(0,255,40),(180,0,255)]
def digits(im,text,scale=1,color=(255,166,0)):
 d=ImageDraw.Draw(im);width=(len(text)*4-1)*scale;x=(20-width)//2;y=(20-5*scale)//2
 for number in text:
  glyph=DIGITS[int(number)]
  for gy in range(5):
   for gx in range(3):
    if glyph[gy*3+gx]=='1':d.rectangle((x+gx*scale,y+gy*scale,x+(gx+1)*scale-1,y+(gy+1)*scale-1),fill=color)
  x+=4*scale
 return im

def fireworks(t,year=False):
 im=Image.new('RGB',(20,20));d=ImageDraw.Draw(im)
 for i,(cx,cy,delay) in enumerate([(5,4,0),(14,5,7),(9,15,13)]):
  phase=(t-delay)%20;color=COLORS[(i+t//20)%len(COLORS)]
  if phase<4:
   y=19-round((19-cy)*phase/4);d.point((cx,y),fill=color)
   if y<19:d.point((cx,y+1),fill=tuple(v//4 for v in color))
  elif phase<15:
   radius=(phase-3)*.52;fade=max(.12,1-(phase-4)/13)
   for ray in range(8):
    angle=ray*math.pi/4;x=round(cx+math.cos(angle)*radius);y=round(cy+math.sin(angle)*radius+(phase-4)**2*.012)
    if 0<=x<20 and 0<=y<20:d.point((x,y),fill=tuple(round(v*fade) for v in color))
   if phase<7:d.point((cx,cy),fill='white')
 if year:
  d.rectangle((1,6,18,13),fill='black');digits(im,'2027')
 return im

def item(name,frames,duration=200,durations=None):
 s=dict(name='Nowy Rok · '+name,kind='animation' if len(frames)>1 else 'image',frames=[list(f.tobytes()) for f in frames],durationMs=duration)
 if durations:s['durationsMs']=durations
 return s

def main():
 countdown=[]
 for n in range(10,-1,-1):
  im=digits(Image.new('RGB',(20,20)),str(n),2,(255,0,0) if n<=3 else (255,166,0))
  d=ImageDraw.Draw(im)
  for x in range(n):d.point((4+x,18),fill=(0,140,255))
  countdown.append(im)
 year=digits(Image.new('RGB',(20,20)),'2027')
 bursts=[fireworks(t,True) for t in range(20)]
 sequence=countdown+[year]+bursts
 shapes=[item('10 → 0 · 2027 · fajerwerki',sequence,1000,[1000]*11+[2000]+[200]*20),
         item('2027 — fajerwerki',bursts),item('Fajerwerki',[fireworks(t) for t in range(20)]),item('2027',[year],1000)]
 (ROOT/'shapes.json').write_text(json.dumps(shapes,ensure_ascii=False))
 # Review every frame of the sequence, including the last fireworks frame.
 sheet=Image.new('RGB',(480,576),'#172132');d=ImageDraw.Draw(sheet)
 for i,im in enumerate(sequence):
  x=i%6*80;y=i//6*96;sheet.paste(im.resize((80,80),Image.Resampling.NEAREST),(x,y))
  d.text((x+3,y+80),str(10-i) if i<11 else '2027' if i==11 else 'FX '+str(i-11),fill='white')
 sheet.save(ROOT/'frames.png')
 sequence[5].resize((240,240),Image.Resampling.NEAREST).save(ROOT/'preview.png')
 print('Prepared 4 New Year motifs; sequence: 32 frames / 17 seconds')
if __name__=='__main__':main()
