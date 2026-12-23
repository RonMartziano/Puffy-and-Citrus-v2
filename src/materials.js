// Every surface shares one set of uniforms, so water, caustics, light shafts and night glow stay in sync.
import * as THREE from 'three';
export const U = {
  uTime:{value:0}, uFlat:{value:0}, uNight:{value:0}, uSun:{value:new THREE.Vector3(-.5,.82,.28).normalize()}, uSunCol:{value:new THREE.Color(1,.8,.55)},
  uMin:{value:new THREE.Vector3(-3,0,-3)}, uMax:{value:new THREE.Vector3(3,5,3)},
  uShallow:{value:new THREE.Color('#6fd6cf')}, uDeep:{value:new THREE.Color('#0f6f86')}, uFog:{value:new THREE.Vector2(14,16)}, uMurk:{value:0}, uCaustic:{value:1}, uBeam:{value:0}, uDusk:{value:0}, uSandA:{value:new THREE.Color('#d9b68e')}, uSandB:{value:new THREE.Color('#eed5b1')}, uBeamPos:{value:new THREE.Vector3()}, uLamps:{value:Array.from({length:12},()=>new THREE.Vector4())},
};
export const NOISE = /*glsl*/`
float h21(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h21(i),h21(i+vec2(1,0)),f.x),mix(h21(i+vec2(0,1)),h21(i+vec2(1,1)),f.x),f.y);}
float h31(vec3 p){p=fract(p*.1031);p+=dot(p,p.zyx+31.32);return fract((p.x+p.y)*p.z);}
float vn3(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(mix(h31(i),h31(i+vec3(1,0,0)),f.x),mix(h31(i+vec3(0,1,0)),h31(i+vec3(1,1,0)),f.x),f.y),mix(mix(h31(i+vec3(0,0,1)),h31(i+vec3(1,0,1)),f.x),mix(h31(i+vec3(0,1,1)),h31(i+vec3(1,1,1)),f.x),f.y),f.z);}
`;
export const WATER = NOISE + /*glsl*/`
uniform float uTime,uNight,uDusk,uMurk,uCaustic,uBeam; uniform vec2 uFog; uniform vec3 uSun,uSunCol,uMin,uMax,uShallow,uDeep,uBeamPos;
float ridge(vec2 p){ float n=vn(p); return 1.-abs(2.*n-1.); }
float caustic(vec2 p){ float t=uTime*.32; vec2 w=vec2(vn(p*.9+t),vn(p*.9-t+7.))*1.3; float a=ridge(p*1.25+w+vec2(t*.6,-t*.4)),b=ridge(p*1.55-w.yx+vec2(-t*.5,t*.55)+3.7); float c=min(a,b)*.55+a*b*.45; return pow(c,5.)*2.6; }
uniform vec4 uLamps[12]; vec3 lamps(vec3 p,vec3 n){ float s=0.; for(int i=0;i<12;i++){ vec4 l=uLamps[i]; if(l.w<=0.) continue; vec3 d=l.xyz-p; float q=dot(d,d); s+=l.w*(.45+.55*max(dot(n,d)/sqrt(q+.01),0.))/(1.+q*2.6)*smoothstep(12.,3.,q); } return vec3(1.,.66,.30)*s*uNight; }
vec2 sunPlane(vec3 p){ return p.xz-uSun.xz/uSun.y*p.y; }
// How close a point is to the town: 1 inside it, fading over the open sand around it.
float inTown(vec3 p){ vec2 o=max(abs(p.xz)-uMax.xz,0.); return exp(-dot(o,o)*.012); }
// The open water in every direction: pale and bright ahead, deeper below, sun and moving light above.
vec3 sea(vec3 d){ float h=d.y; vec3 c=mix(uDeep,uShallow,smoothstep(-.42,.34,h)); c=mix(c,uShallow*1.18+.05,smoothstep(.18,.95,h)*(1.-.55*uNight));
  vec3 s=normalize(vec3(-.34,.80,-.62)); float g=max(dot(d,s),0.); c+=uSunCol*(pow(g,5.)*.34+pow(g,26.)*.55)*mix(1.,.34,uNight);
  float a=atan(d.x+.34,-d.z+.2)*7.; float ray=vn(vec2(a+uTime*.05,1.))*vn(vec2(a*2.3-uTime*.07,5.)); c+=uShallow*smoothstep(.16,.62,ray)*smoothstep(-.12,.45,h)*.24*mix(1.,.5,uNight);
  if(h>.12){ vec2 q=d.xz/h*1.7; c+=mix(uSunCol,vec3(1.),.6)*caustic(q)*smoothstep(.12,.6,h)*.16*mix(1.,.4,uNight); }
  return mix(c,vec3(.42,.55,.22)*mix(1.,.3,uNight),uMurk*.42); }
// Nothing between the player and the town is ever tinted. Only what lies beyond it melts into the water.
vec3 throughWater(vec3 c,vec3 e,vec3 p){ vec3 d=p-e; float L=length(d); float f=1.-exp(-pow(max(L-uFog.x,0.)/uFog.y,1.35)); return mix(c,sea(d/L),f*.97); }
`;
const VDECL=/*glsl*/`attribute vec2 aux; varying vec2 vUv0,vAux; varying vec3 vW,vObj; uniform float uTime,uSwim,uAmp,uPhase;`;
// A face drawn on the skin, never modelled: it can slide round the body to stay in view, and every feature is a number to animate.
// Coordinates are angles on the body, so eyes stay round and close together from wherever you look.
const FACE=/*glsl*/`varying vec3 vF; varying float vLid; uniform vec3 uFc,uFe; uniform vec4 uEye,uMouth; uniform vec2 uGaze; uniform float uHap,uCheek,uBrow,uPupil,uShine;
const vec3 INK=vec3(.021,.014,.055);
float line(float d,float w,float a){ return 1.-smoothstep(w-a,w+a,d); }
void over(inout vec4 o,vec3 c,float a){ o=vec4(mix(o.rgb,c,a),a+o.a*(1.-a)); }
vec4 face(vec3 q){ vec3 d=normalize((q-uFc)/uFe),f=normalize(vF),r=normalize(cross(vec3(0.,1.,0.),f)),u=cross(f,r); float df=dot(d,f); vec2 p=vec2(atan(dot(d,r),df),asin(clamp(dot(d,u),-1.,1.)))/uEye.w; float w=max(length(fwidth(d))*.62/uEye.w,.004); vec4 o=vec4(0.); if(df<.02) return o;
  float R=uEye.z,my=uMouth.w; vec2 hp=mat2(.90,.43,-.43,.90)*(p-vec2(-.52,.72)); over(o,vec3(1.),uShine*line(length(hp/vec2(1.45,.74)),.21,.02));
  for(int i=0;i<2;i++){ float s=i==0?-1.:1.; vec2 ck=(p-vec2(s*(uEye.x+R*.98),uEye.y-R*1.06))/vec2(1.28,.86); over(o,vec3(1.,.16,.20),uCheek*.62*line(length(ck),.112,.03+w)); }
  for(int i=0;i<2;i++){ float s=i==0?-1.:1.; vec2 e=p-vec2(s*uEye.x,uEye.y); float op=1.-vLid,el=length(e/vec2(1.,1.10));
    if(abs(uHap)>.5){ float k=e.x/(R*.80),y=sign(uHap)*R*(.34-.74*k*k); float ds=length(vec2(max(abs(e.x)-R*.72,0.),(e.y-y)/sqrt(1.+k*k*2.4))); over(o,INK,line(ds,.040,w)); continue; }
    float yl=mix(-R*.66,R*1.32,op)-.42*e.x*e.x/R; float top=1.-smoothstep(yl-w,yl+w,e.y);
    over(o,INK,line(el,R+.017,w)*(1.-smoothstep(yl+.02-w,yl+.02+w,e.y))); over(o,vec3(1.,.985,.96),line(el,R,w)*top);
    vec2 g=e-vec2(uGaze.x*R*.34-s*R*.12,uGaze.y*R*.30); float pr=R*.70*uPupil,gl=length(g); float ins=line(el,R-.008,w)*top; over(o,mix(vec3(.030,.018,.060),vec3(.20,.075,.045),smoothstep(-.05,-.95,g.y/pr)*.9),line(gl,pr,w)*ins);
    over(o,vec3(1.),line(length(g-vec2(-.30,.36)*pr),pr*.33,w)*ins); over(o,vec3(1.),line(length(g-vec2(.34,-.34)*pr),pr*.15,w)*ins*.9);
    if(abs(uBrow)>.02){ vec2 b=e-vec2(0.,R*1.36+.03*uBrow); b.y+=s*b.x*.50*uBrow; over(o,INK,line(length(vec2(max(abs(b.x)-R*.46,0.),b.y)),.028,w)*min(1.,abs(uBrow)*1.6)); } }
  vec2 m=p-vec2(0.,my); float O=uMouth.y,rd=uMouth.z;
  if(O<.05){ float W=.155,k=m.x/W,y=uMouth.x*(k*k-.55)*.085; over(o,INK,line(length(vec2(max(abs(m.x)-W,0.),(m.y-y)/sqrt(1.+k*k*.9))),.027,w)); }
  else { float W=mix(.185,.105,rd)*(.75+.25*O),h=O*mix(.215,.13,rd),t=1.-m.x*m.x/(W*W); if(t>0.){ float q_=sqrt(t),lo=-h*q_,hi=mix(.022*(1.-t),h*q_,rd); float in_=smoothstep(lo-w,lo+w,m.y)*(1.-smoothstep(hi-w,hi+w,m.y)); over(o,vec3(.16,.012,.030),in_); over(o,vec3(.95,.17,.18),in_*line(length((m-vec2(0.,-h*1.02))/vec2(1.25,1.)),h*.62,w)); } }
  return o; }`;
// Each body that carries a face: centre and radii of the round part, eye spacing/height/size and overall scale.
export const FACES={puffy:{c:[0,0,0],e:[.466,.448,.472],eye:[.315,.13,.268,1],my:-.265},citrus:{c:[0,0,0],e:[.42,.395,.42],eye:[.315,.09,.268,1],my:-.30},
 tetra:{c:[.08,0,0],e:[.36,.255,.215],eye:[.36,.10,.31,1.12],my:-.30},clown:{c:[.10,.01,0],e:[.37,.325,.285],eye:[.34,.10,.29,1.02],my:-.28},tang:{c:[.08,0,0],e:[.37,.345,.235],eye:[.36,.06,.29,.98],my:-.31},angel:{c:[.05,0,0],e:[.35,.36,.185],eye:[.36,.04,.28,.94],my:-.32},guppy:{c:[.06,0,0],e:[.36,.205,.175],eye:[.36,.10,.31,1.12],my:-.30},puffer:{c:[0,0,0],e:[.389,.338,.36],eye:[.36,.12,.30,1],my:-.26,round:1}};
const faceU=k=>{ const F=FACES[k]; return {uFc:{value:new THREE.Vector3(...F.c)},uFe:{value:new THREE.Vector3(...F.e)},uEye:{value:new THREE.Vector4(...F.eye)},uMouth:{value:new THREE.Vector4(1,F.round?.35:0,F.round?1:0,F.my)},uGaze:{value:new THREE.Vector2()},uHap:{value:0},uCheek:{value:1},uBrow:{value:0},uPupil:{value:1},uShine:{value:.5},uLid:{value:0},uTurn:{value:0},uTilt:{value:0}}; };
/** kind: 'toy' buildings/props · 'fish' residents · 'puffy' / 'puffyfin' / 'puffytail' skinnable hero · 'citrus' · 'sand'. o.face picks a face from FACES. */
export function surface(kind='toy',o={}){
  const m=new THREE.MeshStandardMaterial({vertexColors:kind!=='sand',roughness:1,metalness:1,side:o.side??THREE.FrontSide,transparent:!!o.transparent,opacity:o.opacity??1});
  m.uniforms={uSwim:{value:0},uAmp:{value:.1},uPhase:{value:0},uSat:{value:1},uFlash:{value:0},uFlashCol:{value:new THREE.Color(1,.9,.6)},
    cMain:{value:new THREE.Color('#ff6a0a')},cBelly:{value:new THREE.Color('#ffd9a0')},cFin:{value:new THREE.Color('#fff0d8')},cSpot:{value:new THREE.Color('#ffffff')},uSpot:{value:0},uSpark:{value:0},uWob:{value:new THREE.Vector3()},uTl:{value:Array.from({length:7},()=>new THREE.Vector3())},...(o.face?faceU(o.face):{}),...(o.uniforms||{})};
  if(o.paint){ m.uniforms.uPaint={value:new THREE.Color(o.paint)}; m.uniforms.uKey={value:new THREE.Color(o.from)}; }
  const P=kind.startsWith('puffy'), F=P||kind==='fish', X=!!o.face, soft=P||kind==='citrus'; m.forceSinglePass=true;
  m.customProgramCacheKey=()=>kind+(o.key||'')+(X?'f':'');
  m.onBeforeCompile=s=>{
    Object.assign(s.uniforms,U,m.uniforms);
    s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\n'+(kind==='sand'?'varying vec3 vW,vObj; varying vec2 vUv0,vAux;':VDECL)+(soft?'uniform vec3 uWob;':'')+(X?'varying vec3 vF; varying float vLid; uniform float uTurn,uTilt,uLid;':'')+(kind==='puffytail'?/*glsl*/`uniform vec3 uTl[7]; vec3 tP,tX,tY,tZ; float tS;
      void tailAt(float x){ tS=max((-.53-x)/.85,0.); float k=min(tS,.9999)*6.; int i=int(k); float f=k-float(i); vec3 b=uTl[i],c=uTl[i+1],a=i>0?uTl[i-1]:b*2.-c,d=i<5?uTl[i+2]:c*2.-b; tP=.5*(2.*b+(c-a)*f+(2.*a-5.*b+4.*c-d)*f*f+(3.*b-a-3.*c+d)*f*f*f); vec3 t=.5*((c-a)+2.*(2.*a-5.*b+4.*c-d)*f+3.*(3.*b-a-3.*c+d)*f*f); tX=-normalize(t); tZ=normalize(cross(tX,vec3(0.,1.,0.))); tY=cross(tZ,tX); tP-=tX*max(tS-1.,0.)*.85; }`:''))
     .replace('#include <beginnormal_vertex>',kind==='puffytail'?'tailAt(position.x); vec3 objectNormal=normalize(tX*normal.x+tY*normal.y+tZ*normal.z);':'#include <beginnormal_vertex>')
     .replace('#include <begin_vertex>',kind==='sand'?'vec3 transformed=position; vObj=position; vUv0=vec2(.95,0.); vAux=vec2(0.);':/*glsl*/`
      vec3 transformed=position; vObj=position; vUv0=vec2(uv.x,(1.-uv.y)*2.); vAux=vec2(aux.x,1.-aux.y); float sw=vAux.y;
      vec3 org=vec3(modelMatrix[3].xyz);
      #ifdef USE_INSTANCING
      org+=instanceMatrix[3].xyz;
      #endif
      ${X?`vLid=uLid; float ta=uTurn; ${kind==='fish'?`
      #ifdef USE_INSTANCING
      mat3 bm=mat3(modelMatrix)*mat3(instanceMatrix);
      #else
      mat3 bm=mat3(modelMatrix);
      #endif
      vec3 lc=(cameraPosition-org)*bm; ta=clamp(atan(-lc.z,lc.x),-1.05,1.05); float id=float(gl_InstanceID),bt=fract(uTime*.21+id*.37); vLid=smoothstep(.965,.98,bt)*(1.-smoothstep(.985,1.,bt));`:''} vF=vec3(cos(ta)*cos(uTilt),sin(uTilt),-sin(ta)*cos(uTilt));`:''}
      ${kind==='fish'?`float ph=uTime*7.+float(gl_InstanceID)*2.1,bend=smoothstep(.10,-1.1,position.x); transformed.z+=sin(ph+position.x*3.2)*bend*uAmp*1.5+sin(ph+position.x*5.+position.y*4.)*sw*uAmp*.55; transformed.y+=cos(ph*.7+position.x*4.)*sw*uAmp*.28;`
      :kind==='puffytail'?`transformed=tP+tY*(position.y-.02)+tZ*position.z; transformed+=tZ*sin(uPhase*1.7+tS*5.+position.y*4.)*tS*tS*.035;`
      :soft?`transformed+=uWob*(position.y*.9+max(sw,0.)*.55); transformed.z+=sin(uPhase+position.x*5.)*sw*.035;`
      :`float w1=uTime*1.15+org.x*.7+org.z*.5; transformed.x+=(sin(w1+position.y*1.6)+.4*sin(w1*2.3+position.z*5.+position.x*3.))*sw*.16; transformed.z+=cos(w1*.8+position.y*1.3+position.x*4.)*sw*.10;`}`)
     .replace('#include <project_vertex>',`#include <project_vertex>
      vec4 wp_=vec4(transformed,1.);
      #ifdef USE_INSTANCING
      wp_=instanceMatrix*wp_;
      #endif
      vW=(modelMatrix*wp_).xyz;`);
    let f=s.fragmentShader.replace('#include <common>','#include <common>\nvarying vec2 vUv0,vAux; varying vec3 vW,vObj; uniform float uSat,uFlash,uSpot,uSpark,uFlat; uniform vec3 uFlashCol,cMain,cBelly,cFin,cSpot,uSandA,uSandB;'+WATER+(X?FACE:''))
     .replace('#include <roughnessmap_fragment>','float roughnessFactor=clamp(vUv0.x'+(kind==='toy'?'+(vn3(vW*9.)-.5)*.12':'')+',.05,1.);')
     .replace('#include <metalnessmap_fragment>','float metalnessFactor=vAux.x;');
    if(o.paint) f=f.replace('#include <common>','#include <common>\nuniform vec3 uPaint,uKey;').replace('#include <color_fragment>',/*glsl*/`#include <color_fragment>
      { vec3 v=vColor.rgb; float vm=max(v.r,max(v.g,v.b))+1e-4,vl=min(v.r,min(v.g,v.b)),km=max(uKey.r,max(uKey.g,uKey.b)),kl=min(uKey.r,min(uKey.g,uKey.b)),vs=1.-vl/vm,ks=1.-kl/km;
        float mk=smoothstep(.93,.965,dot(normalize(v-vl+1e-5),normalize(uKey-kl+1e-5)))*smoothstep(.55*ks,.85*ks,vs)*smoothstep(.12,.36,vm/km)*(1.-vAux.x);
        diffuseColor.rgb=mix(diffuseColor.rgb,mix(uPaint,vec3(1.),clamp((ks-vs)/ks,0.,1.)*.8)*min(vm/km,1.15),mk); }`);
    if(kind==='toy') f=f.replace('#include <color_fragment>','#include <color_fragment>\n diffuseColor.rgb*=.90+.20*vn3(vW*2.3)*vn3(vW*17.)*2.;');
    if(kind==='sand') f=f.replace('#include <color_fragment>',/*glsl*/`
      float nr=inTown(vW)*smoothstep(46.,16.,distance(vW,cameraPosition)),gr=h21(floor(vW.xz*46.)),g2=vn(vW.xz*.55)*.6+vn(vW.xz*.13)*.4,rp=sin((vW.z+.35*sin(vW.x*1.3)+.5*vn(vW.xz*.8))*9.);
      diffuseColor.rgb=mix(uSandA,uSandB,smoothstep(.2,.8,g2)); diffuseColor.rgb*=1.+nr*(.10*gr-.05+.035*rp);`)
      .replace('#include <normal_fragment_maps>',/*glsl*/`#include <normal_fragment_maps>
      { float a=(vW.z+.35*sin(vW.x*1.3)+.5*vn(vW.xz*.8))*9.; vec3 wn=normalize(vec3((h21(floor(vW.xz*46.))-.5)*.22,1.,cos(a)*.20)); normal=normalize(mix(normal,(viewMatrix*vec4(wn,0.)).xyz,.6*inTown(vW)*smoothstep(46.,16.,distance(vW,cameraPosition)))); }`);
    if(P) f=f.replace('#include <color_fragment>',/*glsl*/`
      vec3 mk=vColor.rgb; float belly=mk.r,ao=mk.g,tip=mk.b; vec3 q=vObj;
      vec3 pc=mix(cMain*(.92+.16*smoothstep(-.3,.45,q.y)),cBelly,belly*.94);
      float n1=vn3(q*3.1+vec3(4.,1.,7.)),n2=vn3(q*7.+2.); float sp=smoothstep(.50,.54,n1*.8+n2*.2)*uSpot; pc=mix(pc,cSpot,sp);
      ${kind==='puffy'?'':'pc=mix(pc*1.05,cFin,smoothstep(.05,1.,tip)*.88);'}
      pc*=mix(.55,1.,ao); float star=step(.965,h31(floor(q*26.)))*uSpark; diffuseColor.rgb=pc; `);
    if(X) f=f.replace('float roughnessFactor=','vec4 fc=face(vObj)*step(vAux.y,.02); diffuseColor.rgb=diffuseColor.rgb*(1.-fc.a)+fc.rgb; float roughnessFactor=');
    f=f.replace('#include <lights_fragment_end>',/*glsl*/`#include <lights_fragment_end>
      float tk=inTown(vW); float cz=caustic(sunPlane(vW)); reflectedLight.directDiffuse*=1.+tk*uCaustic*(cz*${kind==='sand'?'1.15-.16':F||soft?'.22-.02':'.42-.05'});
      reflectedLight.indirectDiffuse+=diffuseColor.rgb*tk*mix(${soft?'vec3(.44,.44,.42)':'vec3(.32,.35,.36)'},vec3(.13,.17,.34),uNight)*(1.-metalnessFactor);
      reflectedLight.indirectDiffuse+=diffuseColor.rgb*lamps(vW,inverseTransformDirection(normal,viewMatrix))*2.1; reflectedLight.indirectDiffuse+=diffuseColor.rgb*metalnessFactor*mix(vec3(.30,.42,.42),vec3(.08,.13,.24),uNight)*tk;
      reflectedLight.indirectDiffuse+=diffuseColor.rgb*uBeam*1.2*vec3(1.,.82,.5)*smoothstep(1.7,.3,length(vW.xz-uBeamPos.xz))*tk;`)
     .replace('#include <opaque_fragment>',/*glsl*/`
      float fr=pow(1.-clamp(dot(normal,normalize(vViewPosition)),0.,1.),3.2);
      vec3 upc=mix(uShallow*1.25,vec3(.35,.5,1.)*.6,uNight); vec3 wn2=inverseTransformDirection(normal,viewMatrix);
      outgoingLight+=diffuseColor.rgb*fr*upc*(.35+.65*smoothstep(-.3,.8,wn2.y))*${F?'.62':'.45'}*inTown(vW);
      ${F?'outgoingLight+=diffuseColor.rgb*uSunCol*pow(max(dot(normalize(vW-cameraPosition),uSun),0.)*.5+.5,3.)*.22*(1.-uNight*.7);':''}
      ${kind==='puffyfin'||kind==='puffytail'?'outgoingLight+=diffuseColor.rgb*.20*smoothstep(.0,.9,vColor.b);':''}
      ${P?'outgoingLight+=(vec3(.7,.85,1.)*star*(1.6+sin(uTime*4.+vObj.x*40.)))*mix(.7,1.,uNight);':''}
      float em=vUv0.y; outgoingLight+=diffuseColor.rgb*em*${F?'mix(.45,1.25,uNight)':'mix(.42,3.4,uNight)*uSat'};
      ${X?'outgoingLight=outgoingLight*(1.-fc.a*.72)+fc.rgb*.72*mix(1.02,.80,uNight);':''}
      outgoingLight=mix(outgoingLight,uFlashCol*1.4,uFlash);
      outgoingLight=throughWater(outgoingLight,cameraPosition,vW);
      // catalogue pictures: flat colour with one shadow tone, then a pass of normals and depth for the ink lines
      if(uFlat>.5){ vec3 nn=normalize(normal); outgoingLight=uFlat>1.5?vec3(nn.xy*.5+.5,gl_FragCoord.z):diffuseColor.rgb*mix(vec3(.60,.52,.74),vec3(1.),smoothstep(.0,.07,dot(nn,vec3(-.42,.66,.62)))); diffuseColor.a=1.; }
      #include <opaque_fragment>`);
    s.fragmentShader=f; };
  return m;
}
const V=/*glsl*/`varying vec3 vW,vN; varying vec2 vUv_; void main(){vUv_=uv; vec4 w=modelMatrix*vec4(position,1.); vW=w.xyz; vN=normalize(mat3(modelMatrix)*normal); gl_Position=projectionMatrix*viewMatrix*w;}`;
export function raw(frag,o={}){ return new THREE.ShaderMaterial({uniforms:{...U,...(o.uniforms||{})},vertexShader:o.vertex||V,fragmentShader:'varying vec3 vW,vN; varying vec2 vUv_;'+WATER+(o.head||'')+frag,transparent:o.transparent??true,depthWrite:o.depthWrite??false,side:o.side??THREE.FrontSide,blending:o.blending??THREE.NormalBlending,premultipliedAlpha:!!o.pre}); }
