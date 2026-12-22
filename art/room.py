"""Path-traced 360 room around the aquarium. python room.py day|night"""
import sys,os; sys.path.insert(0,os.path.dirname(__file__))
from lib import *
from PIL import Image
from scipy.ndimage import gaussian_filter
mode=sys.argv[1]; night=mode=='night'; reset(); random.seed(12); sc=bpy.context.scene
def M(c,r=.7,e=0,ec=None):
    m=bpy.data.materials.new('m'); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*C(c),1); b.inputs['Roughness'].default_value=r
    if e: b.inputs['Emission Color'].default_value=(*C(ec or c),1); b.inputs['Emission Strength'].default_value=e
    return m
def A(o,m): o.data.materials.append(m); return o
def bx(sx,sy,sz,loc,m,bev=.01,rot=(0,0,0)): return A(box(sx,sy,sz,loc,bev,rot),m)
wall=M('#d9b48a' if not night else '#b08a6c',.9); trim=M('#f6ead6',.6); wood=M('#7a4a2c',.5); dark=M('#4a2c1c',.6)
# shell: x -3..3, y -2.6..3, z -1..1.9
bx(6.2,5.8,.1,(0,.2,-1.05),M('#8a5a38',.5)); bx(6.2,5.8,.1,(0,.2,1.95),M('#f3e4cc',.9)); bx(.1,5.8,3,(3.05,.2,.45),wall); bx(6.2,.1,3,(0,-2.65,.45),wall)
# back wall with big window (left-of-centre), left wall with second window
wx0,wx1,wz0,wz1=-2.1,.15,-.15,1.55
bx(.95,.1,3,(-2.57,3.05,.45),wall);bx(2.95,.1,3,(1.62,3.05,.45),wall);bx(2.25,.1,.85,((wx0+wx1)/2,3.05,-.575),wall);bx(2.25,.1,.4,((wx0+wx1)/2,3.05,1.75),wall)
for x in(wx0,(wx0*2+wx1)/3,(wx0+2*wx1)/3,wx1): bx(.05,.1,1.75,(x,3.0,.7),trim)
for z in(wz0,.95,wz1): bx(2.3,.1,.05,((wx0+wx1)/2,3.0,z),trim)
bx(2.5,.34,.05,((wx0+wx1)/2,2.88,-.19),trim)
bx(.1,1.6,3,(-3.05,-1.8,.45),wall);bx(.1,1.7,3,(-3.05,2.25,.45),wall);bx(.1,2.4,.8,(-3.05,.2,-.6),wall);bx(.1,2.4,.35,(-3.05,.2,1.78),wall)
for y in(-1,.2,1.4): bx(.1,.05,1.8,(-3,y,.7),trim)
# outside: sky + garden bokeh
if not night:
    for i in range(70): A(ball(random.uniform(.3,.9),(random.uniform(-7,4),random.uniform(6,9),random.uniform(-2.2,.6)),nu=10,nv=8),M(random.choice(['#7fae4a','#a9c95a','#5f8f45','#d9cf6a','#f2b25a']),.8))
else:
    A(ball(.42,(-2.3,9,3.4),nu=24,nv=16),M('#fff4d8',.5,9)); 
    for i in range(46): A(ball(.035,(random.uniform(-7,4),9.5,random.uniform(-.2,4.6)),nu=6,nv=4),M('#dfe8ff',.5,14))
    for i in range(16): A(ball(.07,(random.uniform(-7,4),8,random.uniform(-1.2,-.1)),nu=8,nv=6),M(random.choice(['#ffb35a','#ffd58a','#ff8a5a']),.5,9))
# curtains
cu=M('#e8795a',.9)
for x0,x1 in((-2.55,-2.0),(.05,.62)): A(grid(lambda u,v:(x0+(x1-x0)*u,2.86+.05*np.sin(u*34),-.9+2.65*v),70,3),cu)
A(tube([(-2.7,2.86,1.76),(.8,2.86,1.76)],.022,8,4),M('#b98a3e',.3))
# bookshelf right-back
bx(1.7,.36,2.5,(2.0,2.82,.25),dark,.02)
cols=['#c4523e','#e39a3a','#2f7f86','#e8d7b0','#46618f','#7a9a58','#a0506c','#f0c060','#3c4a5c']
for r in range(6):
    z=-.92+r*.41; bx(1.62,.40,.035,(2.0,2.74,z),wood); x=1.26
    while x<2.74:
        if random.random()<.13: 
            A(ball(.075,(x+.09,2.64,z+.10),nu=16,nv=12),M(random.choice(cols),.3)); x+=.22; continue
        w=random.uniform(.028,.065);h=random.uniform(.22,.33); bx(w,.24,h,(x+w/2,2.68,z+.02+h/2),M(random.choice(cols),.7),.004,(0,random.choice([0,0,0,.08]),0)); x+=w+.006
# pictures + shelf + clock on right wall / back
for y,z,w,h,c in((1.6,.75,.7,.9,'#2f7f86'),(.7,.95,.5,.5,'#e39a3a'),(.75,.35,.45,.45,'#c4523e')): bx(.04,w,h,(2.98,y,z),trim); bx(.05,w*.78,h*.78,(2.97,y,z),M(c,.8))
# armchair, floor lamp, plants
ac=M('#3f7f78',.95)
for a in((.95,.9,.35,(2.1,.2,-.62)),(.25,.95,.95,(2.55,.2,-.35)),(.9,.2,.6,(2.1,.72,-.5)),(.9,.2,.6,(2.1,-.32,-.5))): bx(*a[:3],a[3],ac,.09)
A(tube([(1.05,2.55,-1),(1.05,2.55,.72)],.018,8,4),M('#b98a3e',.3)); A(lathe([(.12,1.05),(.25,.70)],30,4,False),M('#ffe2b0',.8,9 if night else 1.1,'#ffb765')).location=(1.05,2.55,0)
def plant(x,y,z,s,n=26):
    A(xf(lathe([(0,0),(.12,0),(.16,.26),(.15,.27),(0,.25)],20,8),(x,y,z),(0,0,0),s),M('#e9dcc4',.6))
    for i in range(n):
        a=i*2.4;e=random.uniform(.3,1.4);L=random.uniform(.3,.6)*s; o=grid(lambda u,v:(u*L,(v-.5)*L*.35*np.sin(pi*np.clip(u,.03,.97)),.25*L*np.sin(u*2.6)),8,2); xf(o,(0,0,0),(0,-e,a)); xf(o,(x,y,z+.25*s)); A(o,M(random.choice(['#3f8f4a','#5fae4f','#2f7244']),.5))
plant(-2.55,2.5,-1,2.3);plant(-1.5,2.85,-.16,.75);plant(-.5,2.85,-.16,.6);plant(2.75,-1.6,-1,2.4);plant(-2.8,.9,-.18,.9)
# string lights
for i in range(26):
    t=i/25; x=-2.7+5.6*t; z=1.72-.22*abs(math.sin(t*pi*3)); A(ball(.022,(x,2.72,z),nu=8,nv=6),M('#ffd08a',.4,46 if night else 7,'#ffb25a'))
# table the tank stands on (horizon filler)
A(xf(lathe([(0,-.02),(1.1,-.02),(1.12,-.05),(1.1,-.09),(0,-.09)],64,8,False),(0,0,-.12)),M('#8a5230',.35))
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; bg=w.node_tree.nodes['Background']
bg.inputs[0].default_value=(*(C('#ffe2b0') if not night else C('#1b2f66')),1); bg.inputs[1].default_value=3.4 if not night else .55
l=bpy.data.lights.new('s','SUN'); l.energy=9 if not night else .5; l.color=tuple(C('#ffd09a' if not night else '#9fb8ff')); l.angle=.03; lo=bpy.data.objects.new('s',l); lo.rotation_euler=(-.95,0,-.62); sc.collection.objects.link(lo)
def area(loc,e,c,s,rot): a=bpy.data.lights.new('a','AREA'); a.energy=e; a.size=s; a.color=tuple(C(c)); o=bpy.data.objects.new('a',a); o.location=loc; o.rotation_euler=rot; o.visible_camera=False; sc.collection.objects.link(o)
if night: area((1.05,2.4,.7),16,'#ffb060',.4,(0,0,0)); area((0,-1.6,1.8),9,'#ffb878',1.6,(0,0,0))
else: area((0,-1.2,1.85),46,'#fff0dc',2.4,(0,0,0))
cam=bpy.data.cameras.new('c'); cam.type='PANO'; 
try: cam.panorama_type='EQUIRECTANGULAR'
except Exception: cam.cycles.panorama_type='EQUIRECTANGULAR'
co=bpy.data.objects.new('c',cam); co.rotation_euler=(pi/2,0,0); co.location=(0,0,.12); sc.collection.objects.link(co); sc.camera=co
W=2048; sc.render.engine='CYCLES'; sc.cycles.samples=160; sc.cycles.use_denoising=True; sc.render.resolution_x=W; sc.render.resolution_y=W//2; sc.cycles.sample_clamp_indirect=6
pr=bpy.context.preferences.addons['cycles'].preferences; pr.compute_device_type='METAL'; pr.get_devices(); [setattr(d,'use',True) for d in pr.devices]; sc.cycles.device='GPU'
sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=.15 if not night else .9
root=os.path.join(os.path.dirname(__file__),'..'); raw=os.path.abspath(f'{root}/art/preview/room_{mode}.png'); sc.render.filepath=raw; bpy.ops.render.render(write_still=True)
im=np.asarray(Image.open(raw).convert('RGB')).astype(float)/255; im=np.roll(im,-W//4,axis=1)**2.2
k=np.concatenate([im[:,-128:],im,im[:,:128]],1); s=5.0; k=np.stack([gaussian_filter(k[...,i],s) for i in range(3)],-1)[:,128:-128]
Image.fromarray((np.clip(k,0,1)**(1/2.2)*255).astype('uint8')).save(f'{root}/public/env/room_{mode}.jpg',quality=90)
