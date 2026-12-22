// The album. Pure data: chords by name, melodies as "note:beats" with | between bars. mood: day, night. tier: how far the city must have grown.
const PC={C:0,D:2,E:4,F:5,G:7,A:9,B:11}, Q={'':[0,4,7],m:[0,3,7],6:[0,4,7,9],m6:[0,3,7,9],7:[0,4,7,10],maj7:[0,4,7,11],m7:[0,3,7,10],9:[0,4,7,10,14],maj9:[0,4,7,11,14],m9:[0,3,7,10,14],sus:[0,5,7,10],'7b9':[0,4,7,10,13]};
const pc=s=>(PC[s[0]]+(s[1]==='#'?1:s[1]==='b'?-1:0)+12)%12;
export const midi=s=>{ const m=s.match(/^([A-G][#b]?)(\d)$/); return PC[m[1][0]]+(m[1][1]==='#'?1:m[1][1]==='b'?-1:0)+12*(+m[2]+1); };
// A chord becomes a bass note and four upper voices that move as little as possible from the last ones.
export function voice(name,prev){ const m=name.match(/^([A-G][#b]?)(.*)$/),r=pc(m[1]),iv=Q[m[2]]; if(!iv) throw Error('chord '+name); let tones=iv.map(i=>(r+i)%12); if(tones.length>4) tones=tones.slice(1); const c0=prev?prev.reduce((a,b)=>a+b,0)/prev.length:62; let best=null,bd=1e9; for(let inv=0;inv<tones.length;inv++) for(const base of[48,60]){ let v=[],last=base-1; for(let i=0;i<tones.length;i++){ let n=tones[(i+inv)%tones.length]; while(n<=last) n+=12; v.push(n); last=n; } const c=v.reduce((a,b)=>a+b,0)/v.length,d=Math.abs(c-c0)+Math.abs(c-62)*.5; if(d<bd){bd=d;best=v;} } while(best.length<4) best=[...best,best[best.length-3]+12].sort((a,b)=>a-b); let b=r+36; if(b<38) b+=12; if(b>47) b-=12; return {name,b,v:best,pcs:iv.map(i=>(r+i)%12)}; }
export const melody=s=>s.split('|').map(bar=>{ let q=0; const o=[]; for(const t of bar.trim().split(/\s+/)){ const [n,d]=t.split(':'); if(n!=='r') o.push([q,midi(n),+d]); q+=+d; } o.len=q; return o; });
const S=(name,o)=>({name,meter:4,sw:.5,tier:1,mood:'day',...o});
export const SONGS=[
 S('Kitchen Table',{bpm:98,sw:.58,band:'swing',lead:['kal','felt'],key:'F',
  A:{ch:'F Am7 Dm Bb6 F Gm7 Csus C7',mel:'A4:.5 C5:.5 F5:1.5 E5:.5 D5:1|E5:1 C5:1 G4:.5 C5:.5 D5:1|F5:1 D5:.5 F5:.5 A5:1 G5:1|F5:1.5 D5:.5 Bb4:1 C5:1|C5:.5 F5:.5 A5:1.5 G5:.5 F5:1|G5:1 F5:.5 D5:.5 Bb4:1 D5:1|F5:1 G5:1 F5:1 D5:1|E5:1.5 D5:.5 C5:2'},
  B:{ch:'Dm Am7 Bb F Gm7 Am7 Bb C7',mel:'A5:1.5 G5:.5 F5:1 D5:1|E5:1.5 D5:.5 C5:1 A4:1|D5:.5 F5:.5 Bb5:1.5 A5:.5 G5:1|A5:2 F5:1 G5:1|G5:1 Bb5:1.5 A5:.5 G5:1|E5:1 G5:1 C6:1 A5:1|Bb5:1 A5:1 F5:1 D5:1|E5:1 G5:1 Bb5:2'}}),
 S('Low Tide',{bpm:122,band:'bossa',lead:['vib','reed'],key:'D',
  A:{ch:'Dmaj7 Dmaj7 Em9 A9 F#m7 B7b9 Em9 A9',mel:'F#5:1.5 A5:.5 F#5:1 E5:1|C#5:2.5 r:.5 A4:1|G5:1.5 B5:.5 G5:1 F#5:1|E5:3 r:1|A5:1.5 C#6:.5 A5:1 F#5:1|D#5:1.5 F#5:.5 A5:2|G5:1 F#5:.5 E5:1 B4:1.5|C#5:1.5 E5:.5 G5:2'},
  B:{ch:'Gmaj7 A7 F#m7 Bm7 Gmaj7 A7 Dmaj7 D7',mel:'B5:2 A5:1 G5:1|G5:1.5 E5:.5 C#5:2|A5:2 G5:1 F#5:1|F#5:1.5 D5:.5 B4:2|B4:1 D5:1 G5:1 B5:1|C#6:1.5 B5:.5 A5:2|A5:1 F#5:1 D5:2|r:2 A4:1 D5:1'}}),
 S('Window Seat',{bpm:138,meter:3,band:'waltz',lead:['reed','felt'],key:'G',
  A:{ch:'G Bm7 C G Am7 D7 G D7',mel:'D5:2 G5:1|F#5:2 D5:1|E5:1 G5:1 C6:1|B5:3|C6:2 A5:1|F#5:1 E5:1 F#5:1|G5:2 B4:1|A4:2 r:1'},
  B:{ch:'Em7 Bm7 C G Am7 Cm6 G D7',mel:'E5:1 G5:1 B5:1|D6:2 B5:1|C6:1 B5:1 G5:1|D5:3|E5:1 A5:1 C6:1|Eb6:2 C6:1|B5:2 G5:1|F#5:1 D5:1 A4:1'}}),
 S('Ukulele Weather',{bpm:112,sw:.56,band:'strum',lead:['whistle','kal'],key:'C',tier:2,
  A:{ch:'C Em7 F Fm6 C A7 Dm7 G7',mel:'G5:1 E5:.5 G5:1 A5:.5 G5:1|B5:1.5 G5:.5 E5:2|A5:1 C6:.5 A5:1 G5:.5 F5:1|Ab5:1.5 F5:.5 C5:2|G5:1 E5:.5 G5:1 C6:.5 B5:1|C#6:1.5 A5:.5 E5:2|F5:1 A5:.5 C6:1 A5:1.5|B5:1 G5:1 D5:1 r:1'},
  B:{ch:'F G Em7 Am7 F G C C7',mel:'C6:1.5 A5:.5 F5:2|D6:1.5 B5:.5 G5:2|B5:1 G5:1 E5:1 G5:1|A5:3 r:1|A5:.5 C6:.5 F6:1 E6:1 C6:1|D6:1 B5:1 G5:1 F5:1|E5:2 G5:1 C6:1|Bb5:2 G5:2'}}),
 S('Rain on the Glass',{bpm:74,band:'slow',lead:['vib','felt'],key:'G',tier:2,
  A:{ch:'Cmaj7 Bm7 Cmaj7 D Em7 Cmaj7 Am7 B7',mel:'B5:2 G5:2|A5:1 F#5:3|E5:2 G5:1 B5:1|A5:4|G5:2 B5:1 D6:1|C6:1 B5:3|A5:1 C6:1 E5:2|F#5:2 D#5:2'},
  B:{ch:'G D Em7 Cmaj7 G D C D',mel:'D6:3 B5:1|A5:2 F#5:2|G5:1 B5:1 E6:2|E6:1 D6:1 B5:2|D6:3 G5:1|F#5:1 A5:1 D6:2|C6:2 G5:2|A5:4'}}),
 S('The Whole Town Turned Up',{bpm:118,sw:.6,band:'parade',lead:['reed','box'],key:'Bb',tier:3,
  A:{ch:'Bb Gm7 Cm7 F7 Bb Bb7 Eb F7',mel:'Bb5:1 D6:.5 Bb5:.5 F5:1 Bb5:1|G5:1.5 Bb5:.5 D6:2|C6:1 Bb5:.5 G5:.5 Eb5:1 G5:1|A5:2 F5:2|Bb5:1 D6:.5 F6:.5 D6:2|D6:1.5 C6:.5 Ab5:2|G5:1 Bb5:1 Eb6:2|C6:1 A5:1 F5:2'},
  B:{ch:'Eb F Dm7 Gm7 Cm7 F7 Bb F7',mel:'G5:1 Bb5:1 Eb6:2|F6:1.5 Eb6:.5 C6:2|D6:1 A5:1 F5:2|G5:1 Bb5:1 D6:2|C6:1.5 Eb6:.5 G5:2|A5:1 C6:1 Eb6:2|D6:2 Bb5:1 D6:1|C6:1 A5:1 F5:2'}}),
 S('Lullaby for Nan',{bpm:88,meter:3,band:'lull',lead:['box','glass'],key:'D',mood:'night',
  A:{ch:'D A Bm7 F#m7 G D Em7 A7',mel:'F#5:2 A5:1|E5:3|D5:2 F#5:1|C#5:3|B4:1 D5:1 G5:1|F#5:2 D5:1|E5:1 G5:1 F#5:1|E5:3'},
  B:{ch:'G A F#m7 Bm7 G A D D',mel:'B5:2 G5:1|A5:2 E5:1|A5:1 F#5:1 C#5:1|D5:3|G5:1 B5:1 D6:1|C#6:2 A5:1|D6:3|r:1 A5:1 F#5:1'}}),
 S('Moon Jellies',{bpm:62,band:'drift',lead:['glass','felt'],key:'C',mood:'night',
  A:{ch:'Fmaj7 Em7 Fmaj7 G Am7 Em7 Fmaj7 Gsus',mel:'C6:3 A5:1|B5:4|A5:2 E5:2|D5:4|C5:1 E5:1 A5:2|G5:4|A5:2 C6:1 E6:1|D6:4'},
  B:{ch:'Dm9 G6 Cmaj9 Am7 Dm9 G6 Cmaj9 Cmaj9',mel:'F5:2 A5:2|B5:3 G5:1|E5:2 G5:1 B5:1|C6:4|A5:1 F5:1 E5:2|D5:2 G5:2|E5:4|r:2 G5:2'}})];
export const FORM=['intro','A','A2','B','solo','B2','A3','end'];
export const scaleOf=k=>{ const r=pc(k); return [0,2,4,5,7,9,11].map(i=>(r+i)%12); };
