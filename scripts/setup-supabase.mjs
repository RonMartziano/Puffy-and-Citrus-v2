// Prepares a Supabase project from .env.local: tables, sign-in settings and the membership webhook.
// Needs VITE_SUPABASE_URL and SUPABASE_ACCESS_TOKEN (supabase.com/dashboard/account/tokens). Safe to run again.
import fs from 'node:fs';
const quiet=process.argv.includes('--if-ready'),root=new URL('..',import.meta.url); const env={...process.env};
for(const f of ['.env','.env.local']){ const p=new URL(f,root); if(fs.existsSync(p)) for(const l of fs.readFileSync(p,'utf8').split('\n')){ const m=l.match(/^\s*([A-Z0-9_]+)\s*=\s*["']?(.*?)["']?\s*$/); if(m&&m[2]&&!process.env[m[1]]) env[m[1]]=m[2]; } }
const url=env.VITE_SUPABASE_URL,token=env.SUPABASE_ACCESS_TOKEN,ref=url?.match(/^https:\/\/([a-z0-9]{20})\.supabase\.co\/?$/)?.[1];
if(!token||!ref){ if(quiet) process.exit(0); console.error('Put VITE_SUPABASE_URL (https://<project>.supabase.co) and SUPABASE_ACCESS_TOKEN in .env.local first.\nOr paste supabase/migrations/*.sql into the SQL editor and turn off "Confirm email" under Authentication > Sign In / Providers > Email.'); process.exit(1); }
const sql=fs.readdirSync(new URL('supabase/migrations/',root)).sort().map(f=>fs.readFileSync(new URL('supabase/migrations/'+f,root),'utf8')).join('\n'); const stamp=new URL('node_modules/.supabase-ready',root),mark=ref+':'+sql.length+':'+[...sql].reduce((h,c)=>(h*31+c.charCodeAt(0))|0,7)+(env.REVENUECAT_WEBHOOK_AUTH?':rc':'');
if(quiet&&fs.existsSync(stamp)&&fs.readFileSync(stamp,'utf8')===mark) process.exit(0);
const api=(env.SUPABASE_API||'https://api.supabase.com')+'/v1/projects/'+ref; const call=async(what,path,o)=>{ const r=await fetch(api+path,{...o,headers:{Authorization:'Bearer '+token,...(o.body instanceof FormData?{}:{'Content-Type':'application/json'})}}); if(!r.ok) throw Error(`${what}: ${r.status} ${(await r.text()).slice(0,300)}`); console.log('✓',what); };
try{
  await call('Tables and rules','/database/query',{method:'POST',body:JSON.stringify({query:sql})});
  // Accounts are a username and a password, so there is no inbox to confirm.
  await call('Username sign-in','/config/auth',{method:'PATCH',body:JSON.stringify({external_email_enabled:true,mailer_autoconfirm:true,disable_signup:false,password_min_length:8})});
  if(env.REVENUECAT_WEBHOOK_AUTH){ await call('Webhook password','/secrets',{method:'POST',body:JSON.stringify([{name:'REVENUECAT_WEBHOOK_AUTH',value:env.REVENUECAT_WEBHOOK_AUTH}])}); const f=new FormData(); f.append('metadata',JSON.stringify({name:'revenuecat',entrypoint_path:'index.ts',verify_jwt:false})); f.append('file',new Blob([fs.readFileSync(new URL('supabase/functions/revenuecat/index.ts',root))],{type:'application/typescript'}),'index.ts'); await call('Membership webhook','/functions/deploy?slug=revenuecat',{method:'POST',body:f}); }
  fs.writeFileSync(stamp,mark); console.log('Supabase is ready.');
}catch(e){ console.error('Supabase setup stopped.',e.message); process.exit(quiet?0:1); }
