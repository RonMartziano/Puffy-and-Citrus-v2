import {execSync} from 'node:child_process';
// Every build carries an id and publishes the same id in version.json, so a page that is still open can tell it has gone out of date.
const sha=()=>{ try{ return execSync('git rev-parse --short HEAD',{stdio:['ignore','pipe','ignore']}).toString().trim(); }catch{ return ''; } };
export default ({command})=>{ const id=command==='build'?`${sha()}-${Date.now().toString(36)}`:''; return {base:'./',define:{__BUILD__:JSON.stringify(id)},build:{target:'es2022',chunkSizeWarningLimit:1500},plugins:[{name:'version',generateBundle(){ this.emitFile({type:'asset',fileName:'version.json',source:JSON.stringify({build:id})}); }}]}; };
