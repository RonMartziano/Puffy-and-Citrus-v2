"""Tiny modelling kit on top of Blender: parametric surfaces, painted vertex attributes, baked AO, GLB export.
Vertex data contract (read by src/materials.js):
  COLOR_0 = linear albedo * AO | uv0 = (roughness, 1-emission/2) | uv1 = (metalness, 1-sway)
Blender -Y is the front of every building (three.js +Z). Fish face +X."""
import bpy, logging, bmesh, math, os, random
import numpy as np
from mathutils import Vector, Matrix, noise
from mathutils.bvhtree import BVHTree
from scipy.interpolate import CubicSpline, PchipInterpolator
pi=math.pi; tau=2*pi
OUT=os.path.join(os.path.dirname(__file__),'raw')

def C(h):
    h=h.lstrip('#'); c=np.array([int(h[i:i+2],16)/255 for i in (0,2,4)])
    return np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
def mixc(a,b,t):
    t=np.clip(np.asarray(t,float),0,1)[...,None]; return np.asarray(a)*(1-t)+np.asarray(b)*t
def smooth(a,b,x):
    t=np.clip((np.asarray(x,float)-a)/(b-a),0,1); return t*t*(3-2*t)
def nz(co,s=1,o=0): return np.array([noise.noise(Vector((c[0]*s+o,c[1]*s+o*1.7,c[2]*s-o))) for c in co])

def reset(): bpy.ops.wm.read_factory_settings(use_empty=True)
def make(v,f,name='p'):
    me=bpy.data.meshes.new(name); me.from_pydata([tuple(map(float,x)) for x in v],[],f); me.update()
    ob=bpy.data.objects.new(name,me); bpy.context.collection.objects.link(ob)
    bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-5)
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free(); return ob
def grid(fn,nu,nv,cu=False,cv=False):
    """fn(u,v) vectorised -> x,y,z ; cu/cv = closed directions"""
    U=np.linspace(0,1,nu+1)[:nu if cu else None]; V=np.linspace(0,1,nv+1)[:nv if cv else None]
    u,v=np.meshgrid(U,V,indexing='ij'); p=np.stack(np.broadcast_arrays(*fn(u,v)),-1).reshape(-1,3)
    a,b=len(U),len(V); f=[]
    for i in range(nu if cu else a-1):
        for j in range(nv if cv else b-1):
            i2=(i+1)%a; j2=(j+1)%b; f.append((i*b+j,i2*b+j,i2*b+j2,i*b+j2))
    return make(p,f)
def spline(pts,n=None,K=CubicSpline):
    pts=np.asarray(pts,float); d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(pts,axis=0),axis=1)+1e-6)]; d/=d[-1]
    return K(d,pts)
def lathe(prof,seg=40,n=48,sm=True,ripple=None):
    """prof = [(r,z)...]"""
    if sm: s=spline(prof,K=PchipInterpolator); f=lambda v:s(v)
    else:
        p=np.asarray(prof,float); d=np.linspace(0,1,len(p)); n=len(p)-1
        f=lambda v:np.stack([np.interp(v,d,p[:,0]),np.interp(v,d,p[:,1])],-1)
    def g(u,v):
        q=f(v); r=np.maximum(q[...,0],0); a=u*tau
        if ripple is not None: r=r*ripple(a,v)
        return r*np.cos(a),r*np.sin(a),q[...,1]
    return grid(g,seg,n,cu=True)
def tube(pts,rad,seg=12,n=32,flat=1.0):
    s=spline(pts); T=np.linspace(0,1,n+1); P=s(T); D=s(T,1); D/=np.linalg.norm(D,axis=1)[:,None]+1e-9
    up=np.array([0,0,1.]) if abs(D[0][2])<.9 else np.array([1.,0,0]); N=[]
    x=np.cross(D[0],up); x/=np.linalg.norm(x)
    for d in D: x=x-d*np.dot(x,d); x/=np.linalg.norm(x); N.append(x.copy())
    N=np.array(N); Bn=np.cross(D,N)
    r=np.array([rad(t) if callable(rad) else rad for t in T]); v=[];f=[]
    for i in range(n+1):
        for j in range(seg):
            a=j/seg*tau; v.append(P[i]+N[i]*math.cos(a)*r[i]+Bn[i]*math.sin(a)*r[i]*flat)
    for i in range(n):
        for j in range(seg): f.append((i*seg+j,i*seg+(j+1)%seg,(i+1)*seg+(j+1)%seg,(i+1)*seg+j))
    f.append(tuple(range(seg))); f.append(tuple(n*seg+j for j in range(seg))); return make(v,f)
def ball(r=1,loc=(0,0,0),sc=(1,1,1),nu=32,nv=20):
    def g(u,v):
        a=u*tau;b=v*pi; return (loc[0]+r*sc[0]*np.sin(b)*np.cos(a),loc[1]+r*sc[1]*np.sin(b)*np.sin(a),loc[2]+r*sc[2]*np.cos(b))
    return grid(g,nu,nv,cu=True)
def mod(ob,type,**k):
    m=ob.modifiers.new('m',type)
    for a,b in k.items(): setattr(m,a,b)
    dg=bpy.context.evaluated_depsgraph_get(); me=bpy.data.meshes.new_from_object(ob.evaluated_get(dg))
    ob.modifiers.clear(); ob.data=me; return ob
def box(sx,sy,sz,loc=(0,0,0),bev=.02,rot=(0,0,0),cuts=0):
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1)
    if cuts: bmesh.ops.subdivide_edges(bm,edges=bm.edges,cuts=cuts,use_grid_fill=True)
    me=bpy.data.meshes.new('b'); bm.to_mesh(me); bm.free(); ob=bpy.data.objects.new('b',me); bpy.context.collection.objects.link(ob)
    me.transform(Matrix.Diagonal((sx,sy,sz,1)))
    if bev: mod(ob,'BEVEL',width=bev,segments=3,limit_method='ANGLE')
    return xf(ob,loc,rot)
def xf(ob,loc=(0,0,0),rot=(0,0,0),sc=1):
    from mathutils import Euler
    if not hasattr(sc,'__len__'): sc=(sc,)*3
    ob.data.transform(Matrix.Translation(loc)@Euler(rot).to_matrix().to_4x4()@Matrix.Diagonal((*sc,1)))
    if sc[0]*sc[1]*sc[2]<0: ob.data.flip_normals()
    ob.data.update(); return ob
def cos(ob):
    a=np.empty(len(ob.data.vertices)*3); ob.data.vertices.foreach_get('co',a); return a.reshape(-1,3)
def setcos(ob,c): ob.data.vertices.foreach_set('co',np.asarray(c,float).ravel()); ob.data.update(); return ob
def jitter(ob,amt,s=2,o=0):
    c=cos(ob); n=np.array([noise.noise_vector(Vector(p)*s+Vector((o,o,o))) for p in c]); return setcos(ob,c+n*amt)
def P(ob,col,rough=.6,metal=0,emit=0,sway=0):
    me=ob.data; n=len(me.vertices); co=cos(ob)
    c=np.asarray(col(co) if callable(col) else (C(col) if isinstance(col,str) else col),float); c=np.broadcast_to(c,(n,3))
    a=me.attributes.new('Col','FLOAT_COLOR','POINT'); a.data.foreach_set('color',np.c_[c,np.ones(n)].ravel())
    for k,x in (('rough',rough),('metal',metal),('emit',emit),('sway',sway)):
        x=np.asarray(x(co) if callable(x) else x,float); at=me.attributes.new(k,'FLOAT','POINT'); at.data.foreach_set('value',np.broadcast_to(x,(n,)).copy())
    return ob
def grad(a,b,z0,z1,ax=2): a,b=C(a),C(b); return lambda co:mixc(a,b,smooth(z0,z1,co[:,ax]))

DIRS=[]
for i in range(56):
    z=1-(i+.5)/56*1.0; r=math.sqrt(1-z*z); DIRS.append((r*math.cos(i*2.39996),r*math.sin(i*2.39996),z))
def done(name,parts,ao=.85,ground=True,origin=None,dist=.8,angle=42,keep=False):
    bpy.ops.object.select_all(action='DESELECT')
    for p in parts: p.select_set(True)
    bpy.context.view_layer.objects.active=parts[0]
    if len(parts)>1: bpy.ops.object.join()
    ob=bpy.context.view_layer.objects.active; ob.name=name; me=ob.data; me.name=name
    me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); me.set_sharp_from_angle(angle=math.radians(angle))
    n=len(me.vertices); col=np.empty(n*4); me.attributes['Col'].data.foreach_get('color',col); col=col.reshape(-1,4)
    if ao:
        bm=bmesh.new(); bm.from_mesh(me)
        if ground:
            q=[bm.verts.new(p) for p in ((-9,-9,-.002),(9,-9,-.002),(9,9,-.002),(-9,9,-.002))]; bm.faces.new(q)
        bvh=BVHTree.FromBMesh(bm); bm.free(); occ=np.zeros(n)
        for i,v in enumerate(me.vertices):
            nn=v.normal; q=nn.to_track_quat('Z','Y') if nn.length>0 else Vector((0,0,1)).to_track_quat('Z','Y'); o=v.co+nn*.004; h=0
            for d in DIRS:
                hit=bvh.ray_cast(o,q@Vector(d),dist)
                if hit[0] is not None: h+=1-(hit[3]/dist)**.5*.9
            occ[i]=h/len(DIRS)
        k=(1-ao*np.clip(occ,0,1))[:,None]; tint=np.array([1.0,1.12,1.2]); col[:,:3]*=k**np.array([1.15,1.0,.92])
    me.attributes['Col'].data.foreach_set('color',col.ravel())
    g={k:np.empty(n) for k in('rough','emit','metal','sway')}
    for k in g: me.attributes[k].data.foreach_get('value',g[k])
    li=np.empty(len(me.loops),int); me.loops.foreach_get('vertex_index',li)
    for l in list(me.uv_layers): me.uv_layers.remove(l)
    for nm,a,b in(('UVMap','rough','emit'),('UV2','metal','sway')):
        me.uv_layers.new(name=nm); me.uv_layers[nm].data.foreach_set('uv',np.clip(np.c_[g[a][li],g[b][li]*(.5 if b=='emit' else 1)],0,1).ravel())
    for k in g: me.attributes.remove(me.attributes[k])
    me.color_attributes.active_color=me.color_attributes['Col']; me.color_attributes.render_color_index=0
    if origin is not None: me.transform(Matrix.Translation(-Vector(origin))); ob.location=origin
    print(f'  {name}: {n} verts'); return ob
def export(file,obs):
    bpy.ops.object.select_all(action='DESELECT')
    for o in obs:o.select_set(True)
    p=os.path.abspath(os.path.join(OUT,file))
    bpy.ops.export_scene.gltf(filepath=p,use_selection=True,export_format='GLB',export_yup=True,export_vertex_color='ACTIVE',export_all_vertex_colors=False,export_active_vertex_color_when_no_material=True,export_materials='NONE',export_animations=False,export_apply=True)
    print(file,os.path.getsize(p)//1024,'KB')
def onsurf(ob,origins,direction,off=0):
    bm=bmesh.new(); bm.from_mesh(ob.data); b=BVHTree.FromBMesh(bm); bm.free(); r=[]
    for o in origins:
        h=b.ray_cast(Vector(o),Vector(direction))
        if h[0] is not None: r.append(np.array(h[0]+h[1]*off))
    return np.array(r)
