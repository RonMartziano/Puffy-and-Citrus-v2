// art/raw/*.glb -> public/models/*.glb (meshopt; positions stay float because shaders read object space)
import {NodeIO} from '@gltf-transform/core'; import {EXTMeshoptCompression,KHRMeshQuantization} from '@gltf-transform/extensions';
import {weld,reorder,quantize} from '@gltf-transform/functions'; import {MeshoptEncoder} from 'meshoptimizer'; import fs from 'fs';
await MeshoptEncoder.ready; const io=new NodeIO().registerExtensions([EXTMeshoptCompression,KHRMeshQuantization]).registerDependencies({'meshopt.encoder':MeshoptEncoder});
for(const f of fs.readdirSync('art/raw')){const d=await io.read('art/raw/'+f);
 await d.transform(weld(),reorder({encoder:MeshoptEncoder}),quantize({pattern:/^(NORMAL|TEXCOORD_\d|COLOR_0)$/,quantizeColor:12,quantizeTexcoord:10,quantizeNormal:10}));
 d.createExtension(EXTMeshoptCompression).setRequired(true).setEncoderOptions({method:EXTMeshoptCompression.EncoderMethod.QUANTIZE});
 await io.write('public/models/'+f,d); const p=d.getRoot().listMeshes()[0].listPrimitives()[0]; console.log(f,(fs.statSync('public/models/'+f).size/1e6).toFixed(2)+'MB',p.listSemantics().map(s=>s+':'+p.getAttribute(s).getComponentSize()+p.getAttribute(s).getType()+(p.getAttribute(s).getNormalized()?'n':'')).join(' '))}
