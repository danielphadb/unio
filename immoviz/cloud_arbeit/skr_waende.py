import pymupdf, sys
doc=pymupdf.open(sys.argv[1]); pg=doc[int(sys.argv[2])-1]; dr=pg.get_drawings()
S=28.346
X=lambda Y:(738.5-Y)/S; Yf=lambda Xp:-(Xp-278.2)/S
x0,x1,y0,y1=map(float,sys.argv[3:7])
def col(d,c): f=d.get('fill'); return f and all(abs(a-b)<0.01 for a,b in zip(f,c))
C={'G':(0.404,0.6,0.0),'O':(1.0,0.686,0.11),'M':(0.976,0.0,0.976),'L':(0.753,0.659,1.0)}
out=[]
for d in dr:
    for nm,c in C.items():
        if col(d,c):
            r=d['rect']
            if r.width*r.height<6: continue
            t=(nm, round(X(r.y1),2), round(X(r.y0),2), round(Yf(r.x1),2), round(Yf(r.x0),2))
            if t[2]>=x0 and t[1]<=x1 and t[4]>=y0 and t[3]<=y1: out.append(t)
for o in sorted(set(out),key=lambda t:(-t[2],t[3])): print(o)
