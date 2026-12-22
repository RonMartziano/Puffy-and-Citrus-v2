// The Puffy Club: a subscription that swaps adverts for a tap. Sold through Apple with RevenueCat.
import {preview} from './ads.js'; const KEY=import.meta.env.VITE_REVENUECAT_IOS_KEY,ID='club';
export async function makeClub(){ if(globalThis.Capacitor?.isNativePlatform?.()) return KEY?store():null; return preview?demo():null; }
const until=info=>{ const e=info?.entitlements?.active?.[ID]; return e?(e.expirationDate?Date.parse(e.expirationDate):8.64e15):0; };
async function store(){ const {Purchases}=await import('@revenuecat/purchases-capacitor'); let user=null; const ready=async()=>{ if(!user) throw Error('Sign in first, so the club stays with your account.'); };
  return {name:'store',async user(id){ if(user===id) return; if(!user) await Purchases.configure({apiKey:KEY,appUserID:id}); else await Purchases.logIn({appUserID:id}); user=id; return until((await Purchases.getCustomerInfo()).customerInfo); },
    async plans(){ await ready(); const o=(await Purchases.getOfferings()).current; return (o?.availablePackages||[]).map(p=>({id:p.identifier,price:p.product.priceString,per:{MONTHLY:'a month',ANNUAL:'a year',WEEKLY:'a week'}[p.packageType]||'',p})); },
    async buy(plan){ await ready(); try{ return until((await Purchases.purchasePackage({aPackage:plan.p})).customerInfo); }catch(e){ if(e.userCancelled||e.code==='1') return 0; throw Error('The purchase did not go through. You have not been charged.'); } },
    async restore(){ await ready(); return until((await Purchases.restorePurchases()).customerInfo); }}; }
function demo(){ return {name:'demo',async user(){},async plans(){ return [{id:'month',price:'Test price',per:'a month'},{id:'year',price:'Test price',per:'a year'}]; },async buy(){ return Date.now()+36e5; },async restore(){ return 0; }}; }
