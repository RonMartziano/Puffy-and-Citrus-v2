"""Shared scenery for outdoor backdrops."""
from lib import *
from PIL import Image
from scipy.ndimage import gaussian_filter
import types
S=types.SimpleNamespace(night=False)
def start(mode,seed):
    S.night=mode=='night'; reset(); random.seed(seed); np.random.seed(seed); return S.night
def M(c,r=.8,e=0,ec=None):
    m=bpy.data.materials.new('m'); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*C(c),1); b.inputs['Roughness'].default_value=r
    if e: b.inputs['Emission Color'].default_value=(*C(ec or c),1); b.inputs['Emission Strength'].default_value=e
    return m
def A(o,m): o.data.materials.append(m); return o
def bx(sx,sy,sz,loc,m,bev=.01,rot=(0,0,0)): return A(box(sx,sy,sz,loc,bev,rot),m)
def ground(col,h,z=-1.05,R=60): return A(grid(lambda u,v:((u-.5)*2*R*np.abs(u-.5)*2,(v-.5)*2*R*np.abs(v-.5)*2,z+h((u-.5)*2*R*np.abs(u-.5)*2,(v-.5)*2*R*np.abs(v-.5)*2)*.4),90,90),M(col,.95))
def leafball(x,y,z,r,cols): return A(jitter(ball(r,(x,y,z),(1,1,.85),18,12),r*.35,2.2/r,x*3+y),M(random.choice(cols),.9))
def tree(x,y,h,cols,fruit):
    A(tube([(x,y,-1.1),(x+.1,y,h*.25),(x,y,h*.5)],lambda t:.22-.10*t,10,8),M('#6a4a34',.9))
    for i in range(13):
        a=i*2.4; r=h*.24*math.sqrt(i/13)*1.3; leafball(x+r*math.cos(a),y+r*math.sin(a)*.8,h*.55+h*.16*math.cos(i*1.7),h*random.uniform(.13,.21),cols)
    if fruit:
        for i in range(26): a=random.uniform(0,tau); A(ball(.10,(x+h*.40*math.cos(a)*random.uniform(.5,1),y-h*.25*random.uniform(.6,1.1),h*random.uniform(.36,.72)),nu=8,nv=6),M(fruit,.4))
def bed(x,y,r,col,seed):
    for i in range(26):
        a=i*2.4; d=r*math.sqrt(i/26); z=-.95+random.uniform(.1,.55)*(1-d/r*.5); A(ball(random.uniform(.07,.13),(x+d*math.cos(a),y+d*math.sin(a)*.6,z),(1,1,.7),8,6),M(col if i%4 else '#fff6ee',.7))
    for i in range(7): a=i*.9; leafball(x+r*.7*math.cos(a),y+r*.45*math.sin(a),-.92,.24,['#4f8f3a','#6fae48'])
def pot(x,y,z,s):
    A(xf(lathe([(0,0),(.12,0),(.16,.24),(.175,.25),(.175,.30),(.14,.30),(0,.26)],20,14,False),(x,y,z),(0,0,0),s),M('#c4643c',.85))
    for i in range(12): a=i*2.4; e=random.uniform(.5,1.3); A(tube([(x,y,z+.26*s),(x+.12*s*math.cos(a),y+.12*s*math.sin(a),z+.5*s),(x+.26*s*math.cos(a)*e,y+.26*s*math.sin(a)*e,z+.62*s)],lambda t:.03*s*(1-t*.8),6,6),M(random.choice(['#4f9a3e','#6fb84e']),.6))
def bench(c): A(xf(lathe([(0,-.02),(1.3,-.02),(1.32,-.05),(1.3,-.10),(0,-.10)],64,8,False),(0,0,-.14)),M(c,.6))
def lights(n,a,b,night,sag=.35):
    A(tube([tuple(np.array(a)*(1-t)+np.array(b)*t-np.array([0,0,sag*math.sin(t*pi)])) for t in np.linspace(0,1,12)],.008,5,40),M('#2a3a34',.8))
    for i in range(n): t=(i+.5)/n; p=np.array(a)*(1-t)+np.array(b)*t; A(ball(.035,(p[0],p[1],p[2]-sag*math.sin(t*pi)-.04),nu=8,nv=6),M('#ffd08a',.4,46 if night else 5,'#ffb25a'))
def finish(name,night,sun,fog,sky=('#5fb4ea','#d9f0f4'),blur=4.0):
    sc=bpy.context.scene; w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; nt=w.node_tree; bg=nt.nodes['Background']; N=nt.nodes.new; L=nt.links.new
    tc=N('ShaderNodeTexCoord'); sp=N('ShaderNodeSeparateXYZ'); L(tc.outputs['Generated'],sp.inputs[0]); rp=N('ShaderNodeValToRGB'); L(sp.outputs[2],rp.inputs[0]); e=rp.color_ramp.elements
    top,hor=(sky if not night else ('#0b1640','#3a4f8f')); e[0].position=.0; e[0].color=(*C(hor),1); e[1].position=.55; e[1].color=(*C(top),1); L(rp.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=1.25 if not night else .55
    if not night:
        for i in range(16):
            x,y,z=random.uniform(-26,26),random.choice([-1,1])*random.uniform(18,28),random.uniform(6,13)
            for j in range(6): A(ball(random.uniform(1.1,2.1),(x+j*1.3-3,y,z+random.uniform(-.4,.5)),(1.2,1,.55),14,10),M('#ffffff',1,.75,'#fff4e6'))
    else:
        A(ball(1.5,(-9,26,12),nu=24,nv=16),M('#fff4d8',.5,7))
        for i in range(150): a=random.uniform(0,tau); q=random.uniform(.12,1.2); A(ball(.07,(40*math.cos(a)*math.cos(q),40*math.sin(a)*math.cos(q),40*math.sin(q)),nu=6,nv=4),M('#dfe8ff',.5,12))
    l=bpy.data.lights.new('s','SUN'); l.energy=5.5 if not night else .7; l.color=tuple(C('#ffdca8' if not night else '#9fb8ff')); l.angle=.03; lo=bpy.data.objects.new('s',l); lo.rotation_euler=sun; sc.collection.objects.link(lo)
    if night:
        a=bpy.data.lights.new('a','AREA'); a.energy=26; a.size=2; a.color=tuple(C('#ffb878')); o=bpy.data.objects.new('a',a); o.location=(0,2,2.2); o.visible_camera=False; sc.collection.objects.link(o)
    cam=bpy.data.cameras.new('c'); cam.type='PANO'
    try: cam.panorama_type='EQUIRECTANGULAR'
    except Exception: cam.cycles.panorama_type='EQUIRECTANGULAR'
    co=bpy.data.objects.new('c',cam); co.rotation_euler=(pi/2,0,0); co.location=(0,0,.12); sc.collection.objects.link(co); sc.camera=co
    W=2048; sc.render.engine='CYCLES'; sc.cycles.samples=128; sc.cycles.use_denoising=True; sc.render.resolution_x=W; sc.render.resolution_y=W//2; sc.cycles.sample_clamp_indirect=6
    pr=bpy.context.preferences.addons['cycles'].preferences; pr.compute_device_type='METAL'; pr.get_devices(); [setattr(d,'use',True) for d in pr.devices]; sc.cycles.device='GPU'
    sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=.1 if not night else 1.0
    root=os.path.join(os.path.dirname(__file__),'..'); t='night' if night else 'day'; raw=os.path.abspath(f'{root}/art/preview/{name}_{t}.png'); sc.render.filepath=raw; bpy.ops.render.render(write_still=True)
    im=np.asarray(Image.open(raw).convert('RGB')).astype(float)/255; im=np.roll(im,-W//4,axis=1)**2.2
    k=np.concatenate([im[:,-128:],im,im[:,:128]],1); k=np.stack([gaussian_filter(k[...,i],blur) for i in range(3)],-1)[:,128:-128]
    Image.fromarray((np.clip(k,0,1)**(1/2.2)*255).astype('uint8')).save(f'{root}/public/env/{name}_{t}.jpg',quality=88)
