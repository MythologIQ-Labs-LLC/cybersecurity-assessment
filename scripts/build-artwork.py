#!/usr/bin/env python3
"""Render current MythologIQ studio artwork; requires Pillow and supplied studio fonts."""
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import argparse, hashlib, json, math
root=Path(__file__).resolve().parents[1]
out=root/"assets"
p=argparse.ArgumentParser()
p.add_argument("--fonts",type=Path,required=True)
args=p.parse_args()
source=out/"mythologiq-silver-concept.webp"
raw=source.read_bytes()
assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()=="b2b7181bdd25779a3848e8dd4f002040a33a11c4"
logo=Image.open(source).convert("RGBA")
logo=logo.crop(logo.getbbox())
def font(size,serif=False):
    return ImageFont.truetype(str(args.fonts/("Playfair-Display-Italic.ttf" if serif else "DM-Sans.ttf")),size)
def design(w,h):
    im=Image.new("RGB",(w,h))
    px=im.load()
    for y in range(h):
        for x in range(w):
            a=max(0,1-math.hypot((x-w*.79)/(w*.60),(y-h*.50)/(h*.86)))
            px[x,y]=(int(8+18*a),int(9+16*a),int(13+19*a))
    d=ImageDraw.Draw(im)
    m=int(w*.065); cx=int(w*.79); cy=int(h*.50)
    for k in range(3):
        rr=int(h*(.32+k*.045))
        d.ellipse((cx-rr,cy-rr,cx+rr,cy+rr),outline=(46+k*5,44+k*4,45+k*3),width=1)
    for yy in (.09,.91):
        d.line((m,int(h*yy),w-m,int(h*yy)),fill="#36353a",width=1)
    mark=logo.copy()
    mark.thumbnail((int(w*.29),int(h*.64)),Image.Resampling.LANCZOS)
    im.paste(mark,(cx-mark.width//2,cy-mark.height//2),mark)
    d=ImageDraw.Draw(im)
    def put(y,s,size,color,serif=False):
        f=font(int(h*size),serif)
        b=d.textbbox((m,int(h*y)),s,font=f,anchor="lt")
        assert b[2]<cx-mark.width//2-10 and b[3]<h,(s,b)
        d.text((m,int(h*y)),s,font=f,fill=color,anchor="lt")
    put(.14,"MYTHOLOGIQ LABS  /  OPEN SOURCE",.032,"#d8c18d")
    put(.28,"Cybersecurity",.122,"#eff3f1")
    put(.44,"Assessment",.125,"#d8c18d",True)
    put(.66,"Evidence-driven discovery, assurance & resilience",.035,"#bdbdc1")
    put(.74,"Eight standalone AI-assisted assessment skills",.032,"#eff3f1")
    put(.85,"INDEPENDENT SOFTWARE STUDIO",.025,"#bdbdc1")
    return im
design(1800,600).save(out/"banner.png",optimize=True)
im=design(1280,640)
for q in (92,85,75,65):
    im.save(out/"social-preview.jpg",quality=q,optimize=True,progressive=True,subsampling=0)
    if (out/"social-preview.jpg").stat().st_size<1000000:break
assert (out/"social-preview.jpg").stat().st_size<1000000
items=[]
for name,expected in (("mythologiq-silver-concept.webp",None),("banner.png",(1800,600)),("social-preview.jpg",(1280,640))):
    p=out/name
    with Image.open(p) as asset:
        w,h=asset.size
        if expected: assert (w,h)==expected
        asset.verify()
    items.append(dict(path="assets/"+name,bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),width=w,height=h))
(out/"artwork.json").write_text(json.dumps({"assets":items},indent=2)+"\n")
p=root/"docs/readme-quality-profile.json"
profile=json.loads(p.read_text())
profile["asset_inventory"][0].update(owner="MythologIQ Labs, authorized current silver emblem and new project composition",sha256=items[1]["sha256"])
p.write_text(json.dumps(profile,indent=2)+"\n")
print(json.dumps(items))
