// Accounts and saves. The game lives in Supabase. The browser keeps one thing, the sign-in, so players stay signed in on their device.
const URL_=import.meta.env.VITE_SUPABASE_URL?.replace(/\/+$/,''),KEY=import.meta.env.VITE_SUPABASE_PUBLISHABLE_KEY||import.meta.env.VITE_SUPABASE_ANON_KEY;
// Supabase accounts need an email address. A username becomes one at the project's own host, and nothing is ever sent to it.
const host=(()=>{ try{ const h=new URL(URL_).hostname; return h.includes('.')&&!/^[\d.]+$/.test(h)?h:'players.invalid'; }catch{ return 'players.invalid'; } })();
// The shortest password we accept. 1 while testing; raise it to 8 before the App Store release. Supabase itself insists on 6 or more,
// so a short one is lengthened on the way out, the same way every time.
export const SHORTEST=1; export const shortPass=p=>p.length>=SHORTEST?'':SHORTEST>1?`Passwords are ${SHORTEST} characters or more.`:'Type a password.'; const word=p=>p.length<8?p+'.puffy-and-citrus':p; const KEEP='puffy2.signin';
export const NAME=/^[a-z0-9_]{3,20}$/; const mail=n=>`${n}@${host}`;
const SAY={user_already_exists:'That username is taken. Try another, or sign in.',email_exists:'That username is taken. Try another, or sign in.',invalid_credentials:'That username and password don’t match.',weak_password:'Supabase turned that password down. Try another.',over_request_rate_limit:'Too many tries. Wait a minute, then try again.',signup_disabled:'New accounts are switched off in Supabase.',email_not_confirmed:'Turn off “Confirm email” in Supabase, then make the account again.'};
export class Cloud{
  constructor(){ this.ready=!!(URL_&&KEY); this.session=crypto.randomUUID?.()||'10000000-1000-4000-8000-100000000000'.replace(/[018]/g,c=>(c^crypto.getRandomValues(new Uint8Array(1))[0]&15>>c/4).toString(16)); this.seq=0; this.user=null; this.state='saved'; this.on=()=>{}; }
  async client(){ if(!this.sb){ const {createClient}=await import('@supabase/supabase-js'); this.sb=createClient(URL_,KEY,{auth:{persistSession:true,storageKey:KEEP,autoRefreshToken:true,detectSessionInUrl:false}}); this.sb.auth.onAuthStateChange((e,s)=>{ this.token=s?.access_token; }); } return this.sb; }
  async auth(f){ let r; try{ r=await f(await this.client()); }catch{ throw Error('Can’t reach the server. Check your connection.'); } const {data,error}=r; if(error) throw Error(SAY[error.code]||(error.status===0||error.name==='AuthRetryableFetchError'?'Can’t reach the server. Check your connection.':error.message)); if(!data.session) throw Error(SAY.email_not_confirmed); return this.is(data.session); }
  is(s){ this.token=s.access_token; this.user=s.user; this.name=s.user.user_metadata?.username||s.user.email?.split('@')[0]||'Puffy’s friend'; return s.user; }
  // Still signed in on this device from last time?
  async resume(){ const {data}=await (await this.client()).auth.getSession(); return data?.session?this.is(data.session):null; }
  forget(){ try{ localStorage.removeItem(KEEP); }catch{} this.user=this.token=null; }
  signUp(n,password){ return this.auth(c=>c.auth.signUp({email:mail(n),password:word(password),options:{data:{username:n}}})); }
  signIn(n,password){ return this.auth(c=>c.auth.signInWithPassword({email:mail(n),password:word(password)})); }
  // For the App Store version: pass the identity token from the native Apple sheet.
  signInApple(token,nonce){ return this.auth(c=>c.auth.signInWithIdToken({provider:'apple',token,nonce})); }
  async load(){ const {data,error}=await this.sb.rpc('load_game',{p_session:this.session}); if(error) throw Error(error.code==='PGRST202'?'The database isn’t set up yet. Run “npm run setup:supabase”.':'Can’t open your saved town. Try again.'); this.seq=0; return {data:data.data,skew:Date.parse(data.now)-Date.now(),club:data.club_until?Date.parse(data.club_until):0}; }
  set(s){ if(s!==this.state){ this.state=s; this.on(s); } }
  // One save at a time; the newest state always wins. Resolves true once the database has it.
  async save(get){ if(!this.user||this.state==='taken') return false; this.get=get; if(this.busy){ this.again=true; return this.busy; } clearTimeout(this.timer);
    this.busy=(async()=>{ const {data,error}=await this.sb.rpc('save_game',{p_session:this.session,p_seq:++this.seq,p_data:get()}); if(data?.taken){ this.set('taken'); return false; } if(error){ this.fails=(this.fails||0)+1; if(this.fails>1) this.set('lost'); this.timer=setTimeout(()=>this.save(this.get),Math.min(30e3,2e3*2**this.fails)); return false; } this.fails=0; this.set('saved'); return true; })().catch(()=>false);
    const ok=await this.busy; this.busy=null; if(this.again&&this.state!=='taken'){ this.again=false; return this.save(this.get); } return ok; }
  // The page is closing: a request the browser finishes on its own.
  last(state){ if(!this.user||!this.token||this.state==='taken') return; fetch(`${URL_}/rest/v1/rpc/save_game`,{method:'POST',keepalive:true,headers:{apikey:KEY,Authorization:'Bearer '+this.token,'Content-Type':'application/json'},body:JSON.stringify({p_session:this.session,p_seq:++this.seq,p_data:state})}).catch(()=>{}); }
  async signOut(){ clearTimeout(this.timer); await this.sb?.auth.signOut({scope:'local'}).catch(()=>{}); this.forget(); }
  async remove(){ const {error}=await this.sb.rpc('delete_account'); if(error) throw Error('The account could not be deleted. Try again.'); clearTimeout(this.timer); this.forget(); }
}
// Towns made before accounts existed were kept in the browser. Read once, moved to the database, then removed.
export const legacy={ read(){ try{ const s=JSON.parse(localStorage.getItem('puffy2.save')); return s?.v===1&&s.intro?s:null; }catch{ return null; } }, clear(){ try{ localStorage.removeItem('puffy2.save'); }catch{} } };
