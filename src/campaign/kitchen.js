// People, shop and post that start on the kitchen table and carry on everywhere.
export const PLACE={k:'table',name:'The kitchen table',first:1,room:'room',table:['#45210c','#85421c'],props:[['books',-1,-.55,.35,1.35],['mug',1,-.7,-.5,1.25],['food_tin',1,.35,.25,1.05],['plant',-1,-1.6,0,1.9]],scatter:[],look:{sand:'shore',water:'lagoon'},travel:['Home again.']};
// Each neighbour has something going on. Four favours, in order, and then you know them.
export const STORIES={
 tetra:{name:'Tess',who:'Tess the tetra',tier:2,skin:'tess',steps:[
  {t:'Hello. I practised that. I’m Tess. Could there be a lantern at night? Not for me. For everyone. But near me.',d:'Place a bulb lantern',do:'build:lantern',y:'It’s a very good light. I said hello to somebody under it.'},
  {t:'There are nine ways to hide behind coral. I would like a tenth.',d:'Place a fan coral',do:'build:coral_fan',y:'Ten! Nobody can find me. You can visit, though.'},
  {t:'Could Puffy show me that loop, slowly? I’ll watch from behind something.',d:'Ask Puffy for 2 tricks',do:'trick',n:2,y:'I did half of one. The top half.'},
  {t:'I’d like to be in a photo. At the edge. It’s all right if you can only see some of me.',d:'Take a photo',do:'photo',y:'That’s me! That’s my whole face! Everyone should have a copy.'}]},
 clown:{name:'Clem',who:'Clem the clownfish',tier:2,skin:'clem',steps:[
  {t:'Knock knock. You have to say it. Never mind. Could you feed Puffy? He laughs with his mouth full, and it makes my jokes look good.',d:'Feed Puffy 3 times',do:'eat',n:3,y:'He laughed so hard a flake came out. Career best.'},
  {t:'What do you call a fish with no eyes? Fsh. Nobody laughed. I think I need a bigger room.',d:'Upgrade a building',do:'up',y:'Same joke, bigger room. Someone coughed. It’s building.'},
  {t:'I had an anemone, at home. My brother has it now. I don’t go on about it.',d:'Place an anemone',do:'build:anemone',y:'It’s the same pink. How did you know it was the same pink?'},
  {t:'I’m doing my whole act tonight. Would Puffy go on first? Then nobody will notice my hands. I don’t have hands. That’s in the act.',d:'Ask Puffy for 3 tricks',do:'trick',n:3,y:'They laughed at the bit about my brother. I wasn’t joking in the bit about my brother. It helped.'}]},
 tang:{name:'Dot',who:'Dot the blue tang',tier:3,skin:'dot',steps:[
  {t:'Have we met? You have a kind finger. I’ll write that down so I know next time.',d:'Give Puffy a cuddle',do:'pet',y:'Kind finger. Yes. It’s here in my notes, twice.'},
  {t:'My house was blue. Or I’m blue. One of us should be a colour I can find.',d:'Paint a building',do:'paint',y:'Now I go home to the right one. The family next door will miss me.'},
  {t:'I keep getting lost near the sand. If there were a path, I could follow it until I was somewhere.',d:'Lay 3 button stepping stones',do:'build:button_path',n:3,y:'It goes somewhere! I’ve been there four times today.'},
  {t:'Somebody used to sing me to sleep. I’ve lost who. I haven’t lost the song. Citrus hums it, if you tap.',d:'Tap Citrus 3 times',do:'giggle',n:3,citrus:1,y:'That’s the one. It was my gran. I’ve written it down, but I think I’ll keep it this time.'}]},
 angel:{name:'Vivian',who:'Vivian the angelfish',tier:4,skin:'viv',steps:[
  {t:'Vivian. With a V, as in “very”. You may take my picture.',d:'Take a photo',do:'photo',y:'You caught my good side. They are both my good side.'},
  {t:'There’s a smudge on my dressing room. I’ve been waving at my own reflection for an hour, and it was a snail.',d:'Clean the glass',do:'scrub',n:2,y:'Much better. The snail was very gracious about it.'},
  {t:'Between us, I’ve never actually been on a stage. I’ve told everyone I have. It’s got out of hand. How does one make an entrance?',d:'Ask Puffy for 3 tricks',do:'trick',n:3,y:'Fins out. Chin up. Breathe. Do fish breathe? Never mind.'},
  {t:'Tonight, then. Could we have some lights? Not for the audience. So I can find my way off.',d:'Place 2 bulb lanterns',do:'build:lantern',n:2,y:'I forgot every word, so I told them the truth. They stood up. Well. They were already floating.'}]},
 jelly:{name:'Luna',who:'Luna the moon jelly',tier:4,skin:'luna',steps:[
  {t:'I came in with the tide. There isn’t a tide in here. I’m still working it out. Puffy said you’d help. Mostly he said “food”.',d:'Feed Puffy 3 times',do:'eat',n:3,y:'He explained everything. It was all food, but he meant it kindly.'},
  {t:'I can’t hold anything. I would like to look after something anyway.',d:'Plant 3 seagrass',do:'build:seagrass',n:3,y:'I drift past each morning and they wave. We have an understanding.'},
  {t:'When I glow, the little ones stop being afraid. Could you stay up with me and do the other corner?',d:'Place a bulb lantern',do:'build:lantern',y:'Both corners. Nobody woke up. That’s how you know it worked.'},
  {t:'I haven’t got a heart. Everyone’s too polite to mention it. What’s it like? Could you show me on Puffy?',d:'Give Puffy 2 cuddles',do:'pet',n:2,y:'Oh. It’s that. I think I’ve had one all along. It’s just spread out.'}]}};
export const STORY_SKINS={tess:{name:'Tess’s stripes',main:'#5a6fd8',belly:'#ff4a6a',fin:'#d8f6ff',spot:'#19d8ff',s:.6},clem:{name:'Clem’s stage suit',main:'#ff6a12',belly:'#fffaf0',fin:'#2a2030',spot:'#fffaf0',s:1},dot:{name:'Dot’s blue',main:'#1f55ff',belly:'#9fc4ff',fin:'#ffd21c',spot:'#0a0f38',s:.8},viv:{name:'Vivian’s gown',main:'#ffd98a',belly:'#fff8e8',fin:'#33284a',spot:'#33284a',s:.6},luna:{name:'Luna’s glow',main:'#b79aff',belly:'#ffe0f6',fin:'#ff9fd8',spark:1},gus:{name:'Gus’s Sunday tail',main:'#42c8d8',belly:'#fff0d0',fin:'#8a4be8',spot:'#ff8f5a',s:.5},percy:{name:'Percy’s spots',main:'#e8b84a',belly:'#fff8e4',fin:'#fff0c8',spot:'#8a5a2a',s:.9},marlow:{name:'Marlow’s sea',main:'#3f66d8',belly:'#fff4ec',fin:'#7fb0ff',spot:'#cfe8ff',s:.9}};
export const GUESTS={mouse:{name:'Biscuit the mouse',tier:4,at:'table',likes:'bakery',how:'Something on the kitchen table smells of toast. Somebody has noticed.',say:['Good evening. I’m not here. If anyone asks, the loaf was always that size.','I brought a friend, but he’s shy. He’s also a button.','For you. It’s a crumb, wrapped in a smaller crumb.']}};
// Barnaby's stall: a few things a day, in rotation. Everything comes round again.
const c=(name,fit,text)=>({name,size:1,tier:3,cost:0,stall:1,beauty:5,time:1,fit,text});
export const CURIOS={books:c('Stack of stories',.9,'Three good ones and a manual'),mug:c('Somebody’s mug',.8,'World’s okayest something'),tr_boat:c('Landlocked boat',.9,'Resting between adventures'),tr_dice:c('Very large die',.7,'It’s always your turn'),tr_key:c('Key to the city',1.1,'The city has no lock'),toy_ball:c('Beach ball',.75,'Already inflated. You’re welcome'),spiral_shell:c('Listening shell',.8,'It’s mostly the kettle'),plant:c('Potted jungle',1.1,'Waters itself, down here'),food_tin:c('Empty tin',.8,'Puffy checks it twice a day'),tr_ring:c('Moon gate',1.1,'Swim through and make a wish'),ic_camera:c('Old camera',.8,'Has seen some things')};
export const STALL_SKINS={rain:{name:'Rainy day',main:'#6f8fb8',belly:'#e8f2fa',fin:'#ffd23c',spot:'#4a6a94',s:.5},berry:{name:'Blackberry',main:'#5a2a78',belly:'#f6c8e8',fin:'#c04a9a',spot:'#8a4ab0',s:.6},panda:{name:'Panda moor',main:'#fbf6ee',belly:'#ffffff',fin:'#2a2830',spot:'#26242c',s:1},peach:{name:'Tinned peach',main:'#ffb07a',belly:'#fff2dc',fin:'#ff7f9a'}};
export const STALL_HATS={beret:{name:'Beret',stall:1,from:'For thinking in.'},party:{name:'Party hat',stall:1,from:'It’s always somebody’s birthday.'},wizard:{name:'Wizard hat',stall:1,from:'No refunds, no spells.'}};
// The toy boat goes out for real minutes and always comes back with something.
export const BOATS={
 sink:{name:'The far side of the sink',tier:3,mins:10,art:'sink',cards:['The tap drips every nine seconds. We timed it. It was a good holiday.','Met a rubber glove. It waved. We’re not sure it meant to.','There’s a whole other spoon in here. Bringing news of it home.']},
 hall:{name:'Down the hall',tier:4,mins:60,art:'hall',cards:['The carpet goes on for ever. We told it about you.','Found the place where the draught lives. Very polite. Always in a hurry.','There are eleven coats here, and none of them are going anywhere either.']},
 puddle:{name:'The big puddle',tier:6,mins:180,art:'puddle',cards:['The sky is in the puddle and so are we. Lovely views of both.','A sparrow had a bath next to us and sang the entire time. No towel.','It’s shrinking. We left while there was still a harbour.']},
 sea:{name:'All the way out',tier:9,mins:480,art:'sea',cards:['Nobody told us it goes up and down. Somebody should put up a sign.','A ship went past as big as a street. We said good morning. It said MMMMMM.','You can’t see the edge. We looked for it all day, and it was the best day.']}};
// Steps woven into the kitchen chapters. `after` is the id of the step they follow.
export const EXTRA=[
 {after:'paint1',k:'story:tetra',n:2,t:'Get to know Tess the tetra',r:70,p:'tetra'},
 {after:'worker1',k:'story:clown',n:2,t:'Get to know Clem the clownfish',r:90,p:'clown'},
 {after:'tier3',k:'stall',n:1,t:'See what Barnaby has brought',r:120,p:'merchant'},
 {after:'citrus1',k:'boat',n:1,t:'Send the toy boat on a trip',r:120,p:'tr_boat'},
 {after:'build:bath_house1',k:'story:tetra',n:4,t:'Help Tess be brave',r:200,p:'tetra'},
 {after:'look1',k:'upgrade',n:2,t:'Upgrade 2 buildings',r:220,p:'ic_bucket'},
 {after:'upgrade2',k:'story:clown',n:4,t:'See Clem’s whole act',r:260,p:'clown'},
 {after:'build:music_box1',k:'story:tang',n:2,t:'Help Dot remember',r:400,p:'tang'},
 {after:'build:bakery1',k:'guest',n:1,t:'See who the toast brings in',r:450,p:'guest_mouse'},
 {after:'build:library1',k:'fish:angel',n:1,t:'Invite an angelfish to the opening',r:450,p:'angel'},
 {after:'fish:angel1',k:'story:angel',n:2,t:'Find out Vivian’s secret',r:600,p:'angel'},
 {after:'story:angel2',k:'story:tang',n:4,t:'Find Dot’s lost song',r:700,p:'tang'},
 {after:'build:clock_tower1',k:'fish:jelly',n:1,t:'Welcome someone who glows',r:900,p:'jelly'},
 {after:'fish:jelly1',k:'story:angel',n:4,t:'Get Vivian on stage',r:1200,p:'angel'},
 {after:'story:angel4',k:'story:jelly',n:4,t:'Show Luna what a heart is',r:1500,p:'jelly'},
 {after:'build:castle1',k:'read:castle',n:1,t:'Read Belle’s last letter',r:2000,p:'ic_letter'}];
// The same neighbours, later on. Each step waits for the chapter it belongs to.
export const LATER={
 tetra:[{tier:6,t:'I waved at someone in the garden today. First. Before they waved. Could we put toadstools out, so people have somewhere to stop?',d:'Place 2 toadstools',do:'build:toadstool',n:2,y:'Three people stopped. I knew all their names by the end.'},{tier:10,t:'There’s a new one at the seaside who hides behind the pinwheels. I know every hiding place there is. I’d like to make one with two seats.',d:'Place 2 fan corals',do:'build:coral_fan',n:2,y:'They sat in the other seat. We didn’t say anything for an hour. It was perfect.'}],
 clown:[{tier:7,t:'My brother wrote. He says the anemone’s fine, and am I? I’ve started the reply nine times. Could Puffy do something funny while I think?',d:'Ask Puffy for 3 tricks',do:'trick',n:3,y:'I put, “I’m fine. I’ve got a goldfish.” Then I put four more pages.'},{tier:11,t:'He’s coming! My brother! On the boat! What do people do when someone comes? Is it food? It’s food, isn’t it.',d:'Feed Puffy 4 times',do:'eat',n:4,y:'He told the no-eyes joke before I could. Same timing and everything. I’ve never laughed so much.'}],
 tang:[{tier:7,t:'The garden smells of something I know. It’s on the tip of my fins. If there were a bit more seagrass, I think I’d have it.',d:'Plant 4 seagrass',do:'build:seagrass',n:4,y:'Rain! It was rain. I’d forgotten I liked it.'},{tier:10,t:'I’ve written everybody down in my book, so I don’t lose them. I haven’t got a picture for you. Could you stand near Puffy?',d:'Take a photo',do:'photo',y:'Page one. “Kind finger.” I didn’t need to look that up.'}],
 angel:[{tier:8,t:'I’ve been asked to teach. Me! Ines’s class of guppies. What if they find out I’m making it up?',d:'Ask Puffy to dance',do:'dance',y:'I told them I was making it up. They said, “So are we.” Best class I’ve ever taken.'},{tier:11,t:'One last show, on the pier. I shan’t need a spotlight. I’d like everyone in the front row, though, and for that we need a clean window.',d:'Clean the glass 2 times',do:'scrub',n:2,y:'I could see every face. I used to dread that bit.'}],
 jelly:[{tier:8,t:'The garden has a moon as well. I thought ours was the only one. Could we leave two lights on, so they can find each other?',d:'Place 2 bulb lanterns',do:'build:lantern',n:2,y:'It’s the same moon. Nobody told me. That’s much better than two.'},{tier:11,t:'I can hear the tide from the porch. The real one. It’s asking if I’m coming. What should I say? I think better near Puffy.',d:'Give Puffy 3 cuddles',do:'pet',n:3,y:'I told it, “Thank you, but I live here.” It said it would keep asking. That’s nice, isn’t it? To be asked.'}]};
for(const k in LATER) STORIES[k].steps.push(...LATER[k]);
