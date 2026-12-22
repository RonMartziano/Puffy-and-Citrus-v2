# strip.py out.png a.png b.png ... : pictures side by side (for reviewing screenshots)
import sys; from PIL import Image
I=[Image.open(p).convert('RGB') for p in sys.argv[2:]]; H=min(i.height for i in I); I=[i.resize((round(i.width*H/i.height),H)) for i in I]
W=sum(i.width for i in I)+8*(len(I)-1); o=Image.new('RGB',(W,H),'white'); x=0
for i in I: o.paste(i,(x,0)); x+=i.width+8
o.save(sys.argv[1])
