#!/usr/bin/env python3
"""Optional artwork regeneration. Pillow is a build-time-only dependency."""
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import math, hashlib, json
root=Path(__file__).resolve().parents[1]
out=root/"assets"
fontdir=Path("/usr/share/fonts/truetype/dejavu")
logo=Image.open(out/"mythologiq-header-logo.webp").convert("RGBA")
def font(size,bold=False):
    return ImageFont.truetype(str(fontdir/("DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf")),size)
def design(w,h,social):
    im=Image.new("RGB",(w,h))
    px=im.load()
    for y in range(h):
        for x in range(w):
            a=max(0,1-math.hypot((x-w*.80)/(w*.64),(y-h*.51)/(h*.82)))
            b=max(0,1-math.hypot((x-w*.11)/(w*.54),(y-h*.18)/(h*.85)))
            px[x,y]=(int(7+5*a+4*b),int(17+23*a+7*b),int(28+32*a+12*b))
    d=ImageDraw.Draw(im)
    cyan=(0,214,251); gold=(255,184,76); white=(246,248,255); muted=(182,202,218)
    margin=int(w*.055); cx=int(w*.82); cy=int(h*.53); radius=int(h*.285)
    for x in range(int(w*.61),w,44):
        d.line((x,0,x,h),fill=(17,40,55),width=1)
    for y in range(0,h,44):
        d.line((int(w*.61),y,w,y),fill=(17,40,55),width=1)
    for k in range(3):
        rr=radius+20+k*19
        d.ellipse((cx-rr,cy-rr,cx+rr,cy+rr),outline=(24,64+8*k,83+9*k),width=2)
    for i in range(8):
        theta=math.pi*i/4+math.pi/8
        p=(int(cx+math.cos(theta)*(radius+58)),int(cy+math.sin(theta)*(radius+58)))
        q=(int(cx+math.cos(theta)*(radius+16)),int(cy+math.sin(theta)*(radius+16)))
        d.line((p,q),fill=(40,111,136),width=2); d.ellipse((p[0]-4,p[1]-4,p[0]+4,p[1]+4),fill=gold if i%3==0 else cyan)
    shape=[(cx,cy-radius),(cx+int(radius*.82),cy-int(radius*.59)),(cx+int(radius*.72),cy+int(radius*.39)),(cx,cy+radius),(cx-int(radius*.72),cy+int(radius*.39)),(cx-int(radius*.82),cy-int(radius*.59))]
    d.polygon(shape,fill=(10,33,48));d.line(shape+[shape[0]],fill=cyan,width=5,joint="curve")
    # Evidence graph inside the shield, not a lock or certification mark.
    nodes=[(cx-int(radius*.39),cy-int(radius*.30)),(cx+int(radius*.34),cy-int(radius*.34)),(cx,cy+int(radius*.13)),(cx-int(radius*.29),cy+int(radius*.47)),(cx+int(radius*.28),cy+int(radius*.43))]
    for a,b in [(0,1),(0,2),(1,2),(2,3),(2,4),(3,4)]:
        d.line((nodes[a],nodes[b]),fill=(67,157,178),width=3)
    for i,(x,y) in enumerate(nodes):
        rr=8 if i==2 else 6
        d.ellipse((x-rr,y-rr,x+rr,y+rr),fill=gold if i==2 else cyan)
    max_logo=(int(w*.30),int(h*.135))
    mark=logo.copy();mark.thumbnail(max_logo,Image.Resampling.LANCZOS)
    im.paste(mark,(margin,int(h*.09)),mark)
    d=ImageDraw.Draw(im)
    y=int(h*.28)
    d.text((margin,y),"CYBERSECURITY  /  OPEN SOURCE",font=font(int(h*.025),True),fill=gold)
    if social:
        f=font(int(h*.094),True)
        d.text((margin,int(h*.36)),"Cybersecurity",font=f,fill=white)
        d.text((margin,int(h*.47)),"Assessment",font=f,fill=cyan)
        d.text((margin,int(h*.66)),"Evidence-driven security discovery",font=font(int(h*.039)),fill=muted)
        d.text((margin,int(h*.715)),"and operational resilience",font=font(int(h*.039)),fill=muted)
    else:
        f=font(int(h*.082),True)
        d.text((margin,int(h*.39)),"Cybersecurity Assessment",font=f,fill=white)
        d.text((margin,int(h*.53)),"Evidence-driven discovery, assurance & resilience",font=font(int(h*.045)),fill=muted)
        d.text((margin,int(h*.66)),"Eight standalone AI-assisted assessment skills",font=font(int(h*.036)),fill=cyan)
    d.rectangle((margin,int(h*.84),margin+int(w*.08),int(h*.84)+4),fill=gold)
    d.text((margin,int(h*.89)),"MYTHOLOGIQ LABS",font=font(int(h*.025),True),fill=muted)
    return im
design(1800,600,False).save(out/"banner.png",optimize=True)
im=design(1280,640,True)
for quality in (92,85,75,65):
    im.save(out/"social-preview.jpg",quality=quality,optimize=True,progressive=True,subsampling=0)
    if (out/"social-preview.jpg").stat().st_size<1000000:break
assert (out/"social-preview.jpg").stat().st_size<1000000
items=[]
for name in ("mythologiq-header-logo.webp","banner.png","social-preview.jpg"):
    p=out/name
    with Image.open(p) as asset: w,h=asset.size; asset.verify()
    items.append(dict(path="assets/"+name,bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),width=w,height=h))
(out/"artwork.json").write_text(json.dumps({"assets":items},indent=2)+"\n")
print(json.dumps(items))
