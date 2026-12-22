import sys,glob; from PIL import Image
for n in sys.argv[1:]:
    f=sorted(glob.glob(f'art/preview/f_{n}_*.png'),key=lambda x:int(x.split('_')[-1][:-4])); im=[Image.open(x).convert('RGB') for x in f]; w,h=im[0].size; c=min(len(im),6 if h>w else 3); r=-(-len(im)//c); o=Image.new('RGB',(w*c,h*r)); [o.paste(q,(i%c*w,i//c*h)) for i,q in enumerate(im)]; o.save(f'art/preview/{n}.png')
