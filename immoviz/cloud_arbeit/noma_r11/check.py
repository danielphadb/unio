import yaml, math, sys
from PIL import Image, ImageDraw
W=yaml.safe_load(open('/home/user/unio-immoviz/immoviz/projects/noma-shg13/wohnungen.yaml'))['wohnungen']
k=300/72; S=28.346
P=lambda x,y: ((278.2 - y*S)*k, (738.5 - x*S)*k)
def rect(d, r, col, w=3):
    x0,y0,x1,y1=r; a=P(x0,y0); b=P(x1,y1)
    d.rectangle([min(a[0],b[0]),min(a[1],b[1]),max(a[0],b[0]),max(a[1],b[1])], outline=col, width=w)
for name, page, crop in [('top24','h12-12.png',(10.0,15.4,-15.2,-8.6)),('top25','h12-12.png',(4.2,10.5,-15.2,-9.2)),
                         ('top26_2','h13-13.png',(0.2,10.5,-13.2,-6.9)),('top23_2','h13-13.png',(9.9,19.3,-13.2,-6.9))]:
    im=Image.open('/tmp/claude-0/noma_plan/'+page).convert('RGB'); d=ImageDraw.Draw(im)
    a=W[name]
    for w in a['walls']:
        rect(d,w['rect'],(255,0,0),4)
        x0,y0,x1,y1=w['rect']; along_y=(y1-y0)>=(x1-x0)
        for o in w.get('openings',[]):
            s0,s1=o['span']; rect(d,(x0,s0,x1,s1) if along_y else (s0,y0,s1,y1),(255,140,0),6)
    for e in a.get('einbauten',[]): rect(d,e['rect'],(0,0,255),3)
    for c in a.get('zylinder',[]):
        cx,cy=P(*c['c']); r=c['r']*S*k; d.ellipse([cx-r,cy-r,cx+r,cy+r],outline=(0,0,255),width=3)
    for m in a.get('moebel',[]):
        if 'px' in m: rect(d,m['px'],(0,170,0),4)
        else:
            cx,cy=P(*m['c_px']); r=(m.get('d') or 0.45)/2*S*k; d.ellipse([cx-r,cy-r,cx+r,cy+r],outline=(0,170,0),width=4)
    for sl in a.get('slopes',[]):
        xa,xb=sl['x']; rect(d,(xa,sl['from'][0],xb,sl['to'][0]),(200,0,200),2)
    for cn,c in a['kameras'].items():
        p=P(*c['pos']); t=P(*c['target']); d.line([p,t],fill=(255,0,255),width=3); d.ellipse([p[0]-12,p[1]-12,p[0]+12,p[1]+12],fill=(255,0,255)); d.text((p[0]+14,p[1]),cn,fill=(255,0,255))
    x0,x1,y0,y1=crop; A=P(x1,y1); B=P(x0,y0)
    c=im.crop((int(min(A[0],B[0])),int(min(A[1],B[1])),int(max(A[0],B[0])),int(max(A[1],B[1]))))
    c.save(f'/tmp/claude-0/noma_r11/check_{name}.png'); print(name,c.size)
