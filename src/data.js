// Balance + content. Pure data so it can be simulated headlessly (see test/economy.mjs).
export const TIERS=[null,
 {name:'The Jar',round:true,hx:2,hz:2,gx:3.35,gz:3.35,h:5.0,cost:0,fish:0},
 {name:'The Little Tank',hx:4,hz:3,gx:4.6,gz:3.6,h:5.6,cost:160,fish:2},
 {name:'The Reef Village',hx:6,hz:4,gx:6.7,gz:4.7,h:7.0,cost:800,fish:5},
 {name:'The Sunken Town',hx:8,hz:5,gx:8.8,gz:5.8,h:8.4,cost:4000,fish:10,citrus:true},
 {name:'Puffopolis',hx:11,hz:7,gx:12,gz:8,h:10,cost:15000,fish:18}];
const b=(name,size,tier,cost,o)=>({name,size,tier,cost,...o});
export const BUILD={
 shell_cottage:b('Shell cottage',1,1,25,{home:2,income:3,every:18,time:4,text:'Home for 2 fish'}),
 kelp_bed:b('Sardine-tin garden',1,1,20,{food:1,time:4,text:'Grows food for Puffy'}),
 oyster:b('Pearl oyster',1,1,45,{income:7,every:22,time:6,parts:['oyster_pearl'],text:'Makes pearls'}),
 coral_tube:b('Trumpet coral',1,1,12,{beauty:2,time:1.5,text:'Keeps Puffy cheerful'}),
 seagrass:b('Seagrass',1,1,8,{beauty:1,time:1,text:'Keeps Puffy cheerful'}),
 lantern:b('Bulb lantern',1,2,38,{beauty:3,glow:1,time:4,text:'Glows after dark'}),
 filter:b('Thimble filter',1,2,70,{clean:1,time:8,text:'Slows algae'}),
 coral_fan:b('Fan coral',1,2,24,{beauty:3,time:1.5,text:'Keeps Puffy cheerful'}),
 marbles:b('Lost marbles',1,2,30,{beauty:3,time:1.5,text:'Keeps Puffy cheerful'}),
 teacup_cafe:b('Teacup café',2,2,130,{income:20,every:26,time:12,text:'Makes pearls'}),
 anemone:b('Anemone',1,3,34,{beauty:4,time:1.5,text:'Keeps Puffy cheerful'}),
 coral_brain:b('Brain coral',1,3,40,{beauty:4,time:1.5,text:'Keeps Puffy cheerful'}),
 button_path:b('Button stepping stone',1,3,6,{beauty:1,time:.5,text:'Pretty underfin'}),
 teapot_house:b('Teapot townhouse',2,3,240,{home:5,income:14,every:24,time:16,text:'Home for 5 fish'}),
 greenhouse:b('Bell-jar greenhouse',2,3,300,{food:3,grow:1,beauty:4,time:18,parts:['greenhouse_glass'],text:'Food, and a faster tree'}),
 music_box:b('Music box theatre',2,4,900,{income:75,every:34,beauty:10,time:24,parts:['music_box_spin'],text:'Makes many pearls'}),
 clock_tower:b('Pocket-watch tower',2,4,1700,{max:1,boost:.2,beauty:12,time:30,parts:['clock_hour','clock_minute'],text:'All earnings +20%'}),
 castle:b('The Sandcastle',3,5,10000,{max:1,home:12,income:260,every:40,beauty:30,time:45,text:'Home for 12, and a crown for the reef'})};
export const FISH={tetra:{name:'Neon tetra',tier:1,cost:15,scale:.50,text:'Swims in a glittering little shoal'},clown:{name:'Clownfish',tier:2,cost:45,scale:.56,text:'Thinks it is the funny one'},tang:{name:'Blue tang',tier:3,cost:120,scale:.68,text:'Forgets your name, never your kindness'},angel:{name:'Angelfish',tier:4,cost:320,scale:.72,text:'Very elegant. Knows it.'},jelly:{name:'Moon jelly',tier:4,cost:520,scale:.62,text:'Glows in the dark'}};
export const WORKERS={worker_shrimp:{name:'Pip the shrimp',job:'Scrubs the glass',tier:2,cost:180},worker_crab:{name:'Bolt the hermit crab',job:'Builds three times faster',tier:2,cost:240},worker_snail:{name:'Mabel the snail',job:'Tends the tree and gardens',tier:3,cost:420},worker_seahorse:{name:'Otto the seahorse',job:'Collects pearls for you',tier:4,cost:900}};
export const SKINS={gold:{name:'Goldfish',cost:0,main:'#ff6206',belly:'#ffd49a',fin:'#fff0d8'},calico:{name:'Calico',cost:180,main:'#ff7a1e',belly:'#fff2e2',fin:'#ffffff',spot:'#2c2a3a',s:1},koi:{name:'Koi',cost:320,main:'#fff6ec',belly:'#ffffff',fin:'#ffe1d8',spot:'#f0320f',s:1},moor:{name:'Black moor',cost:450,main:'#25202e',belly:'#5b4a52',fin:'#8d6a5a'},sakura:{name:'Cherry blossom',cost:600,main:'#ff86ac',belly:'#fff0f4',fin:'#ffd9ea',spot:'#ffffff',s:.8},citrus:{name:'Marmalade',cost:-1,main:'#ff9a00',belly:'#ffe76a',fin:'#8fd14a',how:'Grow Citrus to unlock'},mint:{name:'Sea glass',cost:1100,main:'#27b79a',belly:'#e2fff0',fin:'#b7f7ff'},nacre:{name:'Mother of pearl',cost:-1,main:'#e6d3f0',belly:'#ffffff',fin:'#c4eef0',spark:1,how:'Find all 10 lost treasures'},galaxy:{name:'Midnight sky',cost:3200,main:'#2a1f7a',belly:'#8a5be0',fin:'#ff9ae0',spot:'#143a9a',s:1,spark:1}};
export const TREE_WANTS={light:{say:'Sunlight, please',icon:'sun'},bubbles:{say:'Some warm bubbles',icon:'bubbles'},song:{say:'Sing to me',icon:'note'}};
export const PAINT=[{name:'Original'},{name:'Lagoon',hex:'#1f9bb0'},{name:'Honey',hex:'#ffb02e'},{name:'Lilac',hex:'#9a7bea'},{name:'Kelp',hex:'#5cb85a'},{name:'Blossom',hex:'#ff7fae'}];
// The colour each building is recognised by. Paint replaces that hue and leaves doors, brass and glass alone.
export const PAINTABLE={shell_cottage:'#ff7f63',teacup_cafe:'#8fd9c4',teapot_house:'#ff8f7f',music_box:'#a65f3c',clock_tower:'#2f9aa3',castle:'#ff7f6b'};
export const LOOKS={sand:{shore:{name:'Shore sand',a:'#d9b68e',b:'#eed5b1',cost:0},rose:{name:'Rose sand',a:'#d99a92',b:'#f3c8ba',cost:120},pearl:{name:'Moon sand',a:'#c9c3cf',b:'#f1ecec',cost:400},dark:{name:'Volcano sand',a:'#4b4654',b:'#6e6672',cost:900}},
 water:{lagoon:{name:'Lagoon water',a:'#48cfca',b:'#06688c',cost:0},fern:{name:'Fern water',a:'#93dc9c',b:'#17705c',cost:180},peach:{name:'Peach water',a:'#ffd3bd',b:'#7f6a92',cost:500},deep:{name:'Midsea water',a:'#4d9df0',b:'#0a2c80',cost:1200}}};
export const TREASURES={spiral_shell:{name:'Spiral shell',tier:1,text:'Hold it up and you hear a kitchen.'},tr_coin:{name:'Fish coin',tier:1,text:'Worth one fish, once.'},button_path:{name:'Coat button',tier:1,text:'Somewhere, a coat is cold.'},starfish:{name:'Starfish',tier:1,text:'Not lost. Just visiting.'},tr_key:{name:'Brass key',tier:2,text:'Opens something. Nobody remembers what.'},marbles:{name:'Marbles',tier:2,text:'Someone really has lost them.'},tr_dice:{name:'Lucky die',tier:2,text:'Always lands on wet.'},tr_spoon:{name:'Teaspoon',tier:3,text:'The café would like it back.'},tr_ring:{name:'Sea-glass ring',tier:3,text:'Someone said yes.'},tr_boat:{name:'Toy boat',tier:4,text:'It had one job.'}};
export const MOMENTS={cafe:{name:'First customer',pic:'teacup_cafe',how:'Open the café and wait for a visitor'},bedtime:{name:'Lights on',pic:'shell_cottage',how:'Watch a neighbour go home at night'},parade:{name:'Follow the leader',pic:'tetra',how:'Invite five neighbours and watch Puffy'},concert:{name:'Opening night',pic:'music_box',how:'Build the music box theatre'},snuggle:{name:'Two of a kind',pic:'m_citrus',how:'Find Puffy and Citrus asleep together'},photo:{name:'Say cheese',pic:'citrus',how:'Take a photo'}};
export const LETTERS=[
 {k:'start',title:'The jar',text:'Thank you for taking him in. His name is Puffy. He likes food, company, and being told he is doing well.\n\nThe jar is only to start with. Build him something out of whatever you find. I have always thought lost things make the best houses.'},
 {k:'tier2',title:'I have arrived',text:'I am in Tuvalu. From the plane it looks like someone dropped a green ribbon on the sea.\n\nThe children here asked what I left behind, so I told them about Puffy. They want to know if he has neighbours yet.'},
 {k:'tier3',title:'High tide',text:'At the highest tides the sea comes up through the ground here, not over the beach as you would think. People lift the chairs, wait, and put them back.\n\nWe are planting mangroves along the shore. I dropped one odd seed in the post for you. Did it arrive?'},
 {k:'citrus',title:'An orange!',text:'You grew an orange. Underwater. I read your note aloud and nobody believed me, so I drew it on the school wall.\n\nPlease tell Citrus there is a whole island cheering.'},
 {k:'tier4',title:'After the storm',text:'A storm came through on Tuesday. Everyone slept in the school, and somebody brought a guitar.\n\nIn the morning half the mangroves were still standing. We counted that as winning. Is there music where you are?'},
 {k:'tier5',title:'Crabs',text:'The mangroves have crabs now. That is how you know a place has decided to stay.\n\nI think about your city a lot. All those lost things, and someone home in every one of them. Small places are worth a great deal of looking after.'},
 {k:'castle',title:'Coming home',text:'I am coming to visit. Keep a chair by the tank for me.\n\nTell Puffy I always knew he would manage it. Tell Citrus I am bringing the drawing.'}];
export const GOALS=[
 {k:'eat',n:3,t:'Drop in some food for Puffy',r:15},{k:'pet',n:1,t:'Stroke Puffy to say hello',r:15},{k:'pop',n:3,t:'Pop Puffy’s pearl bubbles',r:35},
 {k:'build:shell_cottage',n:1,t:'Build a shell cottage',r:30},{k:'fish',n:1,t:'Invite a neighbour to move in',r:30},{k:'build:kelp_bed',n:1,t:'Plant a sardine-tin garden',r:30},
 {k:'scrub',n:1,t:'Scrub the glass until it shines',r:35},{k:'build:oyster',n:1,t:'Settle a pearl oyster',r:45},{k:'tier',n:2,t:'Move into the Little Tank',r:40,abs:1},
 {k:'letter',n:1,t:'Read Belle’s letter',r:30},{k:'build:teacup_cafe',n:1,t:'Open the teacup café',r:50},{k:'visit',n:1,t:'Wait for the café’s first customer',r:40},{k:'paint',n:1,t:'Paint a home a colour you love',r:40},
 {k:'worker',n:1,t:'Hire a helper',r:60},{k:'tier',n:3,t:'Grow into the Reef Village',r:80,abs:1},
 {k:'tend',n:3,t:'Give the strange seed what it asks for',r:80},{k:'build:teapot_house',n:1,t:'Raise a teapot townhouse',r:120},{k:'citrus',n:1,t:'Tend the tree until it fruits',r:200,abs:1},
 {k:'photo',n:1,t:'Take a photo of Puffy and Citrus',r:150},{k:'look',n:1,t:'Give the tank a new look',r:150},
 {k:'tier',n:4,t:'Grow into the Sunken Town',r:300,abs:1},{k:'build:music_box',n:1,t:'Wind up the music box theatre',r:300},{k:'build:clock_tower',n:1,t:'Raise the pocket-watch tower',r:400},{k:'tier',n:5,t:'Found Puffopolis',r:800,abs:1},{k:'build:castle',n:1,t:'Build the Sandcastle',r:1500}];
export const goalId=g=>g.k+g.n;
