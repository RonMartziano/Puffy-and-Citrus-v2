// Everything you hear is synthesised here: sampled-instrument-style note buffers, a hall reverb,
// and a small score that adds players as the city grows. Citrus brings the counter-melody.
let SR=48000; const mf=m=>440*2**((m-69)/12);
// The song. Chords are [bass, four voices]; melodies are bars of [beat, midi] pairs. Form: A A2 B A C B D.
const c={F:[41,57,60,65,69],CE:[40,55,60,64,67],Dm:[38,57,60,65,69],Bb:[46,58,62,65,69],FA:[45,57,60,65,72],Gm:[43,58,62,65,70],Cs:[36,58,60,65,67],C7:[36,58,60,64,67],Am:[45,55,60,64,69],Db:[37,56,60,65,68],Eb:[39,55,58,63,67]};
const A=[[0,69,.5,72,1,77,2.5,76,3,74],[0,76,1,72,2,67,2.5,72,3,74],[0,77,1,74,1.5,77,2,81,3,79],[0,77,1.5,74,2,70,3,72],[0,72,.5,77,1,81,2.5,79,3,77],[0,79,1,77,1.5,74,2,70,3,74],[0,77,1,79,2,77,3,74],[0,76,1.5,74,2,72]];
export const SONG={
 A:{ch:['F','CE','Dm','Bb','FA','Gm','Cs','C7'],mel:A},
 A2:{ch:['F','CE','Dm','Bb','FA','Gm','C7','F'],mel:[...A.slice(0,6),[0,82,1,81,1.5,79,2,76,3,79],[0,77,1,81,1.5,84,2,89]]},
 B:{ch:['Dm','Am','Bb','F','Gm','Am','Bb','C7'],mel:[[0,81,1.5,79,2,77,3,74],[0,76,1.5,74,2,72,3,69],[0,74,.5,77,1,82,2.5,81,3,79],[0,81,2,77,3,79],[0,79,1,82,2.5,81,3,79],[0,76,1,79,2,84,3,81],[0,82,1,81,2,77,3,74],[0,76,1,79,2,82,3,84]]},
 C:{ch:['Db','Eb','F','F','Db','Eb','Cs','C7'],mel:[[0,80,1,77,2,84,3,80],[0,82,1,79,2,75,3,79],[0,81,1,84,2,81,3,77],[0,72,.5,77,1,81,2,84],[0,84,1,80,1.5,84,2,89,3,84],[0,82,1,79,1.5,82,2,87,3,82],[0,84,1,82,2,79,3,77],[0,76,1,79,2,84]]},
 D:{ch:['Bb','Am','Gm','F','Bb','Am','Gm','C7'],mel:[[0,77],[0,76,2,72],[0,74],[0,72],[0,82],[0,79,2,76],[0,77,2,74],[0,76]]}};
export const FORM=['A','A2','B','A2','C','B','D','A2','C','B']; export const CHORDS=c; const CH=[c.F];
export class Audio{
  constructor(){ this.on=false; this.muted=false; this.st={tier:1,citrus:false,night:0,cine:0}; this.combo=0; this.lastPop=0; this.vary=0; }
  start(ctx){ if(this.on){ this.c.resume(); return; } const c=this.c=ctx||new (window.AudioContext||window.webkitAudioContext)(); SR=c.sampleRate; this.on=true; if(!ctx){ this.session(); c.resume(); }
    const comp=c.createDynamicsCompressor(); comp.threshold.value=-14;comp.ratio.value=3;comp.attack.value=.01;comp.release.value=.25; this.master=c.createGain(); this.master.gain.value=this.muted?0:.85; this.master.connect(comp).connect(c.destination);
    this.mus=c.createGain(); this.mus.gain.value=.55; this.sfx=c.createGain(); this.sfx.gain.value=.8; this.lp=c.createBiquadFilter(); this.lp.type='lowpass'; this.lp.frequency.value=6500; this.mus.connect(this.lp).connect(this.master); this.sfx.connect(this.master);
    const rv=this.rv=c.createConvolver(); rv.buffer=this.ir(3.4); const rg=c.createGain(); rg.gain.value=.55; rv.connect(rg).connect(this.master); this.ms=c.createGain(); this.ms.gain.value=.55; this.lp.connect(this.ms).connect(rv); this.ss=c.createGain(); this.ss.gain.value=.35; this.sfx.connect(this.ss).connect(rv);
    this.buf={}; for(const i of['kal','felt','glass','harp','box','bass','mar']) this.buf[i]=(i==='bass'?[36,43]:[48,60,72,84]).map(m=>[m,this.note(i,m)]); this.ambience(); this.next=c.currentTime+.25; this.beat=0; if(ctx) return; this.timer=setInterval(()=>this.sched(),60); document.addEventListener('visibilitychange',()=>{ if(document.hidden){ c.suspend(); this.hush?.pause(); } else this.wake(); });
    // iOS can pause audio at any time (a call, Siri, another app) and only a touch may bring it back
    for(const e of['pointerup','touchend','click']) addEventListener(e,()=>this.wake(),{capture:true,passive:true}); }
  wake(){ if(document.hidden) return; if(this.c.state!=='running') this.c.resume().catch(()=>{}); if(this.hush&&!this.muted&&this.hush.paused) this.hush.play().catch(()=>{}); }
  // 'playback' is heard even with the iPhone's silent switch on. Muting in the game hands the speaker back to other apps.
  session(){ if(navigator.audioSession){ try{ navigator.audioSession.type=this.muted?'ambient':'playback'; }catch{} return; }
    if(!/iP(hone|ad|od)/.test(navigator.userAgent)&&!(/Mac/.test(navigator.platform)&&navigator.maxTouchPoints>1)) return; // before iOS 16.4: a looping silent clip does the same job
    if(!this.hush){ const n=8000,v=new DataView(new ArrayBuffer(44+n)),w=(o,t)=>[...t].forEach((q,i)=>v.setUint8(o+i,q.charCodeAt(0))); w(0,'RIFF');v.setUint32(4,36+n,true);w(8,'WAVEfmt ');v.setUint32(16,16,true);v.setUint16(20,1,true);v.setUint16(22,1,true);v.setUint32(24,8000,true);v.setUint32(28,8000,true);v.setUint16(32,1,true);v.setUint16(34,8,true);w(36,'data');v.setUint32(40,n,true); for(let i=0;i<n;i++) v.setUint8(44+i,128); const a=this.hush=document.createElement('audio'); a.src=URL.createObjectURL(new Blob([v],{type:'audio/wav'})); a.loop=true; a.setAttribute('playsinline',''); }
    if(this.muted) this.hush.pause(); else this.hush.play().catch(()=>{}); }
  ir(s){ const n=SR*s|0,b=this.c.createBuffer(2,n,SR); for(let ch=0;ch<2;ch++){ const d=b.getChannelData(ch); let l=0; for(let i=0;i<n;i++){ const t=i/n; const k=.55*(1-t)**1.5+.04; l+=((Math.random()*2-1)-l)*k; d[i]=l*Math.exp(-t*5.2)*Math.min(1,i/900)*.9; } } return b; }
  note(ins,m){ const f=mf(m),dur={kal:2.2,felt:3.2,glass:3.5,harp:2.4,box:2.8,bass:1.6,mar:1.1}[ins],n=SR*dur|0,b=this.c.createBuffer(1,n,SR),d=b.getChannelData(0); const P={kal:[[1,1,1.7],[2.0,.10,2.6],[5.42,.20,9],[8.9,.06,16]],felt:[[1,1,1.5],[2.001,.42,2.2],[3.004,.20,3.2],[4.01,.10,4.5],[5.02,.05,6],[6.03,.03,8]],glass:[[1,1,1.1],[2.76,.20,2.6],[5.40,.07,5],[1.003,.5,1.2]],harp:[[1,1,2.0],[2,.5,2.8],[3,.28,3.8],[4,.16,5],[5,.09,6.5],[6,.05,8]],bass:[[1,1,5],[2,.55,7],[3,.22,10],[4,.08,14]],mar:[[1,1,4.5],[3.93,.28,11],[9.2,.07,22]],box:[[1,.8,1.6],[3.0,.30,3.0],[6.27,.16,6],[1.004,.4,1.8]]}[ins]; const atk={kal:.002,felt:.009,glass:.02,harp:.003,box:.0015,bass:.006,mar:.002}[ins];
    for(const [r,a,dk] of P){ const w=2*Math.PI*f*r/SR; if(f*r>16000) continue; const ph=Math.random()*.4; for(let i=0;i<n;i++) d[i]+=a*Math.sin(w*i+ph)*Math.exp(-dk*i/SR*(m/66)); } let pk=0; for(let i=0;i<n;i++){ const t=i/SR; if(ins==='felt'||ins==='kal') d[i]+=(Math.random()*2-1)*.05*Math.exp(-t*160); d[i]*=Math.min(1,t/atk)*Math.min(1,(n-i)/2000); pk=Math.max(pk,Math.abs(d[i])); } for(let i=0;i<n;i++) d[i]/=pk; return b; }
  play(ins,m,t,v=.3,pan=0,out=this.mus){ const [bm,b]=this.buf[ins].reduce((a,x)=>Math.abs(x[0]-m)<Math.abs(a[0]-m)?x:a); const c=this.c,s=c.createBufferSource(),g=c.createGain(),p=c.createStereoPanner(); s.buffer=b; s.playbackRate.value=2**((m-bm)/12); g.gain.value=v; p.pan.value=pan; s.connect(g).connect(p).connect(out); s.start(Math.max(t,c.currentTime)); }
  pad(ms,t,len,v){ const c=this.c; for(const m of ms) for(const dt of[-5,5]){ const o=c.createOscillator(),g=c.createGain(),f=c.createBiquadFilter(); o.type='triangle'; o.frequency.value=mf(m); o.detune.value=dt; f.type='lowpass'; f.frequency.setValueAtTime(380,t); f.frequency.linearRampToValueAtTime(1050,t+len*.5); f.frequency.linearRampToValueAtTime(420,t+len+1.2); g.gain.setValueAtTime(0,t); g.gain.linearRampToValueAtTime(v,t+len*.35); g.gain.linearRampToValueAtTime(0,t+len+1.4); o.connect(f).connect(g).connect(this.mus); o.start(t); o.stop(t+len+1.5); } }
  // soft ocarina lead for the B and C sections
  lead(m,t,len,v){ const c=this.c,g=c.createGain(),o=c.createOscillator(),o2=c.createOscillator(),h=c.createGain(),vb=c.createOscillator(),vg=c.createGain(); o.frequency.setValueAtTime(mf(m)*.985,t); o.frequency.linearRampToValueAtTime(mf(m),t+.05); o2.type='triangle'; o2.frequency.value=mf(m)*2; h.gain.value=.10; vb.frequency.value=5.2; vg.gain.setValueAtTime(0,t); vg.gain.linearRampToValueAtTime(mf(m)*.006,t+Math.min(len,.35)); vb.connect(vg).connect(o.frequency); g.gain.setValueAtTime(0,t); g.gain.linearRampToValueAtTime(v,t+.04); g.gain.setValueAtTime(v*.85,t+Math.max(.05,len*.8)); g.gain.linearRampToValueAtTime(0,t+len+.09); o.connect(g); o2.connect(h).connect(g); g.connect(this.mus); for(const x of[o,o2,vb]){x.start(t);x.stop(t+len+.12);} }
  kick(t,v){ const c=this.c,o=c.createOscillator(),g=c.createGain(); o.frequency.setValueAtTime(120,t); o.frequency.exponentialRampToValueAtTime(46,t+.11); g.gain.setValueAtTime(v,t); g.gain.exponentialRampToValueAtTime(.0006,t+.22); o.connect(g).connect(this.mus); o.start(t); o.stop(t+.25); }
  drip(t,f,v){ const c=this.c,o=c.createOscillator(),g=c.createGain(); o.frequency.setValueAtTime(f,t); o.frequency.exponentialRampToValueAtTime(f*1.9,t+.045); g.gain.setValueAtTime(v,t); g.gain.exponentialRampToValueAtTime(.0005,t+.07); o.connect(g).connect(this.mus); o.start(t); o.stop(t+.09); }
  sched(){ if(this.c.state==='running') this.compose(this.c.currentTime); }
  compose(now){ const S=this.st; if(this.next<now-.5) this.next=now+.1; while(this.next<now+.25){ this.step(this.beat,this.next,S); const n=S.night>.5,B=60/(n?70:98),sw=n?.5:.56; this.next+=B*(this.beat%1===0?sw:1-sw); this.beat+=.5; } }
  step(b,t,S){ const bar=Math.floor(b/4),q=b%4,sec=Math.floor(bar/8),name=FORM[sec%FORM.length],P=SONG[name],k=bar%8,ch=c[P.ch[k]],lap=Math.floor(sec/FORM.length),night=S.night>.5,B=60/(night?70:98),T=S.tier,D=name==='D',H=()=>(Math.random()-.5)*.012,V=1+.10*Math.sin(k*.8); this.chord=ch; this.sec=name;
    if(q===0) this.pad(ch.slice(1,4),t,4*B,(D||night?.028:.017)+.003*Math.min(3,T));
    // bass: bouncy by day, long notes at night
    if(night||D){ if(q===0) this.play('bass',ch[0],t,.34); } else { if(q===0) this.play('bass',ch[0],t,.42); if(q===1.5) this.play('bass',ch[0]+12,t,.18); if(q===2) this.play('bass',ch[0]+7,t,.32); if(q===3.5&&k%2) this.play('bass',ch[0]+12,t,.20); }
    // marimba offbeats and harp runs
    if(!night&&!D&&(q%1===.5)) for(const i of (q===1.5||q===3.5?[2,4]:[3])) this.play('mar',ch[i]+12*(name==='C'),t+H(),.10*V,.28);
    if((T>=3||D||night)&&(night?b%1===0:true)){ const i=(b*2)%8,sq=(k%2?[4,3,2,1,2,3,4,3]:[1,2,3,4,3,4,2,3]); this.play('harp',ch[sq[i]]+12,t+H(),(D?.10:.06)*V,-.4+i*.1); }
    // percussion made of bubbles, a soft kick and a shaker
    if(!night&&!D&&(sec%FORM.length>0||lap>0)){ this.tick(t,q%1===.5?.030:.016,6800); if(q===1||q===3) this.drip(t,560+90*(k%3),.085); if(q===2.5&&k%2) this.drip(t,880,.05); if(T>=2||name!=='A'){ if(q===0||q===2) this.kick(t,.34); if(q===3.5&&k%4===3) this.kick(t,.22); } if(k===7&&q>=2) this.drip(t,420+q*170,.09); }
    // tune
    const M=P.mel[k]; for(let i=0;i<M.length;i+=2) if(M[i]===q){ const m=M[i+1],nx=i+2<M.length?M[i+2]:4,len=(nx-q)*B*.92; if(night){ this.play('glass',m,t+H(),.17,-.1); }
      else if(name==='B'||name==='C'){ this.lead(m,t,len,.105); if(T>=4||name==='C') this.play('box',m+12,t+H(),.06,.3); } else { this.play(lap%2?'felt':'kal',m,t+H(),.36*V,-.1); this.play('felt',m,t+H(),.12,.05); if(T>=5) this.play('glass',m+12,t,.05,.3); }
      if(S.show&&!night) this.play('box',m+12,t+H(),.15,.25);
      if(S.citrus&&!D&&q%1===0){ const lo=[...ch.slice(1),...ch.slice(1).map(x=>x+12)].filter(x=>x<=m-3).sort((a,b)=>b-a)[0]; if(lo) this.play('box',lo,t+H(),.13,.36); } } }
  tick(t,v,f=5200){ const c=this.c,s=c.createBufferSource(),g=c.createGain(),q=c.createBiquadFilter(); s.buffer=this.nz; q.type='bandpass'; q.frequency.value=f; q.Q.value=1.4; g.gain.setValueAtTime(v,t); g.gain.exponentialRampToValueAtTime(.0004,t+.07); s.connect(q).connect(g).connect(this.mus); s.start(t,Math.random()); s.stop(t+.1); }
  ambience(){ const c=this.c,n=SR*6,b=c.createBuffer(2,n,SR); for(let ch=0;ch<2;ch++){ const d=b.getChannelData(ch); let l=0; for(let i=0;i<n;i++){ l=(l+.02*(Math.random()*2-1))/1.02; d[i]=l*3.2; } for(let i=0;i<8000;i++){ const k=i/8000; d[i]=d[i]*k+d[n-8000+i]*(1-k); } } const s=c.createBufferSource(); s.buffer=b; s.loop=true; s.loopEnd=(n-8000)/SR; const f=c.createBiquadFilter(); f.type='lowpass'; f.frequency.value=420; const g=c.createGain(); g.gain.value=.16; const lf=c.createOscillator(),lg=c.createGain(); lf.frequency.value=.09; lg.gain.value=140; lf.connect(lg).connect(f.frequency); lf.start(); s.connect(f).connect(g).connect(this.master); s.start(); this.nz=c.createBuffer(1,SR*1.5|0,SR); const z=this.nz.getChannelData(0); for(let i=0;i<z.length;i++) z[i]=Math.random()*2-1; const bl=()=>{ if(c.state==='running') this.blip(rnd2(320,900),.022,rnd2(.05,.12)); setTimeout(bl,rnd2(500,3200)); }; bl(); }
  blip(f,v=.2,len=.09,up=1.9,t=0){ const c=this.c,T=(t||c.currentTime),o=c.createOscillator(),g=c.createGain(); o.frequency.setValueAtTime(f,T); o.frequency.exponentialRampToValueAtTime(f*up,T+len); g.gain.setValueAtTime(0,T); g.gain.linearRampToValueAtTime(v,T+.006); g.gain.exponentialRampToValueAtTime(.0005,T+len*1.5); o.connect(g).connect(this.sfx); o.start(T); o.stop(T+len*1.7); }
  noise(v,len,f0,f1,q=1,t=0,type='bandpass'){ const c=this.c,T=t||c.currentTime,s=c.createBufferSource(),g=c.createGain(),f=c.createBiquadFilter(); s.buffer=this.nz; s.loop=true; f.type=type; f.Q.value=q; f.frequency.setValueAtTime(f0,T); f.frequency.exponentialRampToValueAtTime(f1,T+len); g.gain.setValueAtTime(0,T); g.gain.linearRampToValueAtTime(v,T+len*.25); g.gain.linearRampToValueAtTime(0,T+len); s.connect(f).connect(g).connect(this.sfx); s.start(T,Math.random()); s.stop(T+len+.05); }
  fx(k,x){ if(!this.on||this.c.state!=='running') return; const t=this.c.currentTime,S=this.sfx,ch=this.chord||CH[0]; switch(k){
    case 'tap': this.blip(620,.10,.05,1.35); break;
    case 'pop':{ const sc=[12,24,36].flatMap(o=>ch.slice(1).map(m=>m+o)).filter(m=>m>=70&&m<=98).sort((a,b)=>a-b); this.combo=t-this.lastPop<1.6?(this.combo+1)%sc.length:0; this.lastPop=t; this.blip(420+this.combo*30,.22,.055,2.4); this.play('kal',sc[this.combo],t+.02,.34,.1,S); this.play('glass',sc[this.combo]+12,t+.05,.06,-.2,S); break; }
    case 'drop': for(let i=0;i<4;i++) this.blip(rnd2(700,1100),.06,.05,.6,t+i*.06+.01); break;
    case 'eat': this.blip(300,.2,.06,.55); this.blip(230,.16,.06,.6,t+.09); this.play('kal',ch[1+(Math.random()*3|0)]+12,t+.05,.16,0,S); break;
    case 'pet': this.blip(rnd2(520,640),.11,.13,1.5); if(Math.random()<.5) this.play('kal',ch[1+(Math.random()*4|0)]+12,t,.14,0,S); break;
    case 'scrub': this.noise(.10,.13,1500,3200,3); if(Math.random()<.25) this.blip(rnd2(1300,1900),.05,.09,1.25); break;
    case 'shine': [84,88,91,96].forEach((m,i)=>this.play('glass',m,t+i*.07,.16,i*.15-.2,S)); break;
    case 'place': this.noise(.30,.22,420,90,.8,0,'lowpass'); this.blip(150,.32,.12,.5); break;
    case 'built': [0,4,7,12].forEach((m,i)=>this.play('kal',72+m,t+i*.075,.30,i*.12-.2,S)); this.noise(.06,.8,2500,7000,.7); break;
    case 'no': this.blip(240,.14,.10,.75); this.blip(200,.14,.12,.75,t+.11); break;
    case 'shutter': this.noise(.35,.05,3200,1400,1.2); this.noise(.28,.06,2200,900,1.2,t+.09); this.play('glass',91,t+.16,.12,0,S); break;
    case 'coin': [79,84].forEach((m,i)=>this.play('box',m,t+i*.06,.20,.1,S)); break;
    case 'goal': [72,76,79,84,88].forEach((m,i)=>this.play('box',m,t+i*.085,.22,i*.1-.2,S)); break;
    case 'level': [65,69,72,77,81,84].forEach((m,i)=>this.play('harp',m,t+i*.06,.26,i*.1-.25,S)); this.play('glass',89,t+.4,.14,0,S); break;
    case 'chirp': this.blip(700+(x||0)*120,.13,.09,1.6); this.blip(950+(x||0)*120,.12,.10,1.35,t+.11); break;
    case 'giggle': for(let i=0;i<5;i++) this.blip(880-i*50+(i%2)*170,.10,.06,1.3,t+i*.085); break;
    case 'whoosh': this.noise(.34,1.7,180,1700,.6); this.noise(.20,2.4,90,260,.5,0,'lowpass'); break;
    case 'grow': for(let i=0;i<14;i++) this.play('harp',[53,57,60,64,65,69,72,76,77,81,84,88,89,93][i],t+i*.10,.20,i/14-.5,S); this.noise(.25,3.2,120,900,.5); [41,53,60,69].forEach(m=>this.play('felt',m,t+1.55,.4,0,S)); break;
    case 'light': this.noise(.07,2,1800,6500,.8); [81,84,88].forEach((m,i)=>this.play('glass',m,t+i*.18,.18,0,S)); break;
    case 'bubbles': for(let i=0;i<16;i++) this.blip(rnd2(260,900),.09,.08,1.9,t+.01+i*.07); break;
    case 'song': [72,76,79,77,76,72,74].forEach((m,i)=>this.play('box',m,t+i*.20,.26,Math.sin(i)*.3,S)); break;
    case 'plop': this.blip(180,.4,.16,2.6); this.noise(.2,.5,900,200,.7); break; } }
  mute(m){ this.muted=m; if(this.on) this.session(); if(this.on) this.master.gain.linearRampToValueAtTime(m?0:.85,this.c.currentTime+.2); }
}
const rnd2=(a,b)=>a+Math.random()*(b-a);
