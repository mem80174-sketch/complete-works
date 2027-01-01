from PIL import Image, ImageDraw, ImageFont
import textwrap, os
F='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'; FB='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
COL={'green':(46,160,67),'lime':(124,179,66),'yellow':(230,180,0),'orange':(240,130,30),'red':(210,50,50)}
W=1080; M=48
def font(p,s): return ImageFont.truetype(p,s)
C=[]
def card(color,title,sections): C.append((color,title,sections))
exec(open('content.py').read())
out=[]
for i,(color,title,secs) in enumerate(C,1):
    lines=[]
    ft=font(FB,46); fh=font(FB,34); fb=font(F,30)
    for h,body in secs:
        lines.append(('h',h))
        for para in body.split('\n'):
            for l in textwrap.wrap(para, width=56) or ['']: lines.append(('b',l))
        lines.append(('s',''))
    H=200+sum(52 if k=='h' else 42 if k=='b' else 18 for k,_ in lines)+80
    H=max(H,1920)
    im=Image.new('RGB',(W,H),'white'); d=ImageDraw.Draw(im)
    d.rectangle([0,0,W,150],fill=COL[color])
    y=24
    for l in textwrap.wrap(title,width=34): d.text((M,y),l,font=ft,fill='white' if color!='yellow' else 'black'); y+=56
    y=180
    for k,l in lines:
        if k=='h': d.text((M,y),l,font=fh,fill=COL[color] if color!='yellow' else (150,110,0)); y+=52
        elif k=='b': d.text((M,y),l,font=fb,fill='black'); y+=42
        else: y+=18
    d.text((M,H-60),f'CORECONV-STEP4--{i:02d} · Tue Nov 24 2026 PT · nothing filed',font=font(F,28),fill=(90,90,90))
    p=f'/workspace/cards/CORECONV-STEP4--{i:02d}.png'; im.save(p); os.chmod(p,0o600); out.append((p,H))
print(out)
