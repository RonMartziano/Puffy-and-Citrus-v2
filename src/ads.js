// Adverts are always the player's choice: a button says what they get, and closing early costs nothing.
// Nothing here ever opens by itself. Where offers may appear, and how often, is decided in Game.canBoost.
const native=()=>!!globalThis.Capacitor?.isNativePlatform?.(); export const preview=import.meta.env.DEV||import.meta.env.VITE_ADS_PREVIEW==='1';
const TEST='ca-app-pub-3940256099942544/1712485313';
export async function makeAds(){ if(native()) return admob(); return preview?demo():null; }
async function admob(){ const {AdMob,RewardAdPluginEvents:E}=await import('@capacitor-community/admob'); const adId=import.meta.env.VITE_ADMOB_REWARDED_IOS||TEST; let started;
  // Consent and Apple's tracking question are only asked the first time somebody chooses to watch one.
  const start=()=>started??=(async()=>{ await AdMob.initialize({initializeForTesting:adId===TEST}); try{ const c=await AdMob.requestConsentInfo(); if(c.isConsentFormAvailable&&c.status==='REQUIRED') await AdMob.showConsentForm(); const t=await AdMob.trackingAuthorizationStatus(); if(t.status==='notDetermined') await AdMob.requestTrackingAuthorization(); }catch{} })().catch(e=>{ started=null; throw e; });
  return {name:'admob',async show(){ let won=false; const L=await AdMob.addListener(E.Rewarded,()=>won=true); let done; const shut=new Promise(r=>done=r),D=await AdMob.addListener(E.Dismissed,()=>done()),F=await AdMob.addListener(E.FailedToShow,()=>done()); try{ await start(); await AdMob.prepareRewardVideoAd({adId}); await AdMob.showRewardVideoAd(); await shut; return won; }catch{ return null; }finally{ L.remove(); D.remove(); F.remove(); } }}; }
// A stand-in for development: same timing, no advert.
function demo(){ return {name:'demo',show:()=>new Promise(res=>{ const e=document.createElement('div'); e.id='ad'; let n=5; const draw=()=>e.innerHTML=`<p>An advert would play here</p><b>${n||'Done'}</b><button class="btn k">${n?'Close without the reward':'Collect'}</button>`; draw(); document.body.append(e); const t=setInterval(()=>{ n--; draw(); if(!n) clearInterval(t); },1000); e.onclick=q=>{ if(q.target.tagName!=='BUTTON') return; clearInterval(t); e.remove(); res(!n); }; })}; }
