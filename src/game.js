// Pure simulation: no DOM, no three.js. Views listen through on().
import {PLACES,STORIES,GUESTS,BOATS,STALL_SKINS,STALL_HATS,CURIOS,BOOSTS,TIERS,BUILD,FISH,WORKERS,SKINS,GOALS,goalId,PAINT,PAINTABLE,LOOKS,TREASURES,MOMENTS,LETTERS,HATS,WISHES,TRICKS} from './data.js';
// Goal order before the journal update. Older saves stored a position in this list.
const OLD=['eat3','pet1','pop3','build:shell_cottage1','fish1','build:kelp_bed1','scrub1','build:oyster1','tier2','build:teacup_cafe1','worker1','tier3','tend3','build:teapot_house1','citrus1','tier4','build:music_box1','build:clock_tower1','tier5','build:castle1'];
const RENAMED={tend3:'tend2'};
const nextGoal=done=>{ const i=GOALS.findIndex(g=>!done.includes(goalId(g))); return i<0?GOALS.length:i; };
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
export const fresh=()=>({v:1,pearls:40,gift:false,tt:14,tier:1,hunger:.42,joy:.55,clean:.86,bond:0,flakes:6,ft:0,pt:5,b:[],nid:1,fish:{},workers:[],tree:null,citrus:false,skins:['gold','classic'],skin:'gold',done:[],moments:[],found:{},read:[],mail:0,fresh:0,photos:0,tricks:0,hats:[],hat:'',replies:{},wish:null,wishT:20,wished:[],wishes:0,pot:0,potT:4,seen:[],sand:'shore',water:'lagoon',looks:['shore','lagoon'],goal:0,gp:0,top:1,place:'table',rooms:{},story:{},guests:{},guest:null,guestT:60,boat:null,posts:[],trips:0,bought:0,stalled:0,ups:0,apot:0,windT:0,day:'',ads:{day:'',n:0,last:0},clock:.18,last:Date.now(),intro:false,puffyBubble:0,mute:false});
export class Game{
  constructor(s){ this.s=s||fresh(); this.h={}; }
  on(k,f){ (this.h[k]??=[]).push(f); return this; } emit(k,d){ (this.h[k]||[]).forEach(f=>f(d)); }
  // Takes a saved state (from any earlier version) and returns a running game.
  static from(s){ if(s?.v!==1) return new Game(); s=JSON.parse(JSON.stringify(s)); if('rush' in s){ if(s.goal>3) s.goal--; else if(s.goal===3) s.gp=0; delete s.rush; } if(!s.done){ s.done=OLD.slice(0,s.goal||0); const g=nextGoal(s.done); if(g!==s.goal) s.gp=0; s.goal=g; } const n=new Game({...fresh(),...s}); if(!PLACES[n.s.place]) n.s.place='table'; n.catchUp(s); return n; }
  now(){ return Date.now()+(this.skew||0); }
  // Brings a save from an earlier version up to date without taking anything away.
  catchUp(old){ const s=this.s; if(!old.top){ s.top=s.tier; s.ups=s.b.reduce((a,b)=>a+b.lvl-1,0); if(s.ended&&!s.read.includes('castle')) s.read.push('castle'); } s.done=s.done.map(k=>RENAMED[k]||k); if(!s.skins.includes('classic')) s.skins.push('classic'); const has=k=>this.s.b.some(b=>b.type===k&&b.build<=0);
    if(!old.wished){ if(s.tier>=3||s.done.includes('worker1')){ for(const k of['visit1','trick1','wish1']) if(s.done.includes('tier3')&&!s.done.includes(k)) s.done.push(k); } for(const b of s.b){ if(b.ready) b.ready=this.value(b); } s.seen=[...new Set(s.b.map(b=>b.type))]; }
    for(const [k,h] of Object.entries(HATS)) if(h.tier&&s.top>=h.tier&&!s.hats.includes(k)){ s.hats.push(k); if(!s.skins.includes(h.skin)) s.skins.push(h.skin); }
    if(s.tree){ s.tree.x??=4; s.tree.z??=-4; } if(s.wish&&!WISHES.some(w=>w.k===s.wish.k)) s.wish=null; for(const g of GOALS) if(g.k.startsWith('build:')&&has(g.k.slice(6))&&!s.done.includes(goalId(g))&&s.tier>BUILD[g.k.slice(6)].tier) s.done.push(goalId(g)); const g=nextGoal(s.done); if(g!==s.goal){ s.goal=g; s.gp=0; } this.goal(null); }
  snapshot(){ this.s.last=this.now(); return this.s; }
  get T(){ return TIERS[this.s.tier]; } get fishCount(){ return Object.values(this.s.fish).reduce((a,b)=>a+b,0); }
  // `s.b` is the place you are looking at. The others wait in s.rooms, and keep earning.
  live(){ return this.s.b.filter(b=>b.build<=0); } away(){ return Object.values(this.s.rooms).flatMap(r=>r.b); } all(){ return [...this.live(),...this.away().filter(b=>b.build<=0)]; }
  get top(){ return TIERS[this.s.top]; } get club(){ return (this.clubUntil||0)>this.now(); }
  sum(k){ return (['home','boost','food','grow'].includes(k)?this.all():this.live()).reduce((a,b)=>a+(BUILD[b.type][k]||0)*(k==='home'||k==='boost'?1:1+.5*(b.lvl-1)),0); }
  get homes(){ return this.sum('home'); } get beauty(){ return this.sum('beauty'); } get mood(){ const s=this.s; return s.hunger*.35+s.joy*.35+s.clean*.30; }
  get level(){ return Math.floor(Math.sqrt(this.s.bond/6))+1; } get levelP(){ const l=this.level,a=(l-1)**2*6,b=l*l*6; return (this.s.bond-a)/(b-a); }
  get mult(){ return (.5+this.mood*.8)*(1+this.fishCount*.025)*(1+this.sum('boost'))*(this.s.citrus?1.15:1)*(this.s.windT>0?2:1); }
  get foodCap(){ return Math.min(30,6+Math.round(this.sum('food')*4)); }
  value(b){ return Math.max(1,Math.round(BUILD[b.type].income*1.7**(b.lvl-1)*this.mult)); }
  has(w){ return this.s.workers.includes(w); }
  tick(dt,off=false){ const s=this.s; s.clock=(s.clock+dt/420)%1; const n=this.fishCount;
    s.hunger=cl(s.hunger-dt/780,off?.2:0); s.joy=cl(s.joy-dt/900/(1+this.beauty/30),off?.2:0); s.clean=cl(s.clean+dt*((this.has('worker_shrimp')?1/360:0)-(1+n*.02)/900/(1+this.sum('clean')*.6)),off?.2:0);
    if(!off&&s.intro){ const m=this.mail; if(m.length>s.mail){ s.mail=m.length; this.emit('mail',m.at(-1)); } }
    s.windT=Math.max(0,s.windT-dt); s.ft+=dt*(1/16+Math.min(6,this.sum('food'))/22); while(s.ft>1){ s.ft--; if(s.flakes<this.foodCap) s.flakes++; }
    if(!off&&s.intro){ this.wishTick(dt); this.guestTick(dt); if(s.boat&&s.boat.until<=this.now()) this.boatBack(); s.tt-=dt*(s.pearls<20?2:1); if(s.tt<0){ s.tt=48+Math.random()*20; this.emit('treasure',this.treasure()); } }
    // Puffy blows a few quick ones while the player is learning, then fewer and richer.
    const slow=s.done.includes('pop3'),mx=slow?2:3; if(!off&&s.puffyBubble<mx&&s.intro){ s.pt-=dt; if(s.pt<0){ s.pt=slow?18:4.5; s.puffyBubble++; this.emit('puffybubble',Math.round((slow?3.3:1)*(3+this.level*.8)*(.7+this.mood*.8)*(1+(s.top-1)*.7)*(s.windT>0?2:1)+s.apot)); s.apot=0; } }
    for(const b of s.b){ if(b.build>0){ b.build-=dt*(this.has('worker_crab')?3:1); if(b.build<=0){ b.build=0; this.emit('built',b); this.goal('build:'+b.type); } continue; }
      const d=BUILD[b.type]; if(d.income){ b.t+=dt; if(b.t>=d.every){ b.t=0; s.pot+=this.value(b); s.potT-=1; if(!off) this.release(b,dt); } } }
    for(const b of this.away()){ if(b.build>0){ b.build-=dt*(this.has('worker_crab')?3:1); if(b.build<=0){ b.build=0; if(!off) this.goal('build:'+b.type); } } } s.apot=Math.min(s.apot+this.awayRate*dt,this.awayRate*300);
    s.potT-=dt; s.pot=Math.min(s.pot,this.rate*150);
    const t=s.tree; if(t&&!t.fruit&&!t.want){ t.cd-=dt*(1+this.sum('grow')*.4); if(t.cd<=0){ t.want=['light','bubbles','song'].filter(x=>x!==t.prev)[Math.random()*2|0]; t.auto=14; this.emit('want',t.want); } }
    else if(t?.want&&this.has('worker_snail')){ t.auto-=dt; if(t.auto<0) this.tend(true); } }
  // Earnings pool together and rise as a few big bubbles instead of one per building.
  earns(L){ let r=0; for(const b of L){ const d=BUILD[b.type]; if(d.income) r+=this.value(b)/d.every; } return r; } get rate(){ return this.earns(this.live()); } get awayRate(){ return .5*this.earns(this.away().filter(b=>b.build<=0)); }
  release(b){ const s=this.s,out=s.b.filter(q=>q.ready),held=out.reduce((a,q)=>a+q.ready,0),room=this.rate*150-held; if(room<=0){ s.pot=0; return; } if(b.ready){ b.ready=Math.round(b.ready+Math.min(room,s.pot)); s.pot=0; this.emit('fuller',b); return; } if(s.potT>0||out.length>=(s.tier<3?2:3)) return; b.ready=Math.max(1,Math.round(Math.min(room,s.pot))); s.pot=0; s.potT=16; this.emit('ready',b); }
  offline(){ const s=this.s, sec=Math.min(8*3600,(this.now()-s.last)/1000); if(!(sec>=90)) return 0; const per=this.rate+this.awayRate;
    const g=Math.round(per*Math.min(sec,this.has('worker_seahorse')?8*3600:2*3600)*.22); const t=Math.min(sec,3600); for(let i=0;i<t;i+=20) this.tick(20,true); s.pearls+=g; return g; }
  treasure(){ return Math.round(this.top.treasure*(.8+Math.random()*.6)); }
  // ---- what the shop shows: everything unlocked, then a single hint of what comes next
  // Landmarks belong to the place they came from. Small things without earnings can go anywhere.
  here(k){ const d=BUILD[k]; return (d.place||'table')===this.s.place||(d.size===1&&!d.income&&!d.home); }
  open(k){ const d=BUILD[k]; if(d.stall) return false; return this.s.b.some(b=>b.type===k)||(this.here(k)&&d.tier<=this.s.top&&(!d.after||this.s.done.includes(d.after))); }
  get shop(){ const all=Object.keys(BUILD).filter(k=>!BUILD[k].stall),at=k=>GOALS.findIndex(g=>goalId(g)===BUILD[k].after); const on=all.filter(k=>this.open(k)),next=all.filter(k=>!this.open(k)&&(BUILD[k].place||'table')===this.s.place).sort((a,b)=>at(a)-at(b))[0]; return {on,next,hint:next?GOALS[at(next)]?.t:''}; }
  // ---- favours
  asker(w){ return w.by.find(f=>f==='puffy'||this.s.fish[f])||null; }
  can(w){ const s=this.s,b=w.do.startsWith('build:')&&w.do.slice(6); return (!w.seed||(s.place==='table'&&s.tree&&!s.tree.fruit))&&(w.do!=='paint'||this.live().some(b=>PAINTABLE[b.type]))&&(!w.citrus||s.citrus)&&(!w.lvl||this.level>=w.lvl)&&(!b||(this.open(b)&&s.b.filter(q=>q.type===b).length<9&&this.spot(BUILD[b].size)))&&(w.do!=='fish'||this.fishCount<this.homes+2)&&(w.do!=='up'||this.live().some(b=>this.canUp(b)))&&(w.do!=='travel'||Object.keys(s.rooms).length>0); }
  // What to do right now for the quest: some steps need a neighbour to move in first.
  get quest(){ const g=GOALS[this.s.goal]; if(!g) return null; const f=g.k.startsWith('story:')&&g.k.slice(6); return f&&!this.s.fish[f]?{...g,invite:f,t:`Invite ${STORIES[f].who} to move in`}:g; }
  // The next favour in a neighbour's story, if they live here and have one.
  step(f){ const q=STORIES[f],i=this.s.story[f]||0; return q&&this.s.fish[f]&&q.steps[i]&&(q.steps[i].tier||0)<=this.s.top?{...q.steps[i],k:`story:${f}:${i}`,by:[f],story:f}:null; }
  wishTick(dt){ const s=this.s; if(s.top<2||!s.done.includes('visit1')) return; const G=GOALS[s.goal]?.k,f=G?.startsWith('story:')&&this.step(G.slice(6)); if(s.wish){ const w=this.wishDef; if(!w||!s.wish.p&&((f&&w.story!==f.story)||!this.can(w))){ s.wish=null; s.wishT=4; this.emit('wishgone'); } return; } if(f) s.wishT=Math.min(s.wishT,9); if((s.wishT-=dt)>0) return; const take=(w,by)=>{ s.wish={k:w.k,by,p:0}; if(w.do==='boat'&&s.boat) s.boat.until=Math.min(s.boat.until,this.now()+25e3); this.emit('wish',w); };
    if(f&&this.can(f)) return take(f,f.story); if(Math.random()<.4&&s.done.includes('wish1')){ const w=Object.keys(STORIES).map(k=>this.step(k)).find(w=>w&&this.can(w)); if(w) return take(w,w.story); }
    const ok=w=>w.tier<=s.top&&this.asker(w)&&this.can(w); let L=WISHES.filter(w=>ok(w)&&!s.wished.includes(w.k)); if(!L.length){ s.wished=s.wished.slice(-3); L=WISHES.filter(w=>ok(w)&&!s.wished.includes(w.k)); } if(!L.length){ s.wishT=20; return; }
    const w=L[Math.random()*Math.min(3,L.length)|0]; take(w,this.asker(w)); }
  get wishDef(){ const w=this.s.wish; if(!w) return null; if(w.k.startsWith('story:')){ const [,f,i]=w.k.split(':'); return {...STORIES[f].steps[i],k:w.k,story:f}; } return WISHES.find(q=>q.k===w.k); }
  get wishPay(){ return Math.round(this.top.wish*(this.wishDef?.story?1.5:1)); }
  wishHit(k,n){ const s=this.s,w=this.wishDef; if(!w||w.do!==k) return; s.wish.p+=n; if(s.wish.p<(w.n||1)){ this.emit('wishstep'); return; } const by=s.wish.by,r=this.wishPay; s.wish=null; s.wishes++; s.wishT=26+Math.random()*16; if(w.story) s.story[w.story]=(s.story[w.story]||0)+1; else s.wished.push(w.k); this.earn(r); this.love(4); this.emit('granted',{w,by,r}); if(w.story&&s.story[w.story]===4){ const q=STORIES[w.story]; if(!s.skins.includes(q.skin)) s.skins.push(q.skin); this.emit('friend',w.story); } this.goal('wish'); }
  // ---- guests: somebody drops in now and then, if there is something here they like
  guestTick(dt){ const s=this.s; if(s.guest){ if((s.guest.t-=dt)<0){ s.guest=null; this.emit('guestgone'); } return; } if(s.top<4) return; if(GOALS[s.goal]?.k==='guest') s.guestT=Math.min(s.guestT,14); if((s.guestT-=dt)>0) return; s.guestT=25; const L=Object.keys(GUESTS).filter(k=>GUESTS[k].place===s.place&&GUESTS[k].tier<=s.top&&this.live().some(b=>b.type===GUESTS[k].likes)).sort((a,b)=>(s.guests[a]||0)-(s.guests[b]||0)); if(!L.length) return; const k=Math.random()<.7?L[0]:L[Math.random()*L.length|0]; s.guestT=240+Math.random()*200; s.guest={k,t:110}; this.emit('guest',k); }
  greet(){ const s=this.s; if(!s.guest) return null; const k=s.guest.k,n=s.guests[k]=(s.guests[k]||0)+1,r=this.top.moment*(n===1?3:1); s.guest=null; s.fresh++; this.earn(r); this.goal('guest'); return {k,n,r,say:GUESTS[k].say[Math.min(n,GUESTS[k].say.length)-1]}; }
  // ---- Barnaby's boat: real minutes, always comes home, always brings something
  sendBoat(k){ const s=this.s; if(s.boat||!BOATS[k]||BOATS[k].tier>s.top) return false; const F=Object.keys(s.fish); s.boat={k,by:F[Math.random()*F.length|0]||'puffy',until:this.now()+BOATS[k].mins*6e4}; s.trips++; this.emit('boat',k); this.goal('boat'); return true; }
  boatBack(){ const s=this.s,b=s.boat,B=BOATS[b.k]; s.boat=null; this.goal('boat'); const un=B.cards.map((_,i)=>i).filter(i=>!s.posts.includes(b.k+i)),i=un.length?un[0]:Math.random()*B.cards.length|0; if(un.length) s.posts.push(b.k+i); s.fresh++; const r=Math.round(this.top.wish*{10:1.5,60:4,180:8,480:16}[B.mins]); this.earn(r); this.emit('boatback',{k:b.k,i,by:b.by,r,isNew:!!un.length}); }
  // ---- Barnaby's stall: three curios and one thing to wear, new every day, the same for everyone
  get stock(){ const d=Math.floor((this.now()-new Date().getTimezoneOffset()*6e4)/864e5),C=Object.keys(CURIOS),w=this.top.wish,cu=[0,1,2].map(i=>C[(d*3+i)%C.length]); const W=[...Object.keys(STALL_SKINS).map(k=>['skin',k]),...Object.keys(STALL_HATS).map(k=>['hat',k])],[t,k]=W[(d*3)%W.length]; return [...cu.map(k=>({t:'cur',k,cost:this.cost(k)})),{t,k,cost:Math.round(w*(t==='hat'?7:6)),own:(t==='hat'?this.s.hats:this.s.skins).includes(k)}]; }
  buy(q){ const s=this.s; if(q.own||q.t==='cur'||!this.pay(q.cost)) return false; if(q.t==='hat'){ s.hats.push(q.k); this.wearHat(q.k); } else { s.skins.push(q.k); this.wear(q.k); } s.bought++; return true; }
  visitStall(){ this.s.stalled++; this.goal('stall'); }
  // ---- optional help. An advert or the club gives exactly the same thing, a few times a day
  get boostsLeft(){ const a=this.s.ads,d=new Date(this.now()).toDateString(); if(a.day!==d){ a.day=d; a.n=0; } return Math.max(0,(this.club?BOOSTS.clubPerDay:BOOSTS.perDay)-a.n); }
  canBoost(kind,b){ const s=this.s; if(s.top<BOOSTS.minTier||!s.done.includes('stall1')||!this.boostsLeft||(!this.club&&kind!=='away'&&this.now()-s.ads.last<BOOSTS.gap*1e3)) return false; return kind==='wind'?s.windT<=0:kind==='finish'?b?.build>40:kind==='boat'?!!s.boat&&s.boat.until-this.now()>12e4:true; }
  boost(kind,x){ const s=this.s; if(!this.canBoost(kind,x)) return false; s.ads.n++; s.ads.last=this.now(); if(kind==='wind') s.windT=BOOSTS.wind; if(kind==='finish') x.build=.01; if(kind==='boat') s.boat.until=this.now(); if(kind==='away') this.earn(x); return true; }
  // A small parcel on the first visit of the day. No streaks: missing a day costs nothing.
  morning(){ const s=this.s,d=new Date(this.now()).toDateString(); if(!s.done.includes('tier2')||s.day===d) return 0; const first=!s.day; s.day=d; if(first) return 0; const r=Math.round(this.top.wish*1.2*(this.club?2:1)); this.earn(r); return r; }
  // ---- moving between places
  travel(k){ const s=this.s,P=PLACES[k]; if(!P||k===s.place||s.top<P.first) return false; for(const b of s.b) if(b.ready){ this.earn(b.ready); b.ready=0; } s.guest=null; s.rooms[s.place]={tier:s.tier,b:s.b,sand:s.sand,water:s.water}; const r=s.rooms[k]||{tier:P.first,b:[],...P.look}; delete s.rooms[k]; Object.assign(s,{place:k,tier:r.tier,b:r.b,sand:r.sand,water:r.water}); for(const q of Object.values(P.look)) if(!s.looks.includes(q)) s.looks.push(q); this.emit('travel',k); this.goal('travel'); return true; }
  trick(k){ if(this.level<TRICKS[k].lvl) return false; this.s.tricks++; this.love(1); this.s.joy=cl(this.s.joy+.06); this.goal(k==='ball'?'ball':'trick'); if(k==='dance') this.goal('dance'); if(k==='ball') this.moment('ball'); return true; }
  giggle(){ this.pet(.01); this.goal('giggle'); }
  gift(){ const e=Object.entries(HATS).find(([,h])=>h.tier===this.s.top); if(!e||this.s.hats.includes(e[0])) return null; this.s.hats.push(e[0]); if(!this.s.skins.includes(e[1].skin)) this.s.skins.push(e[1].skin); this.s.hat=e[0]; this.s.skin=e[1].skin; return {k:e[0],...e[1]}; }
  wearHat(k){ if(k&&!this.s.hats.includes(k)) return false; this.s.hat=k; this.emit('hat',k); return true; }
  reply(k,i){ if(this.s.replies[k]===undefined) this.s.replies[k]=i; }
  letterText(l){ const i=LETTERS.indexOf(l),p=LETTERS[i-1],q=p&&p.re[this.s.replies[p.k]??-1]; return (q?q.back+'\n\n':'')+l.text; }
  // ---- journal: letters, moments, treasures
  get mail(){ const s=this.s; return LETTERS.filter(l=>l.k==='start'?s.done.includes('pop3')||s.top>1:(l.k==='citrus'?s.citrus:l.k.startsWith('tier')?s.top>=+l.k.slice(4):this.all().some(b=>b.type===l.k))); }
  get news(){ return this.s.fresh>0||this.mail.some(l=>!this.s.read.includes(l.k)); }
  readLetter(k){ if(!this.s.read.includes(k)) this.s.read.push(k); this.goal('letter'); }
  moment(k){ const s=this.s; if(s.moments.includes(k)||!MOMENTS[k]) return false; s.moments.push(k); s.fresh++; const r=this.top.moment; this.earn(r); this.emit('moment',{k,r}); return true; }
  pickTreasure(){ const all=Object.keys(TREASURES).filter(k=>TREASURES[k].tier<=this.s.top),left=all.filter(k=>!this.s.found[k]),l=left.length&&Math.random()<.65?left:all; return l[Math.random()*l.length|0]; }
  find(k){ const s=this.s,first=!s.found[k]; s.found[k]=(s.found[k]||0)+1; if(!first) return false; s.fresh++; this.emit('found',k); if(!s.skins.includes('nacre')&&Object.keys(TREASURES).every(t=>TREASURES[t].tier>5||s.found[t])){ s.skins.push('nacre'); this.emit('collected'); } return true; }
  visit(b){ if(BUILD[b.type].income) b.t+=2; const m=BUILD[b.type].moment||{sip:'cafe',ride:'ride',bath:'bath',shop:'toast',read:'story'}[BUILD[b.type].fun]; if(m) this.moment(m); if(m==='cafe') this.goal('visit'); }
  snap(){ this.s.photos++; this.moment('photo'); this.goal('photo'); }
  paint(b,c){ if(!PAINTABLE[b.type]||!PAINT[c]) return false; b.c=c; this.emit('painted',b); if(c) this.goal('paint'); return true; }
  setLook(kind,k){ const s=this.s,L=LOOKS[kind][k]; if(!s.looks.includes(k)){ if(L.cost<0||!this.pay(L.cost)) return false; s.looks.push(k); } if(s[kind]===k) return true; s[kind]=k; this.emit('look'); if(L.cost>0) this.goal('look'); return true; }
  belleGift(){ if(this.s.gift) return 0; this.s.gift=true; this.earn(60); return 60; }
  goal(k,n=1){ const s=this.s; if(k) this.wishHit(k,n); let guard=0; while(guard++<30){ const g=GOALS[s.goal]; if(!g) return; let done=false;
      if(g.k.startsWith('build:')) s.gp=this.all().filter(b=>b.type===g.k.slice(6)).length; else if(g.k==='tier') s.gp=s.top; else if(g.k.startsWith('fish:')) s.gp=s.fish[g.k.slice(5)]||0; else if(g.k.startsWith('story:')) s.gp=s.story[g.k.slice(6)]||0; else if(g.k.startsWith('read:')) s.gp=+s.read.includes(g.k.slice(5)); else if(g.k==='stall') s.gp=s.stalled; else if(g.k==='posts') s.gp=s.posts.length; else if(g.k==='found') s.gp=Object.keys(s.found).length; else if(g.k==='boat') s.gp=s.trips; else if(g.k==='guest') s.gp=Object.keys(s.guests).length; else if(g.k==='upgrade') s.gp=s.ups; else if(g.k==='lvl3') s.gp=this.all().filter(b=>b.lvl>2).length; else if(g.k==='fish') s.gp=this.fishCount; else if(g.k==='worker') s.gp=s.workers.length; else if(g.k==='citrus') s.gp=+s.citrus; else if(g.k==='wish') s.gp=s.wishes; else if(g.k==='tend'&&s.tree) s.gp=s.tree.g; else if(g.k==='letter') s.gp=+s.read.includes('tier2'); else if(g.k==='visit') s.gp=+s.moments.includes('cafe'); else if(g.k==='photo') s.gp=s.photos; else if(g.k==='look') s.gp=+(s.looks.length>2); else if(g.k==='paint') s.gp=+[...s.b,...this.away()].some(b=>b.c); else if(g.k==='trick') s.gp=s.tricks; else if(g.k===k) s.gp+=n;
      done=s.gp>=g.n; if(!done){ this.emit('goal'); return; } s.pearls+=g.r; const was=Object.keys(BUILD).filter(q=>this.open(q)); s.done.push(goalId(g)); s.goal=nextGoal(s.done); s.gp=0; k=null; this.emit('goaldone',g); const now=Object.keys(BUILD).filter(q=>this.open(q)&&!was.includes(q)); if(now.length) this.emit('unlock',now); } }
  pay(c){ if(this.s.pearls<c) return false; this.s.pearls-=c; return true; } earn(n){ this.s.pearls+=n; }
  love(x){ const l=this.level; this.s.bond+=x; if(this.level>l){ const r=15*this.level; this.earn(r); this.emit('level',{level:this.level,r}); } }
  useFlake(){ if(this.s.flakes<1) return false; this.s.flakes--; return true; }
  eat(){ const thanks=this.s.hunger<.92?1+this.s.top:0; this.earn(thanks); this.s.hunger=cl(this.s.hunger+.11); this.love(1); this.goal('eat'); return thanks; } pet(a){ this.s.joy=cl(this.s.joy+a); this.love(a*8); }
  scrub(a){ this.s.clean=cl(this.s.clean+a); }
  cost(type){ const n=this.s.b.filter(b=>b.type===type).length,d=BUILD[type]; if(d.stall) return Math.round(this.top.wish*1.2*1.15**n); return Math.round(d.cost*(d.beauty&&!d.income&&!d.food?1.1:1.28)**n); }
  inside(x,z,w){ const T=this.T; if(x<-T.hx||z<-T.hz||x+w>T.hx||z+w>T.hz) return false; return true; }
  free(x,z,w,skip){ if(!this.inside(x,z,w)) return false; const t=this.s.place==='table'&&this.s.tree; if(t&&skip!=='tree'&&x<t.x+2&&x+w>t.x&&z<t.z+2&&z+w>t.z) return false; return !this.s.b.some(b=>{ if(b.id===skip) return false; const q=BUILD[b.type].size; return x<b.x+q&&x+w>b.x&&z<b.z+q&&z+w>b.z; }); }
  spot(w,skip){ let best=null,bd=1e9; const T=this.T; for(let x=-T.hx;x<=T.hx-w;x++)for(let z=-T.hz;z<=T.hz-w;z++) if(this.free(x,z,w,skip)){ const d=(x+w/2)**2+(z+w/2-.4)**2; if(d<bd){bd=d;best=[x,z];} } return best; }
  place(type,x,z,rot=0){ const d=BUILD[type]; if(!(d.stall?this.stock.some(q=>q.k===type):this.open(type))||(d.max&&this.s.b.filter(b=>b.type===type).length>=d.max)||!this.free(x,z,d.size)||!this.pay(this.cost(type))) return null; const b={id:this.s.nid++,type,x,z,rot,lvl:1,t:0,ready:0,build:d.time}; this.s.b.push(b); if(d.stall) this.s.bought++; this.emit('placed',b); return b; }
  upCost(b){ return Math.round(BUILD[b.type].cost*1.5*2.1**(b.lvl-1)); }
  canUp(b){ const d=BUILD[b.type]; return !!(d.income||d.food||d.clean)&&b.lvl<3&&b.build<=0; }
  upgrade(b){ if(!this.canUp(b)||!this.pay(this.upCost(b))) return false; b.lvl++; this.s.ups++; this.emit('upgraded',b); this.goal('up'); this.goal('upgrade'); return true; }
  sellFor(b){ return Math.round((BUILD[b.type].stall?this.top.wish:BUILD[b.type].cost)*.5); }
  sell(b){ if(BUILD[b.type].home&&this.homes-BUILD[b.type].home<this.fishCount) return false; this.s.b=this.s.b.filter(q=>q!==b); this.earn(this.sellFor(b)); this.emit('sold',b); return true; }
  collect(b){ if(!b.ready) return 0; const v=b.ready; b.ready=0; this.earn(v); this.goal('pop'); return v; }
  fishCost(k){ return Math.round(FISH[k].cost*1.22**(this.s.fish[k]||0)); }
  invite(k){ if(FISH[k].tier>this.s.top||this.fishCount>=this.homes||!this.pay(this.fishCost(k))) return false; this.s.fish[k]=(this.s.fish[k]||0)+1; this.emit('fish',k); this.goal('fish'); return true; }
  hire(k){ if(this.has(k)||WORKERS[k].tier>this.s.top||!this.pay(WORKERS[k].cost)) return false; this.s.workers.push(k); this.emit('worker',k); this.goal('worker'); return true; }
  wear(k){ const S=SKINS[k]; if(!this.s.skins.includes(k)){ if(S.cost<0||!this.pay(S.cost)) return false; this.s.skins.push(k); } this.s.skin=k; this.emit('skin',k); return true; }
  canExpand(){ const s=this.s,i=s.tier+1,n=TIERS[i]; if(!n||i<=s.top) return null; return {n,go:n.place!==s.place,pearls:s.pearls>=n.cost,fish:this.fishCount>=n.fish,citrus:!n.citrus||s.citrus,need:!n.need||s.read.includes(n.need),get ok(){return this.pearls&&this.fish&&this.citrus&&this.need;}}; }
  expand(){ const e=this.canExpand(),s=this.s; if(!e?.ok) return false; this.pay(e.n.cost); s.top=s.tier+1; if(e.go){ this.travel(e.n.place); return true; } s.tier++; if(s.tier===3&&!s.tree) s.tree={g:0,want:null,cd:4,prev:'',fruit:false,x:4,z:-4}; this.emit('expand',s.tier); return true; }
  get treeStage(){ const t=this.s.tree; if(!t) return -1; return t.g<1?0:t.g<2?1:t.g<4?2:t.g<6?3:4; }
  tend(auto){ const t=this.s.tree; if(!t?.want) return null; const w=t.want,a=this.treeStage; t.prev=w; t.want=null; t.g++; t.cd=t.g<3?5:10; const b=this.treeStage; if(t.g>=7) t.fruit=true; this.emit('tended',{w,grew:b>a,stage:b,fruit:t.fruit,auto}); if(!auto) this.goal('tend'); return w; }
  moveTree(x,z){ if(!this.s.tree||!this.free(x,z,2,'tree')) return false; Object.assign(this.s.tree,{x,z}); return true; }
  pick(){ const t=this.s.tree; if(!t?.fruit||this.s.citrus) return false; this.s.citrus=true; this.s.skins.push('citrus'); this.emit('citrus'); return true; }
}
