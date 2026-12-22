import sys,os; sys.path.insert(0,os.path.dirname(__file__))
from lib import *
def shot(glb,names,out,cols=4,cell=2.6,res=(1600,1200),pitch=20,group=None):
    reset(); bpy.ops.import_scene.gltf(filepath=os.path.join(OUT,glb)); ob={o.name:o for o in bpy.data.objects if o.type=='MESH'}
    m=bpy.data.materials.new('m'); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; N=nt.nodes.new; L=nt.links.new
    a=N('ShaderNodeVertexColor'); a.layer_name=[x.name for x in list(ob.values())[0].data.color_attributes][0]
    u=N('ShaderNodeUVMap');u.uv_map='UVMap';s=N('ShaderNodeSeparateXYZ');L(u.outputs[0],s.inputs[0]);u2=N('ShaderNodeUVMap');u2.uv_map=[l.name for l in list(ob.values())[0].data.uv_layers][1];s2=N('ShaderNodeSeparateXYZ');L(u2.outputs[0],s2.inputs[0])
    L(a.outputs[0],b.inputs['Base Color']);L(s.outputs[0],b.inputs['Roughness']);L(s2.outputs[0],b.inputs['Metallic']);L(a.outputs[0],b.inputs['Emission Color']);L(s.outputs[1],b.inputs['Emission Strength'])
    keep=set()
    for i,n in enumerate(names):
        g=n if isinstance(n,(list,tuple)) else [n]; 
        for q in g:
            o=ob[q]; keep.add(q); o.location=o.location+Vector(((i%cols)*cell,0,-(i//cols)*cell*1.0)); o.data.materials.clear(); o.data.materials.append(m)
    for n,o in ob.items():
        if n not in keep: bpy.data.objects.remove(o)
    sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.samples=24; sc.cycles.use_denoising=False; sc.render.resolution_x,sc.render.resolution_y=res
    pr=bpy.context.preferences.addons['cycles'].preferences; pr.compute_device_type='METAL'; pr.get_devices(); [setattr(d,'use',True) for d in pr.devices]; sc.cycles.device='GPU'
    w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.55,.75,.85,1); w.node_tree.nodes['Background'].inputs[1].default_value=.7
    l=bpy.data.lights.new('s','SUN'); l.energy=3.5; l.angle=.1; lo=bpy.data.objects.new('s',l); lo.rotation_euler=(.7,.2,.6); sc.collection.objects.link(lo)
    rows=(len(names)-1)//cols+1; cx=(cols-1)*cell/2; cz=-(rows-1)*cell/2+.4*cell*.6; cam=bpy.data.cameras.new('c'); cam.type='ORTHO'; cam.ortho_scale=max(cols*cell,rows*cell*res[0]/res[1]); co=bpy.data.objects.new('c',cam); p=math.radians(pitch); co.location=(cx+3,-30*math.cos(p),cz+30*math.sin(p)); co.rotation_euler=(pi/2-p,0,.1); sc.collection.objects.link(co); sc.camera=co
    sc.view_settings.view_transform='Standard'; sc.render.filepath=os.path.abspath(out); bpy.ops.render.render(write_still=True)
pv=os.path.join(os.path.dirname(__file__),'preview'); os.makedirs(pv,exist_ok=True)
if __name__=='__main__':
    shot('city.glb',['shell_cottage','kelp_bed',('oyster','oyster_pearl'),'lantern','filter','coral_fan','coral_tube','coral_brain','seagrass','anemone','marbles','button_path'],pv+'/a.png',4,1.4)
    shot('city.glb',['teacup_cafe','teapot_house','greenhouse',('music_box','music_box_spin'),('clock_tower','clock_hour','clock_minute'),'castle'],pv+'/b.png',3,3.3)
    shot('city.glb',[('tree_isle','tree_0'),('tree_isle','tree_1'),('tree_isle','tree_2'),('tree_isle','tree_3'),('tree_isle','tree_4')][3:]+['tree_2','rock_a','rock_b'],pv+'/c.png',3,3.2)
    shot('characters.glb',[('citrus_body','citrus_eyeL','citrus_eyeR','citrus_smile'),'fish_tetra','fish_clown','fish_tang','fish_angel','fish_jelly','worker_snail','worker_crab','worker_shrimp','worker_seahorse',('puffy_body','puffy_fins','puffy_pecL','puffy_eyeL','puffy_smile','puffy_open')],pv+'/d.png',4,1.5)
