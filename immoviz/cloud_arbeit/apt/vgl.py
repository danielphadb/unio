import sys
from PIL import Image, ImageDraw
R='/home/user/unio-immoviz/immoviz/projects/noma-shg13/renders/r10_apartments/'
names=sys.argv[2:]; out=sys.argv[1]; V='a'
w,h=640,427
s=Image.new('RGB',(3*w,len(names)*h),'white'); d=ImageDraw.Draw(s)
for i,n in enumerate(names):
    for j,f in enumerate([R+n+'_final.jpg',f'/tmp/claude-0/apt/out/{n}_{V}.jpg',f'/tmp/claude-0/apt/out/{n}_{V}_kanten.jpg']):
        s.paste(Image.open(f).convert('RGB').resize((w,h)),(j*w,i*h))
    d.text((8,i*h+8),n,fill=(255,255,0))
s.save(out,quality=85)
