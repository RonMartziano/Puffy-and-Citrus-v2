// HDR scene -> bloom chain -> depth of field -> filmic grade. Hand-rolled to stay cheap on phones.
import * as THREE from 'three';
const vs='varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}';
const mat=(fs,u)=>new THREE.ShaderMaterial({vertexShader:vs,fragmentShader:'varying vec2 v;'+fs,uniforms:u,depthTest:false,depthWrite:false});
export class Post{
  constructor(r,q){ this.r=r; this.q=q; this.cam=new THREE.OrthographicCamera(-1,1,1,-1,0,1); this.quad=new THREE.Mesh(new THREE.PlaneGeometry(2,2)); this.quad.frustumCulled=false; this.sc=new THREE.Scene(); this.sc.add(this.quad);
    const o={type:THREE.HalfFloatType,depthBuffer:false}; this.rt=new THREE.WebGLRenderTarget(4,4,{type:THREE.HalfFloatType,samples:q.msaa}); this.rt.depthTexture=new THREE.DepthTexture(4,4,THREE.UnsignedIntType);
    this.down=[];this.up=[]; for(let i=0;i<5;i++){this.down.push(new THREE.WebGLRenderTarget(4,4,o));this.up.push(new THREE.WebGLRenderTarget(4,4,o));}
    this.mPre=mat(`uniform sampler2D t;uniform vec2 px;void main(){vec3 c=vec3(0.);float w=0.;for(int x=-1;x<=1;x++)for(int y=-1;y<=1;y++){vec3 s=min(texture2D(t,v+vec2(x,y)*px).rgb,vec3(9.));float l=max(s.r,max(s.g,s.b));float k=1./(1.+l);s*=smoothstep(1.0,2.4,l);c+=s*k;w+=k;}gl_FragColor=vec4(c/w,1.);}`,{t:{value:null},px:{value:new THREE.Vector2()}});
    this.mDown=mat(`uniform sampler2D t;uniform vec2 px;void main(){vec3 c=texture2D(t,v).rgb*4.;c+=texture2D(t,v+px).rgb+texture2D(t,v-px).rgb+texture2D(t,v+vec2(px.x,-px.y)).rgb+texture2D(t,v+vec2(-px.x,px.y)).rgb;gl_FragColor=vec4(c/8.,1.);}`,{t:{value:null},px:{value:new THREE.Vector2()}});
    this.mUp=mat(`uniform sampler2D t,b;uniform vec2 px;void main(){vec3 c=vec3(0.);c+=texture2D(t,v+vec2(-2.,0.)*px).rgb+texture2D(t,v+vec2(2.,0.)*px).rgb+texture2D(t,v+vec2(0.,2.)*px).rgb+texture2D(t,v+vec2(0.,-2.)*px).rgb;c+=2.*(texture2D(t,v+px).rgb+texture2D(t,v-px).rgb+texture2D(t,v+vec2(px.x,-px.y)).rgb+texture2D(t,v+vec2(-px.x,px.y)).rgb);gl_FragColor=vec4(texture2D(b,v).rgb+c/12.*1.05,1.);}`,{t:{value:null},b:{value:null},px:{value:new THREE.Vector2()}});
    this.mOut=mat(`uniform sampler2D t,tB,tD;uniform vec2 px;uniform float near,far,focus,range,ap,time,night,fade,sat;
      float lin(float d){float z=d*2.-1.;return 2.*near*far/(far+near-z*(far-near));}
      float coc(float z){return clamp((abs(z-focus)-range)/z*ap,0.,1.);}
      vec3 tone(vec3 x){ x*=.92; float p=max(x.r,max(x.g,x.b)); float s=.62; float np=p<s?p:1.-(1.-s)*(1.-s)/(p+1.-2.*s); x*=np/max(p,1e-4); float g=1.-1./(.18*max(p-np,0.)+1.); return mix(x,vec3(np),g); }
      void main(){ float z0=lin(texture2D(tD,v).r); float c0=coc(z0); vec3 a=texture2D(t,v).rgb; float w=1.; float rot=fract(sin(dot(v,vec2(12.9,78.2)))*43758.5)*.6;
      ${q.dof?`if(c0>.02||ap>1.2){ for(int i=1;i<${q.dof};i++){ float f=float(i); float r=sqrt(f/${q.dof}.); float an=f*2.39996+rot; vec2 o=vec2(cos(an),sin(an))*r*px*11.; vec2 u=v+o*max(c0,.55); float z=lin(texture2D(tD,u).r); float c=coc(z); float k=z>z0-.4?min(c,c0+.15*c):c; k*=step(r*.9,max(k,c0)+.05); vec3 s=min(texture2D(t,u).rgb,vec3(6.)); a+=s*k; w+=k; } } a/=w;`:''}
      vec3 col=a+texture2D(tB,v).rgb*mix(.055,.10,night);
      col=tone(col); col=mix(vec3(dot(col,vec3(.25,.65,.10))),col,sat);
      col=mix(col,col*col*(3.-2.*col),.30); col*=mix(vec3(1.03,1.,.965),vec3(.95,.985,1.07),night); col+=vec3(.0,.006,.012)*(1.-col);
      vec2 q=v-.5; col*=1.-dot(q,q)*.62; col*=fade; col=mix(col*12.92,1.055*pow(max(col,vec3(0.)),vec3(1./2.4))-.055,step(.0031308,col));
      col+=(fract(sin(dot(gl_FragCoord.xy+time*61.,vec2(12.9898,78.233)))*43758.5453)-.5)*.014; gl_FragColor=vec4(col,1.); }`,
      {t:{value:null},tB:{value:null},tD:{value:null},px:{value:new THREE.Vector2()},near:{value:.1},far:{value:200},focus:{value:10},range:{value:3},ap:{value:.9},time:{value:0},night:{value:0},fade:{value:1},sat:{value:1.16}}); }
  size(w,h){ this.w=w;this.h=h; this.rt.setSize(w,h); let a=w,b=h; for(let i=0;i<5;i++){a=Math.max(2,a>>1);b=Math.max(2,b>>1);this.down[i].setSize(a,b);this.up[i].setSize(a,b);} }
  pass(m,t){ this.quad.material=m; this.r.setRenderTarget(t); this.r.render(this.sc,this.cam); }
  render(scene,cam,time){ const r=this.r; r.setRenderTarget(this.rt); r.render(scene,cam); const D=this.down,p=this.mPre.uniforms; p.t.value=this.rt.texture; p.px.value.set(1/this.w,1/this.h); this.pass(this.mPre,D[0]);
    for(let i=1;i<5;i++){const u=this.mDown.uniforms;u.t.value=D[i-1].texture;u.px.value.set(1/D[i-1].width,1/D[i-1].height);this.pass(this.mDown,D[i]);}
    let last=D[4]; for(let i=3;i>=0;i--){const u=this.mUp.uniforms;u.t.value=last.texture;u.b.value=D[i].texture;u.px.value.set(1/last.width*.6,1/last.height*.6);this.pass(this.mUp,this.up[i]);last=this.up[i];}
    const o=this.mOut.uniforms;o.t.value=this.rt.texture;o.tB.value=last.texture;o.tD.value=this.rt.depthTexture;o.px.value.set(this.h/900/this.w,this.h/900/this.h);o.near.value=cam.near;o.far.value=cam.far;o.time.value=time%10;this.pass(this.mOut,null); }
}
