"""Download OpenMoji artwork and encode it for the existing 20x20 RGB protocol."""
from concurrent.futures import ThreadPoolExecutor
import hashlib,json,urllib.request
from pathlib import Path
from PIL import Image,ImageDraw
ROOT=Path(__file__).resolve().parent
import sys
sys.path.insert(0,str(ROOT.parent))
from asset_palette import correct_frame
ICONS=[("1F384","Choinka"),("1F385","Mikołaj"),("1F381","Prezent"),
       ("26C4","Bałwan"),("2744","Śnieżynka"),("1F514","Dzwonek"),
       ("1F31F","Gwiazdka"),("1F56F","Świeca"),("1F98C","Jelonek"),("1F9E6","Skarpety")]
BASE="https://raw.githubusercontent.com/hfg-gmuend/openmoji/master/"
def gift_led_colors(image):
    """Use saturated red and warm yellow instead of pale RGB artwork colors."""
    result=Image.new("RGB",image.size)
    for y in range(image.height):
        for x in range(image.width):
            r,g,b=image.getpixel((x,y));level=min(255,round(max(r,g,b)*1.12))
            if not level:continue
            # Remove blue from both colors; reduce green in the yellow areas.
            color=(level,0,0) if r>=1.55*g and r>1.3*b else (level,round(level*.65),0)
            result.putpixel((x,y),color)
    return result

def download(item):
    code,name=item;url=BASE+"color/618x618/"+code+".png"
    path=ROOT/"originals"/(code+".png")
    if not path.exists():
        with urllib.request.urlopen(url,timeout=30) as r:path.write_bytes(r.read())
    with Image.open(path) as image:
        image=image.convert("RGBA")
        if code=="2744":
            # A black line icon would be invisible on an LED matrix's black background.
            alpha=image.getchannel("A");image=Image.new("RGBA",image.size,"white");image.putalpha(alpha)
        image=image.crop(image.getchannel("A").getbbox())
        image.thumbnail((18,18),Image.Resampling.LANCZOS)
        canvas=Image.new("RGB",(20,20))
        canvas.paste(image,((20-image.width)//2,(20-image.height)//2),image.getchannel("A"))
        if code=="1F381":canvas=gift_led_colors(canvas)
        profile={"1F384":"tree","1F385":"santa","1F514":"gold","1F31F":"gold","1F56F":"flame"}.get(code)
        if profile:canvas=Image.frombytes("RGB",(20,20),bytes(correct_frame(canvas.tobytes(),profile)))
        frame=list(canvas.tobytes())
        canvas.save(ROOT/(code+"-20.png"))
    return {"name":"Święta · "+name,"frames":[frame],"durationMs":1000},dict(code=code,name=name,source=url,sha256=hashlib.sha256(path.read_bytes()).hexdigest())
def main():
    (ROOT/"originals").mkdir(exist_ok=True)
    with ThreadPoolExecutor(max_workers=5) as pool:results=list(pool.map(download,ICONS))
    shapes=[s for s,_ in results]
    shapes.append(dict(name="Święta · Pokaz wszystkich",frames=[s["frames"][0] for s in shapes],durationMs=1500))
    (ROOT/"shapes.json").write_text(json.dumps(shapes,ensure_ascii=False))
    (ROOT/"sources.json").write_text(json.dumps([s for _,s in results],ensure_ascii=False,indent=2))
    if not (ROOT/"LICENSE.txt").exists():
        with urllib.request.urlopen(BASE+"LICENSE.txt",timeout=30) as r:(ROOT/"LICENSE.txt").write_bytes(r.read())
    # Contact sheet is a review artifact, not used to drive LEDs.
    sheet=Image.new("RGB",(500,240),"#172132");d=ImageDraw.Draw(sheet)
    for i,(code,name) in enumerate(ICONS):
        im=Image.open(ROOT/(code+"-20.png")).resize((80,80),Image.Resampling.NEAREST)
        x=(i%5)*100+10;y=(i//5)*120+5
        sheet.paste(im,(x,y));d.text((x,y+85),name,fill="white")
    sheet.save(ROOT/"contact-sheet.png")
    print("Prepared",len(shapes),"shapes (10 static + slideshow)")
if __name__=="__main__":main()
