// Balance + content. Pure data so it can be simulated headlessly (see test/economy.mjs).
import garden from './campaign/garden.js'; import shore from './campaign/shore.js'; import {PLACE,STORIES,STORY_SKINS,GUESTS,CURIOS,STALL_SKINS,STALL_HATS,BOATS,EXTRA} from './campaign/kitchen.js';
// Chapters in order. To add one, write a pack like campaign/shore.js and list it here.
export const PACKS=[garden,shore]; export {STORIES,GUESTS,BOATS,CURIOS,STALL_SKINS,STALL_HATS};
export const PLACES={table:PLACE};
export const TIERS=[null,
 {name:'The Rock Pool',round:true,hx:2,hz:2,gx:3.35,gz:3.35,h:5.0,cost:0,fish:0,treasure:24,wish:20,moment:15,size:1.25},
 {name:'The Little Lagoon',hx:4,hz:3,gx:4.6,gz:3.6,h:5.6,cost:160,fish:2,treasure:58,wish:45,moment:25,size:1.4},
 {name:'The Reef Village',hx:6,hz:4,gx:6.7,gz:4.7,h:7.0,cost:800,fish:5,treasure:130,wish:130,moment:60,size:1.5},
 {name:'The Sunken Town',hx:8,hz:5,gx:8.8,gz:5.8,h:8.4,cost:6000,fish:10,citrus:true,treasure:300,wish:420,moment:120,size:1.62},
 {name:'Puffopolis',hx:11,hz:7,gx:12,gz:8,h:10,cost:24000,fish:18,treasure:700,wish:1100,moment:250,size:1.75}];
const b=(name,size,tier,cost,o)=>({name,size,tier,cost,...o});
// `after` is the quest that reveals a building. The shop only ever shows what is unlocked, plus the next thing coming.
// `fun` is what neighbours do there. `note` is where it came from: everything in the city was in Nan's boxes.
export const BUILD={
 shell_cottage:b('Shell cottage',1,1,25,{home:2,income:3,every:18,time:4,text:'Home for 2 fish',note:'Nan brought these shells back from every holiday, in her good hat.'}),
 coral_tube:b('Trumpet coral',1,1,12,{after:'pop3',beauty:2,time:1.5,text:'Keeps Puffy cheerful'}),
 kelp_bed:b('Sardine-tin garden',1,1,20,{after:'fish1',food:1,time:4,text:'Grows food for Puffy',note:'Nan never threw away a tin. Or a rubber band.'}),
 seagrass:b('Seagrass',1,1,8,{after:'build:kelp_bed1',beauty:1,time:1,text:'Keeps Puffy cheerful'}),
 oyster:b('Pearl oyster',1,1,45,{after:'scrub1',income:7,every:22,time:6,parts:['oyster_pearl'],text:'Makes pearls'}),
 teacup_cafe:b('Teacup café',2,2,130,{after:'letter1',income:20,every:26,time:12,fun:'sip',cap:3,text:'Neighbours drop in for tea',note:'The good cups. Never used, dusted every Sunday.'}),
 lantern:b('Bulb lantern',1,2,38,{after:'visit1',beauty:3,glow:1,time:4,text:'Glows after dark',note:'The bulb from the hall. It was always left on for someone.'}),
 coral_fan:b('Fan coral',1,2,24,{after:'trick1',beauty:3,time:1.5,text:'Keeps Puffy cheerful'}),
 filter:b('Thimble filter',1,2,70,{after:'wish1',clean:1,time:8,text:'Keeps the green fluff away',note:'Her sewing thimble. It fitted nobody else.'}),
 marbles:b('Lost marbles',1,2,30,{after:'paint1',beauty:3,time:1.5,text:'Keeps Puffy cheerful'}),
 anemone:b('Anemone',1,3,34,{after:'tier3',beauty:4,time:1.5,text:'Keeps Puffy cheerful'}),
 carousel:b('Cotton-reel carousel',2,3,280,{after:'tend2',income:26,every:26,beauty:6,time:14,fun:'ride',cap:6,parts:['carousel_spin'],text:'Neighbours ride round and round',note:'Red cotton, for mending school jumpers. There were a lot of school jumpers.'}),
 button_path:b('Button stepping stone',1,3,6,{after:'build:carousel1',beauty:1,time:.5,text:'Pretty underfin'}),
 greenhouse:b('Bell-jar greenhouse',2,3,300,{after:'citrus1',food:3,grow:1,beauty:4,time:18,parts:['greenhouse_glass'],text:'Food for Puffy, by the basket'}),
 teapot_house:b('Teapot townhouse',2,3,240,{after:'photo1',home:5,income:14,every:24,time:16,text:'Home for 5 fish',note:'It poured badly for forty years and she would not hear a word against it.'}),
 bath_house:b('Soap-dish bath house',2,3,420,{after:'build:teapot_house1',income:32,every:26,beauty:5,time:16,fun:'bath',cap:3,text:'Neighbours come out sparkling',note:'Two children, one bath, and most of the water on the floor.'}),
 coral_brain:b('Brain coral',1,3,40,{after:'look1',beauty:4,time:1.5,text:'Keeps Puffy cheerful'}),
 music_box:b('Music box theatre',2,4,1300,{after:'tier4',income:75,every:34,beauty:10,time:24,fun:'show',parts:['music_box_spin'],text:'Puts on a show for everyone',note:'She wound it when the weather was bad.'}),
 bakery:b('Toaster bakery',2,4,2400,{after:'build:music_box1',income:95,every:34,food:2,time:22,fun:'shop',cap:3,parts:['bakery_toast'],text:'Neighbours pop in. So does the toast',note:'It only ever did one side. You got used to it.'}),
 library:b('Storybook library',2,4,3800,{after:'wish6',income:90,every:34,beauty:12,time:24,fun:'read',cap:4,text:'Neighbours gather for a story',note:'She did all the voices. Even the narrator had a voice.'}),
 clock_tower:b('Pocket-watch tower',2,5,14000,{after:'tier5',max:1,boost:.2,beauty:12,time:30,parts:['clock_hour','clock_minute'],text:'All earnings +20%',note:'Grandad’s watch. It is going again.'}),
 castle:b('The Sandcastle',3,5,36000,{after:'build:clock_tower1',max:1,home:12,income:260,every:40,beauty:30,time:45,text:'Home for 12, and a crown for the reef',note:'We built one every summer, and every evening the sea had it back. Not this one.'})};
export const FISH={tetra:{name:'Neon tetra',tier:1,cost:15,scale:.50,text:'Swims in a glittering little shoal'},clown:{name:'Clownfish',tier:2,cost:45,scale:.56,text:'Thinks it is the funny one'},tang:{name:'Blue tang',tier:3,cost:120,scale:.68,text:'Forgets your name, never your kindness'},angel:{name:'Angelfish',tier:4,cost:320,scale:.72,text:'Very elegant. Knows it.'},jelly:{name:'Moon jelly',tier:4,cost:520,scale:.62,text:'Glows in the dark'}};
export const WORKERS={worker_shrimp:{name:'Pip the shrimp',job:'Nibbles up the green fluff',tier:2,cost:180},worker_crab:{name:'Bolt the hermit crab',job:'Builds three times faster',tier:2,cost:240},worker_snail:{name:'Mabel the snail',job:'Tends the tree and gardens',tier:3,cost:420},worker_seahorse:{name:'Otto the seahorse',job:'Collects pearls for you',tier:4,cost:900}};
export const SKINS={gold:{name:'Goldfish',cost:0,main:'#ff7a1a',belly:'#ffe7b8',fin:'#fff3dc'},classic:{name:'First Puffy',cost:0,main:'#6fd0e0',belly:'#d8f5f8',fin:'#4fb3c9',spikes:1},calico:{name:'Calico',cost:180,main:'#ff7a1e',belly:'#fff2e2',fin:'#ffffff',spot:'#2c2a3a',s:1},koi:{name:'Koi',cost:320,main:'#fff6ec',belly:'#ffffff',fin:'#ffe1d8',spot:'#f0320f',s:1},moor:{name:'Black moor',cost:450,main:'#25202e',belly:'#5b4a52',fin:'#8d6a5a'},sakura:{name:'Cherry blossom',cost:600,main:'#ff86ac',belly:'#fff0f4',fin:'#ffd9ea',spot:'#ffffff',s:.8},citrus:{name:'Marmalade',cost:-1,main:'#ff9a00',belly:'#ffe76a',fin:'#8fd14a',how:'Grow Citrus to unlock'},mint:{name:'Sea glass',cost:1100,main:'#27b79a',belly:'#e2fff0',fin:'#b7f7ff'},nacre:{name:'Mother of pearl',cost:-1,main:'#e6d3f0',belly:'#ffffff',fin:'#c4eef0',spark:1,how:'Find the 10 treasures of the cove'},beach:{name:'Beachcomber',cost:-1,tier:2,main:'#ff8a5c',belly:'#ffe9b8',fin:'#ffd98a',spot:'#fff0c9',s:.55},isle:{name:'Islander',cost:-1,tier:3,main:'#ff5a72',belly:'#fff0d2',fin:'#43d3c4',spot:'#ffb02e',s:.6},star:{name:'Opening night',cost:-1,tier:4,main:'#6a3fb5',belly:'#f3d6ff',fin:'#ff9ac0',spot:'#ffd45a',s:.45},mayor:{name:'Mayor of Puffopolis',cost:-1,tier:5,main:'#f2a51e',belly:'#fff6d8',fin:'#d8324a',spark:1},galaxy:{name:'Midnight sky',cost:3200,main:'#2a1f7a',belly:'#8a5be0',fin:'#ff9ae0',spot:'#143a9a',s:1,spark:1}};
// One hat per new home. Hats and colours mix freely.
export const HATS={straw:{name:'Straw hat',tier:2,skin:'beach',from:'Nan’s, for the seaside.'},flowers:{name:'Flower crown',tier:3,skin:'isle',from:'The children in Tuvalu made it.'},top:{name:'Top hat',tier:4,skin:'star',from:'From a box marked “Fancy”.'},crown:{name:'Paper-shop crown',tier:5,skin:'mayor',from:'The whole town chipped in.'}};
// What Puffy can learn, by friendship level.
export const TRICKS={loop:{name:'Loop',lvl:1},ring:{name:'Bubbles',lvl:2},ball:{name:'Ball',lvl:3},jump:{name:'Jump',lvl:4},dance:{name:'Dance',lvl:5}};
// Small favours. They never run out of time, and one new one turns up a little while after the last.
export const WISHES=[
 {k:'lamp',by:['tetra','clown'],tier:2,t:'I keep bumping into the café after dark. Could we have a lantern?',d:'Place a bulb lantern',do:'build:lantern'},
 {k:'snack',by:['clown','tang'],tier:2,t:'Puffy shares his crumbs with me. Don’t tell him I told you. Could you feed him?',d:'Feed Puffy 3 times',do:'eat',n:3},
 {k:'fan',by:['tetra'],tier:2,t:'Something tall and pink would be lovely to hide behind. For games. Not because I’m shy.',d:'Place a fan coral',do:'build:coral_fan'},
 {k:'trick',by:['clown','tetra'],tier:2,t:'I told everyone Puffy can do tricks. Now they all want to see one.',d:'Ask Puffy for 2 tricks',do:'trick',n:2},
 {k:'garden',by:['tetra','tang'],tier:2,t:'My gran grew kelp. I’d like some to look at while I think.',d:'Plant a sardine-tin garden',do:'build:kelp_bed'},
 {k:'clean',by:['tang','clown'],tier:2,t:'I waved at someone for ten minutes today. It was a bit of fluff.',d:'Clear the green fluff',do:'scrub',n:2},
 {k:'new',by:['clown','tetra'],tier:2,t:'It would be nice to have someone new to say good morning to.',d:'Invite a neighbour',do:'fish'},
 {k:'cuddle',by:['puffy'],tier:2,t:'Puffy has been following your finger around all day.',d:'Give Puffy a cuddle',do:'pet'},
 {k:'paint',by:['clown','tang'],tier:3,t:'My house is the same colour as my neighbour’s and I keep going home to the wrong one.',d:'Paint a building',do:'paint'},
 {k:'tree',by:['tang','clown'],tier:3,t:'I sat with the little tree today. I think it likes company.',d:'Look after the tree 2 times',do:'tend',n:2,seed:1},
 {k:'path',by:['tetra'],tier:3,t:'If there were stepping stones I would step on them. I’ve thought about it a lot.',d:'Lay 3 button stepping stones',do:'build:button_path',n:3},
 {k:'anem',by:['clown'],tier:3,t:'I’m a clownfish. I would like an anemone. I don’t make the rules.',d:'Place an anemone',do:'build:anemone'},
 {k:'better',by:['tang','clown'],tier:3,t:'The café queue goes round the corner now. Could you make something bigger?',d:'Upgrade a building',do:'up'},
 {k:'giggle',by:['tang','tetra'],tier:3,t:'Is it true that Citrus giggles if you tap? Somebody should check. I’ll wait here.',d:'Tap Citrus 3 times',do:'giggle',n:3,citrus:1},
 {k:'ball',by:['puffy'],tier:3,t:'Puffy has been staring at the ball. Then at you. Then at the ball.',d:'Play ball with Puffy',do:'ball',lvl:3},
 {k:'portrait',by:['angel','tang'],tier:4,t:'I have a good side. It would be a shame if nobody recorded it.',d:'Take a photo',do:'photo'},
 {k:'light2',by:['jelly','angel'],tier:4,t:'I glow a little. I’d feel less odd if other things did too.',d:'Place 2 bulb lanterns',do:'build:lantern',n:2},
 {k:'dance',by:['angel','clown'],tier:4,t:'We’ve hired a theatre and nobody will go first. Would Puffy?',d:'Ask Puffy to dance',do:'dance',lvl:5}];
export const TREE_WANTS={light:{say:'Sunlight, please',icon:'sun'},bubbles:{say:'Some warm bubbles',icon:'bubbles'},song:{say:'Sing to me',icon:'note'}};
export const PAINT=[{name:'Original'},{name:'Lagoon',hex:'#1f9bb0'},{name:'Honey',hex:'#ffb02e'},{name:'Lilac',hex:'#9a7bea'},{name:'Kelp',hex:'#5cb85a'},{name:'Blossom',hex:'#ff7fae'}];
// The colour each building is recognised by. Paint replaces that hue and leaves doors, brass and glass alone.
export const PAINTABLE={shell_cottage:'#ff7f63',teacup_cafe:'#8fd9c4',teapot_house:'#ff8f7f',music_box:'#a65f3c',clock_tower:'#2f9aa3',castle:'#ff7f6b'};
export const LOOKS={sand:{shore:{name:'Shore sand',a:'#f0cf9c',b:'#ffeac6',cost:0},rose:{name:'Rose sand',a:'#d99a92',b:'#f3c8ba',cost:120},pearl:{name:'Moon sand',a:'#c9c3cf',b:'#f1ecec',cost:400},dark:{name:'Volcano sand',a:'#4b4654',b:'#6e6672',cost:900}},
 water:{lagoon:{name:'Lagoon water',a:'#8ce9e4',b:'#1c93c4',cost:0},fern:{name:'Fern water',a:'#c2f0b4',b:'#2f9c88',cost:180},peach:{name:'Peach water',a:'#ffdcc6',b:'#c27aa6',cost:500},deep:{name:'Midsea water',a:'#74b8ff',b:'#2350bf',cost:1200}}};
export const TREASURES={spiral_shell:{name:'Spiral shell',tier:1,text:'Hold it up and you hear a kitchen.'},tr_coin:{name:'Fish coin',tier:1,text:'Worth one fish, once.'},button_path:{name:'Coat button',tier:1,text:'Somewhere, a coat is cold.'},starfish:{name:'Starfish',tier:1,text:'Not lost. Just visiting.'},tr_key:{name:'Brass key',tier:2,text:'Opens something. Nobody remembers what.'},marbles:{name:'Marbles',tier:2,text:'Someone really has lost them.'},tr_dice:{name:'Lucky die',tier:2,text:'Always lands on wet.'},tr_spoon:{name:'Teaspoon',tier:3,text:'The café would like it back.'},tr_ring:{name:'Sea-glass ring',tier:3,text:'Someone said yes.'},tr_boat:{name:'Toy boat',tier:4,text:'It had one job.'}};
export const MOMENTS={cafe:{name:'First customer',pic:'teacup_cafe',how:'Open the café and wait for a visitor'},bedtime:{name:'Lights on',pic:'shell_cottage',how:'Watch a neighbour go home at night'},parade:{name:'Follow the leader',pic:'tetra',how:'Invite five neighbours and watch Puffy'},ride:{name:'Hold on tight',pic:'carousel',how:'Build the cotton-reel carousel'},bath:{name:'Bath night',pic:'bath_house',how:'Build the soap-dish bath house'},concert:{name:'Opening night',pic:'music_box',how:'Build the music box theatre'},toast:{name:'Fresh from the slot',pic:'bakery',how:'Build the toaster bakery'},story:{name:'Once upon a tide',pic:'library',how:'Build the storybook library'},ball:{name:'Good catch',pic:'toy_ball',how:'Play ball with Puffy'},snuggle:{name:'Two of a kind',pic:'m_citrus',how:'Find Puffy and Citrus asleep together'},photo:{name:'Say cheese',pic:'citrus',how:'Take a photo'}};
// Belle's story. `re` are the player's replies: `back` opens her next letter.
export const LETTERS=[
 {k:'start',title:'The eleven boxes',art:'boxes',text:'This is Puffy. He lives in the cove at the bottom of Nan’s garden. She sat on the jetty every evening and told him everything.\n\nWhen the house was sold I kept the cove, and eleven boxes I could not bring myself to open. Now I have a job planting mangroves in Tuvalu, and you can’t post a goldfish.\n\nSo he is yours to look after, and so are the boxes. Use anything you like. Nan hated things sitting in cupboards.',
  re:[{t:'He’s happy here',back:'You wrote that he’s happy. I read that line a few times.'},{t:'Tell me about Nan',back:'You asked about Nan. She kept buttons in the biscuit tin, and never any biscuits, because we always got there first.'}]},
 {k:'tier2',title:'The good cups',art:'island',text:'I’ve arrived. From the plane the island looks like a green ribbon somebody dropped on the sea. You can stand in the middle and hear the waves on both sides.\n\nBox four is the good teacups. We were never allowed to use them. She was saving them for something special, and I don’t think she ever decided what.\n\nI think it’s time somebody did.',
  re:[{t:'We’ll open a café',back:'A café, in the good cups. She’d have been scandalised, and then she’d have asked for the window table.'},{t:'Are you lonely there?',back:'You asked if I was lonely. I was, until someone started leaving breadfruit on my step. Nobody will admit to it.'}]},
 {k:'tier3',title:'High tide',art:'tide',text:'At the biggest tides the sea doesn’t come over the beach here. It comes up through the ground. People lift the chairs, put the kettle somewhere high, and wait.\n\nWhile I was waiting I found a seed in my coat pocket. It’s from Nan’s orange tree. The tree went with the garden, and nothing like it will grow on this island.\n\nSo I’ve posted it to you. I know how it sounds, planting an orange tree at the bottom of the sea. Did it arrive?',
  re:[{t:'It’s already growing',back:'You said it was already growing, and I told absolutely everyone.'},{t:'What was her garden like?',back:'You asked about the garden. It was mostly weeds, and she knew all their names.'}]},
 {k:'citrus',title:'One of Nan’s oranges',art:'orange',text:'I read your note standing up, then sat down, then read it again. One of Nan’s oranges. And it giggles.\n\nShe used to slip one into my pocket every time I left, so I’d have something from home on the way. That must be how the seed got there.\n\nI’d been carrying it for a year. She was still looking after me and I hadn’t even checked my pockets.',
  re:[{t:'Citrus says hello',back:'I said hello back to Citrus, out loud, on the beach. The crabs were very polite about it.'},{t:'Come and meet them',back:'You said I should come and meet them. I looked up the flights. Only looked.'}]},
 {k:'tier4',title:'After the storm',art:'storm',text:'A storm came through on Tuesday. The whole village slept in the school, and somebody brought a guitar.\n\nIn the morning half our mangroves were still standing. I wanted to cry, but the oldest lady here counted them twice and said, “Good. Half is how you start.”\n\nBox nine should have the music box. Nan wound it when the weather was bad. Would you wind it for me?',
  re:[{t:'It’s playing now',back:'You said it was playing. I hummed it all day, and by evening the children were humming it too.'},{t:'Half is how you start',back:'You wrote her words back to me. They’re on the wall of the nursery now, above the seedlings.'}]},
 {k:'tier5',title:'Crabs',art:'crabs',text:'The mangroves have crabs. Nobody put them there. That’s how you know a place has decided to stay.\n\nThe last box is only small. It’s Grandad’s pocket watch. It stopped the week he did, and Nan never had it mended. She said it was right twice a day, which was more than he managed.\n\nIf you can get it going again, I think I’d like that. I think I’m ready for things to be going again.',
  re:[{t:'It’s ticking',back:'It’s ticking. You wrote two words and I had to go for a walk.'},{t:'So are you',back:'“So are you,” you said. I suppose I am.'}]},
 {k:'castle',title:'Coming home',art:'home',text:'I’ve booked the flight. I land on a Sunday.\n\nI used to think I left because of the job. I left because I couldn’t unpack those boxes. You unpacked every one, and you put somebody inside.\n\nLeave the jetty light on. I’m bringing breadfruit, the drawing from the school wall, and an orange in my pocket.',
  re:[{t:'The light’s on',back:''}]}];
export const GOALS=[
 {k:'eat',n:3,t:'Drop in some food for Puffy',r:15,p:'ic_tin'},{k:'pet',n:1,t:'Stroke Puffy to say hello',r:15,p:'ic_heart'},{k:'pop',n:3,t:'Pop Puffy’s pearl bubbles',r:35,p:'gold'},
 {k:'build:shell_cottage',n:1,t:'Build a shell cottage',r:30},{k:'fish',n:1,t:'Invite a neighbour to move in',r:30,p:'tetra'},{k:'build:kelp_bed',n:1,t:'Plant a sardine-tin garden',r:30},
 {k:'scrub',n:1,t:'Rub away the green fluff',r:35,p:'ic_sponge'},{k:'build:oyster',n:1,t:'Settle a pearl oyster',r:45},{k:'tier',n:2,t:'Move into the Little Lagoon',r:40,abs:1,p:'hat_straw'},
 {k:'letter',n:1,t:'Read Belle’s letter',r:30,p:'ic_letter'},{k:'build:teacup_cafe',n:1,t:'Open a café in the good cups',r:50},{k:'visit',n:1,t:'Wait for the café’s first customer',r:40,p:'clown'},{k:'trick',n:1,t:'Teach Puffy to loop the loop',r:40,p:'gold'},
 {k:'wish',n:1,t:'Do a neighbour a favour',r:50,p:'clown'},{k:'paint',n:1,t:'Paint a home a colour you love',r:40,p:'shell_cottage'},{k:'worker',n:1,t:'Hire a helper',r:60,p:'worker_shrimp'},{k:'tier',n:3,t:'Grow into the Reef Village',r:80,abs:1,p:'hat_flowers'},
 {k:'tend',n:2,t:'Give the seed what it asks for',r:80,p:'tree_0'},{k:'build:carousel',n:1,t:'Set the carousel spinning',r:120},{k:'citrus',n:1,t:'See what the tree is growing',r:200,abs:1,p:'tree_2'},
 {k:'photo',n:1,t:'Take a photo of Puffy and Citrus',r:120,p:'ic_camera'},{k:'build:teapot_house',n:1,t:'Raise a teapot townhouse',r:120},{k:'build:bath_house',n:1,t:'Run a bath for the neighbours',r:150},{k:'look',n:1,t:'Give the sea floor a new look',r:150,p:'spiral_shell'},{k:'tier',n:4,t:'Grow into the Sunken Town',r:300,abs:1,p:'hat_top'},
 {k:'build:music_box',n:1,t:'Wind up the music box for Belle',r:300},{k:'build:bakery',n:1,t:'Fire up the toaster bakery',r:350},{k:'wish',n:6,t:'Grant 6 wishes around town',r:400,p:'angel',abs:2},{k:'build:library',n:1,t:'Open the storybook library',r:450},{k:'tier',n:5,t:'Found Puffopolis',r:800,abs:1,p:'hat_crown'},
 {k:'build:clock_tower',n:1,t:'Get Grandad’s watch going again',r:900},{k:'build:castle',n:1,t:'Build a sandcastle that stays',r:1500}];


export const goalId=g=>g.id||g.k+g.n;
for(const {after,...g} of EXTRA) GOALS.splice(GOALS.findIndex(q=>goalId(q)===after)+1,0,g);
// Ads and the club, in one place. Everything here is optional help: no quest, building or story needs it.
export const BOOSTS={perDay:4,clubPerDay:8,gap:180,wind:600,minTier:3};
for(const p of PACKS){ PLACES[p.place.k]=p.place; TIERS.push(...p.tiers.map(t=>({...t,place:p.place.k}))); Object.assign(BUILD,p.build); Object.assign(FISH,p.fish); Object.assign(HATS,p.hats); Object.assign(SKINS,p.skins); Object.assign(LOOKS.sand,p.looks.sand); Object.assign(LOOKS.water,p.looks.water); Object.assign(TREASURES,p.treasures); Object.assign(MOMENTS,p.moments); Object.assign(STORIES,p.stories); for(const k in p.guests) GUESTS[k]={...p.guests[k],place:p.place.k}; LETTERS.push(...p.letters); GOALS.push(...p.goals); }
GUESTS.mouse.place='table'; for(const t of TIERS) if(t) t.place??='table'; Object.assign(BUILD,CURIOS); Object.assign(HATS,STALL_HATS);
for(const k in STORY_SKINS) SKINS[k]={...STORY_SKINS[k],cost:-1,friend:Object.values(STORIES).find(q=>q.skin===k).name}; for(const k in STALL_SKINS) SKINS[k]={...STALL_SKINS[k],cost:-1,stall:1};
