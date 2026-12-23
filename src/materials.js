// Every surface shares one set of uniforms, so water, caustics, light shafts and night glow stay in sync.
import * as THREE from 'three';
export const U = {
  uTime:{value:0}, uFlat:{value:0}, uNight:{value:0}, uSun:{value:new THREE.Vector3(-.5,.82,.28).normalize()}, uSunCol:{value:new THREE.Color(1,.8,.55)},
  uMin:{value:new THREE.Vector3(-3,0,-3)}, uMax:{value:new THREE.Vector3(3,5,3)},
  uShallow:{value:new THREE.Color('#6fd6cf')}, uDeep:{value:new THREE.Color('#0f6f86')}, uDensity:{value:.05}, uMurk:{value:0}, uCaustic:{value:1}, uBeam:{value:0}, uDusk:{value:0}, uSeason:{value:0}, uWin:{value:1}, uSandA:{value:new THREE.Color('#d9b68e')}, uSandB:{value:new THREE.Color('#eed5b1')}, uBeamPos:{value:new THREE.Vector3()}, uLamps:{value:Array.from({length:12},()=>new THREE.Vector4())},
};
export const NOISE = /*glsl*/`
float h21(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h21(i),h21(i+vec2(1,0)),f.x),mix(h21(i+vec2(0,1)),h21(i+vec2(1,1)),f.x),f.y);}
float h31(vec3 p){p=fract(p*.1031);p+=dot(p,p.zyx+31.32);return fract((p.x+p.y)*p.z);}
float vn3(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(mix(h31(i),h31(i+vec3(1,0,0)),f.x),mix(h31(i+vec3(0,1,0)),h31(i+vec3(1,1,0)),f.x),f.y),mix(mix(h31(i+vec3(0,0,1)),h31(i+vec3(1,0,1)),f.x),mix(h31(i+vec3(0,1,1)),h31(i+vec3(1,1,1)),f.x),f.y),f.z);}
`;
export const WATER = NOISE + /*glsl*/`
uniform float uTime,uNight,uDensity,uMurk,uCaustic,uBeam; uniform vec3 uSun,uSunCol,uMin,uMax,uShallow,uDeep,uBeamPos;
float ridge(vec2 p){ float n=vn(p); return 1.-abs(2.*n-1.); }
float caustic(vec2 p){ float t=uTime*.32; vec2 w=vec2(vn(p*.9+t),vn(p*.9-t+7.))*1.3; float a=ridge(p*1.25+w+vec2(t*.6,-t*.4)),b=ridge(p*1.55-w.yx+vec2(-t*.5,t*.55)+3.7); float c=min(a,b)*.55+a*b*.45; return pow(c,5.)*2.6; }
uniform vec4 uLamps[12]; vec3 lamps(vec3 p,vec3 n){ float s=0.; for(int i=0;i<12;i++){ vec4 l=uLamps[i]; if(l.w<=0.) continue; vec3 d=l.xyz-p; float q=dot(d,d); s+=l.w*(.45+.55*max(dot(n,d)/sqrt(q+.01),0.))/(1.+q*2.6)*smoothstep(12.,3.,q); } return vec3(1.,.66,.30)*s*uNight; }
vec2 sunPlane(vec3 p){ return p.xz-uSun.xz/uSun.y*p.y; }
float inTank(vec3 p){ vec3 a=smoothstep(uMin-.12,uMin+.02,p)*smoothstep(uMax+.12,uMax-.02,p); return a.x*a.y*a.z; }
// ray length through the water box, from the eye to p
float waterLen(vec3 e,vec3 p,out vec3 mid){ vec3 d=p-e; float L=length(d); d/=L; vec3 iv=1./(d+vec3(1e-5)); vec3 a=(uMin-e)*iv,b=(uMax-e)*iv; vec3 mn=min(a,b),mx=max(a,b);
  float n=max(max(max(mn.x,mn.y),mn.z),0.),f=min(min(min(mx.x,mx.y),mx.z),L); mid=e+d*mix(n,f,.55); return max(f-n,0.); }
vec3 scatterCol(vec3 mid,vec3 rd){ float y=clamp((mid.y-uMin.y)/(uMax.y-uMin.y),0.,1.); vec3 c=mix(uDeep,uShallow,y*.75+.12);
  vec2 sp=sunPlane(mid); float sh=vn(sp*.85+vec2(uTime*.10,0.))*vn(sp*2.1-vec2(0.,uTime*.13)); sh=smoothstep(.22,.62,sh);
  float tow=pow(max(dot(rd,uSun),0.),2.); c*=.82+sh*(.75+tow)*mix(1.,.28,uNight)*(.35+.65*y); c+=uSunCol*tow*.10*(1.-uNight);
  float bm=smoothstep(1.5,.2,length(mid.xz-uBeamPos.xz)); c+=vec3(1.,.82,.5)*bm*uBeam*.55; return mix(c,vec3(.30,.42,.14)*(1.-.75*uNight),uMurk*.55); }
vec3 throughWater(vec3 c,vec3 e,vec3 p){ vec3 mid; float L=waterLen(e,p,mid); if(L<=0.) return c; vec3 T=exp(-L*uDensity*(1.+uMurk*1.6)*vec3(1.55,.80,.72)); return c*T+scatterCol(mid,normalize(p-e))*(1.-T); }
`;
const VDECL=/*glsl*/`attribute vec2 aux; varying vec2 vUv0,vAux; varying vec3 vW,vObj; uniform float uTime,uSwim,uAmp,uPhase;`;
/** kind: 'toy' buildings/props · 'fish' residents · 'puffy' / 'puffyfin' skinnable hero · 'sand' */
export function surface(kind='toy',o={}){
  const m=new THREE.MeshStandardMaterial({vertexColors:kind!=='sand',roughness:1,metalness:1,side:o.side??THREE.FrontSide,transparent:!!o.transparent,opacity:o.opacity??1});
  m.uniforms={uSwim:{value:0},uAmp:{value:.1},uPhase:{value:0},uSat:{value:1},uFlash:{value:0},uFlashCol:{value:new THREE.Color(1,.9,.6)},
    cMain:{value:new THREE.Color('#ff6a0a')},cBelly:{value:new THREE.Color('#ffd9a0')},cFin:{value:new THREE.Color('#fff0d8')},cSpot:{value:new THREE.Color('#ffffff')},uSpot:{value:0},uSpark:{value:0},...(o.uniforms||{})};
  if(o.paint){ m.uniforms.uPaint={value:new THREE.Color(o.paint)}; m.uniforms.uKey={value:new THREE.Color(o.from)}; }
  const P=kind.startsWith('puffy'), F=P||kind==='fish'; m.forceSinglePass=true;
  m.customProgramCacheKey=()=>kind+(o.key||'');
  m.onBeforeCompile=s=>{
    Object.assign(s.uniforms,U,m.uniforms);
    s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\n'+(kind==='sand'?'varying vec3 vW,vObj; varying vec2 vUv0,vAux;':VDECL))
     .replace('#include <begin_vertex>',kind==='sand'?'vec3 transformed=position; vObj=position; vUv0=vec2(.95,0.); vAux=vec2(0.);':/*glsl*/`
      vec3 transformed=position; vObj=position; vUv0=vec2(uv.x,(1.-uv.y)*2.); vAux=vec2(aux.x,1.-aux.y); float sw=vAux.y;
      vec3 org=vec3(modelMatrix[3].xyz);
      #ifdef USE_INSTANCING
      org+=instanceMatrix[3].xyz;
      #endif
      ${F?`float ph=uSwim+${kind==='fish'?'uTime*7.+float(gl_InstanceID)*2.1':'uPhase'};
      float bend=smoothstep(.22,-1.25,position.x); 
      transformed.z+=sin(ph+position.x*3.2)*bend*uAmp*1.5; transformed.z+=sin(ph*1.0+position.x*5.+position.y*4.)*sw*uAmp*.55; transformed.y+=cos(ph*.7+position.x*4.)*sw*uAmp*.28;`
      :`float w1=uTime*1.15+org.x*.7+org.z*.5; transformed.x+=(sin(w1+position.y*1.6)+.4*sin(w1*2.3+position.z*5.+position.x*3.))*sw*.16; transformed.z+=cos(w1*.8+position.y*1.3+position.x*4.)*sw*.10;`}`)
     .replace('#include <project_vertex>',`#include <project_vertex>
      vec4 wp_=vec4(transformed,1.);
      #ifdef USE_INSTANCING
      wp_=instanceMatrix*wp_;
      #endif
      vW=(modelMatrix*wp_).xyz;`);
    let f=s.fragmentShader.replace('#include <common>','#include <common>\nvarying vec2 vUv0,vAux; varying vec3 vW,vObj; uniform float uSat,uFlash,uSpot,uSpark,uFlat; uniform vec3 uFlashCol,cMain,cBelly,cFin,cSpot,uSandA,uSandB;'+WATER)
     .replace('#include <roughnessmap_fragment>','float roughnessFactor=clamp(vUv0.x'+(kind==='toy'?'+(vn3(vW*9.)-.5)*.12':'')+',.05,1.);')
     .replace('#include <metalnessmap_fragment>','float metalnessFactor=vAux.x;');
    if(o.paint) f=f.replace('#include <common>','#include <common>\nuniform vec3 uPaint,uKey;').replace('#include <color_fragment>',/*glsl*/`#include <color_fragment>
      { vec3 v=vColor.rgb; float vm=max(v.r,max(v.g,v.b))+1e-4,vl=min(v.r,min(v.g,v.b)),km=max(uKey.r,max(uKey.g,uKey.b)),kl=min(uKey.r,min(uKey.g,uKey.b)),vs=1.-vl/vm,ks=1.-kl/km;
        float mk=smoothstep(.93,.965,dot(normalize(v-vl+1e-5),normalize(uKey-kl+1e-5)))*smoothstep(.55*ks,.85*ks,vs)*smoothstep(.12,.36,vm/km)*(1.-vAux.x);
        diffuseColor.rgb=mix(diffuseColor.rgb,mix(uPaint,vec3(1.),clamp((ks-vs)/ks,0.,1.)*.8)*min(vm/km,1.15),mk); }`);
    if(kind==='toy') f=f.replace('#include <color_fragment>','#include <color_fragment>\n diffuseColor.rgb*=.90+.20*vn3(vW*2.3)*vn3(vW*17.)*2.;');
    if(kind==='sand') f=f.replace('#include <color_fragment>',/*glsl*/`
      float gr=h21(floor(vW.xz*46.)),g2=vn(vW.xz*1.1),rp=sin((vW.z+.35*sin(vW.x*1.3)+.5*vn(vW.xz*.8))*9.);
      diffuseColor.rgb=mix(uSandA,uSandB,g2); diffuseColor.rgb*=.93+.13*gr+.045*rp; diffuseColor.rgb=mix(diffuseColor.rgb,vec3(1.,.62,.5),step(.985,gr)*.6);
      float dp=smoothstep(-.02,-.30,vW.y); vec2 sd=vec2(atan(vW.z,vW.x)*9.,vW.y*9.); vec2 gp=vec2((vW.x+vW.z)*7.,vW.y*7.+floor(vW.x)*0.); vec2 ci=floor(gp); float md=9.,id=0.; for(int a=-1;a<=1;a++)for(int b=-1;b<=1;b++){ vec2 c=ci+vec2(a,b); vec2 o=vec2(h21(c),h21(c+7.3))*.7+.15; float d=length(gp-c-o); if(d<md){md=d;id=h21(c+3.1);} } vec3 pc=mix(vec3(.80,.36,.25),mix(vec3(.85,.66,.44),vec3(.12,.42,.46),step(.72,id)),step(.38,id))*(1.12-md*1.15); diffuseColor.rgb=mix(diffuseColor.rgb,pc,dp);`)
      .replace('#include <normal_fragment_maps>',/*glsl*/`#include <normal_fragment_maps>
      { float a=(vW.z+.35*sin(vW.x*1.3)+.5*vn(vW.xz*.8))*9.; vec3 wn=normalize(vec3((h21(floor(vW.xz*46.))-.5)*.22,1.,cos(a)*.20)); if(vW.y>-.03) normal=normalize(mix(normal,(viewMatrix*vec4(wn,0.)).xyz,.75)); }`);
    if(P) f=f.replace('#include <color_fragment>',/*glsl*/`
      vec3 mk=vColor.rgb; float belly=mk.r,ao=mk.g,tip=mk.b; vec3 q=vObj;
      vec3 pc=mix(cMain*(.86+.3*smoothstep(-.3,.45,q.y)),cBelly,belly*.92);
      float n1=vn3(q*3.1+vec3(4.,1.,7.)),n2=vn3(q*7.+2.); float sp=smoothstep(.50,.54,n1*.8+n2*.2)*uSpot; pc=mix(pc,cSpot,sp);
      ${kind==='puffy'?`float an=atan(q.z,q.y); float rx=q.x*17.; float row=floor(rx); vec2 sc=vec2(fract(rx)-.0,fract(an*7.6+mod(row,2.)*.5)-.5); float sd2=length(vec2(sc.x*.9,sc.y*1.15)); 
      float smask=smoothstep(.24,.04,q.x)*smoothstep(-.62,-.45,q.x)*(1.-belly*.55); float edge=smoothstep(.40,.60,sd2)-smoothstep(.62,.95,sd2)*.4; pc*=1.-edge*.26*smask; pc+=cBelly*(1.-smoothstep(.0,.45,sd2))*.12*smask; float glint=step(.90,h21(vec2(row,floor(an*7.6+mod(row,2.)*.5))))*smask*smoothstep(.42,.12,sd2)*.8;`:'float glint=0.; pc=mix(pc*1.05,cFin,smoothstep(.05,1.,tip)*.88);'}
      pc*=mix(.55,1.,ao); float star=step(.965,h31(floor(q*26.)))*uSpark; diffuseColor.rgb=pc; ${kind==='puffyfin'?'diffuseColor.a*=mix(1.,.74,smoothstep(.1,.9,tip));':''}`);
    f=f.replace('#include <lights_fragment_end>',/*glsl*/`#include <lights_fragment_end>
      float tk=inTank(vW); float cz=caustic(sunPlane(vW)); reflectedLight.directDiffuse*=1.+tk*uCaustic*(cz*1.9-.34);
      reflectedLight.indirectDiffuse+=diffuseColor.rgb*tk*mix(vec3(.13,.24,.25),vec3(.05,.09,.18),uNight)*(1.-metalnessFactor);
      reflectedLight.indirectDiffuse+=diffuseColor.rgb*lamps(vW,inverseTransformDirection(normal,viewMatrix))*2.1; reflectedLight.indirectDiffuse+=diffuseColor.rgb*metalnessFactor*mix(vec3(.30,.42,.42),vec3(.08,.13,.24),uNight)*tk;
      reflectedLight.indirectDiffuse+=diffuseColor.rgb*uBeam*1.2*vec3(1.,.82,.5)*smoothstep(1.7,.3,length(vW.xz-uBeamPos.xz))*tk;`)
     .replace('#include <opaque_fragment>',/*glsl*/`
      float fr=pow(1.-clamp(dot(normal,normalize(vViewPosition)),0.,1.),3.2);
      vec3 upc=mix(uShallow*1.25,vec3(.35,.5,1.)*.6,uNight); vec3 wn2=inverseTransformDirection(normal,viewMatrix);
      outgoingLight+=diffuseColor.rgb*fr*upc*(.35+.65*smoothstep(-.3,.8,wn2.y))*${F?'.62':'.45'}*inTank(vW);
      ${F?'outgoingLight+=diffuseColor.rgb*uSunCol*pow(max(dot(normalize(vW-cameraPosition),uSun),0.)*.5+.5,3.)*.22*(1.-uNight*.7);':''}
      ${kind==='puffyfin'?'outgoingLight+=diffuseColor.rgb*.22*smoothstep(.0,.9,vColor.b);':''}
      ${P?'outgoingLight+=(cBelly*glint*.35+vec3(.7,.85,1.)*star*(1.6+sin(uTime*4.+vObj.x*40.)))*mix(.7,1.,uNight);':''}
      float em=vUv0.y; outgoingLight+=diffuseColor.rgb*em*${F?'mix(.45,1.25,uNight)':'mix(.42,3.4,uNight)*uSat'};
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
export const ROOM=/*glsl*/`uniform sampler2D tDay,tNight; uniform float uDusk,uSeason,uWin; vec3 room(vec3 d){ vec2 uv=vec2(atan(d.z,d.x)*.15915494+.5,asin(clamp(d.y,-1.,1.))*.31830989+.5); vec3 a=textureGrad(tDay,uv,vec2(0.),vec2(0.)).rgb,b=textureGrad(tNight,uv,vec2(0.),vec2(0.)).rgb;
  a=mix(vec3(dot(a,vec3(.3,.6,.1))),a,.80)*vec3(1.,1.02,1.08); b=mix(vec3(dot(b,vec3(.3,.6,.1))),b,.78)*vec3(.92,.96,1.15); vec3 c=mix(a*1.05,b*.82,uNight)*mix(vec3(1.),vec3(1.22,.86,.80),uDusk);
  // the weather outside: 0 snow, 1 blossom, 2 fireflies, 3 leaves
  float wu=step(.150,uv.x)*step(uv.x,.258)+step(uv.x,.073)+step(.945,uv.x),wv=smoothstep(.465,.475,uv.y)*smoothstep(.66,.65,uv.y); float mk=wu*wv*mix(smoothstep(.35,.6,a.g),smoothstep(.02,.10,b.b-b.r),uNight);
  mk*=uWin; if(mk>.01){ float f=0.,g=0.; for(int i=0;i<3;i++){ float k=float(i); vec2 q=uv*vec2(2.,1.)*(84.+k*34.); q.y+=uTime*(uSeason<.5?2.2:1.5)*(1.+k*.35); q.x+=sin(uTime*.6+k*2.+q.y*.5)*(uSeason<.5?.35:.9)+k*7.3; vec2 ce=floor(q); float r=h21(ce+k*17.); vec2 p=fract(q)-.5-(vec2(r,fract(r*7.7))-.5)*.55; f+=smoothstep(.24,.08,length(p))*step(.66,r); vec2 q2=uv*vec2(2.,1.)*(30.+k*12.)+vec2(sin(uTime*.23+k),cos(uTime*.19+k))*.6; float r2=h21(floor(q2)+k*5.); g+=smoothstep(.24,.0,length(fract(q2)-.5))*step(.80,r2)*max(0.,sin(uTime*1.3+r2*40.)); } f=min(f,1.);
    if(uSeason<.5){ c=mix(c,c*vec3(.60,.72,.88),mk*(1.-uNight)); c+=vec3(.55,.60,.68)*f*mk; } else if(uSeason<1.5) c=mix(c,vec3(1.,.50,.66)*mix(1.,.45,uNight),f*mk*.85); else if(uSeason<2.5) c+=vec3(1.1,.85,.25)*g*mk*uNight; else c=mix(c,vec3(.90,.34,.07)*mix(1.,.45,uNight),f*mk*.85); }
  float l=dot(c,vec3(.33)); return c*(1.+3.2*smoothstep(.62,1.,l)); }`;
