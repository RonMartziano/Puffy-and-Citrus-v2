"""Chapter pack: Barnaby and his stall, three new neighbours, guests, hats and treasures."""
import sys,os,ast; sys.path.insert(0,os.path.dirname(__file__))
from kit import *
# borrow the fish kit from characters.py without running it
src=open(os.path.join(os.path.dirname(__file__),'characters.py')).read()
exec(compile(ast.Module([n for n in ast.parse(src).body if (isinstance(n,ast.FunctionDef) and n.name in('body','fan','ffin','smile','eyes')) or (isinstance(n,ast.Assign) and getattr(n.targets[0],'id','')=='tail2')],[]),'fishkit','exec'))
reset(); random.seed(8); np.random.seed(8); OBS=[]
def add(n,p,**k): k.setdefault('dist',.5); OBS.append(done(n,p,**k)); return OBS[-1]
def dots(x,y,z,r=.028): return [P(ball(r,(x,s*y,z),nu=14,nv=10),'#1a1016',.08) for s in(-1,1)]+[P(ball(r*.32,(x+r*.75,s*y+s*r*.35,z+r*.5),nu=8,nv=6),'#ffffff',.1,0,.8) for s in(-1,1)]
# ---- Barnaby (faces +X like the fish): a turtle with a market stall on his shell
sh=lambda q:mixc(C('#3f7a4f'),C('#8fc06a'),np.clip(.5+.9*np.minimum(np.abs(np.sin(np.arctan2(q[:,1],q[:,0])*3)),np.abs(np.sin(q[:,2]*13)))-.35,0,1))
m=[P(ball(1,(0,0,.30),(.52,.42,.27),48,30),sh,.4),P(xf(lathe([(.40,.24),(.56,.23),(.58,.28),(.44,.33)],56,16),(0,0,0),(0,0,0),(1,.82,1)),'#e8c48c',.5),P(ball(1,(0,0,.20),(.46,.36,.10),32,14),'#f0dca0',.6)]
sk=grad('#7fb85a','#b9dd86',.1,.7)
m+=[P(tube([(.42,0,.26),(.56,0,.34),(.64,0,.50)],lambda t:.11-.02*t,16,14),sk,.5),P(ball(1,(.70,0,.60),(.17,.14,.14),30,20),sk,.5)]+dots(.79,.085,.65,.032)
sm=[P(tube([(.835-.10*y*y*8,y*1.0,.555+1.6*y*y) for y in np.linspace(-.07,.07,9)],.008,8,16),'#3a4a20',.4)]; m+=sm
m+=[P(ball(1,(.845,s*.0+s*.10,.565),(.012,.03,.018),12,8),'#ff8f7a',.6) for s in(-1,1)]
for x,y,a in((.30,.36,.5),(.30,-.36,-.5),(-.30,.33,2.6),(-.30,-.33,-2.6)): m.append(P(xf(ball(1,(0,0,0),(.19,.09,.05),18,12),(x,y,.08),(0,.15,a)),sk,.5))
m.append(P(ball(1,(-.56,0,.18),(.09,.03,.03),12,8),sk,.5))
# glasses on a string and a flat cap
m+=[P(xf(grid(lambda u,v:(.007*np.sin(v*tau),(.045+.007*np.cos(v*tau))*np.cos(u*tau),(.045+.007*np.cos(v*tau))*np.sin(u*tau)),24,8,True,True),(.825,s*.075,.65),(0,0,s*.6)),BR,.2,1) for s in(-1,1)]
m+=[P(ball(1,(.67,0,.715),(.155,.145,.055),26,14),'#8a4a3a',.85),P(ball(1,(.81,0,.695),(.085,.11,.018),20,10),'#8a4a3a',.85)]
# the stall
m+=[P(box(.56,.46,.05,(-.04,0,.60),.012),'#c98f52',.7),P(box(.10,.10,.10,(-.04,0,.55),.01),'#8a5a34',.7)]
for x in(-.28,.20):
    for y in(-.20,.20): m.append(P(tube([(x,y,.60),(x,y,1.10)],.014,8,3),'#e8c48c',.6))
aw=grid(lambda u,v:(-.37+.66*u,-.32+.64*v,1.25-.42*np.abs(v-.5)**1.15-.012*np.abs(np.sin(u*pi*6))*smooth(.38,.5,np.abs(v-.5))),72,24); mod(aw,'SOLIDIFY',thickness=.014); m.append(P(aw,stripes(RED,CR,9.09,0,.36),.7))
for k,(x,y,o) in enumerate(((-.18,-.14,0),(.02,-.14,1),(.13,.10,2),(-.12,.12,3),(-.24,0,1),(.0,.0,2))):
    if o==0: m+=[P(xf(lathe([(0,0),(.05,0),(.055,.02),(.055,.10),(.035,.13),(0,.13)],18,14),(x,y,.625)),'#7fe0d8',.1,0,.25),P(xf(lathe([(0,.13),(.04,.13),(.04,.155),(0,.16)],14,6,False),(x,y,.625)),RED,.4)]
    if o==1: m+=[P(ball(.055,(x,y,.68),nu=16,nv=12),('#ff8a12','#ff6f91')[k%2],.4),P(ball(.055,(x+.08,y+.05,.68),nu=16,nv=12),'#ff8a12',.4)]
    if o==2: m+=[P(xf(box(.10,.07,.09,(0,0,.045),.01),(x,y,.625),(0,0,k)),(BLU,'#8a5be0')[k%2],.5),P(xf(box(.104,.02,.094,(0,0,.045),.004),(x,y,.625),(0,0,k)),'#ffd45a',.5)]
    if o==3: m+=[P(xf(lathe([(0,0),(.07,0),(.085,.05),(0,.05)],20,8,False),(x,y,.625)),'#c98f52',.8)]+[P(ball(.024,(x+.035*math.cos(i*1.3),y+.035*math.sin(i*1.3),.69),nu=10,nv=8),'#fff0f6',.12) for i in range(5)]
m+=[P(tube([(.24,-.26,1.06),(.24,-.26,.96)],.005,6,3),BR,.3,1),P(ball(.04,(.24,-.26,.92),(1,1,1.2),14,10),'#ffdf8a',.2,0,.9)]
m+=[P(tube([(-.36,.2,.62),(-.42,.24,.50)],.008,6,4),CR,.8),P(ball(.07,(-.43,.25,.44),(1,1,1.2),14,10),'#c2a06a',.9)]
add('merchant',m,ao=.55)
# ---- Fancy guppy
b=body([(.44,0,0,0),(.42,0,.055,.05),(.28,.0,.13,.10),(.05,0,.15,.10),(-.18,0,.10,.065),(-.36,0,.055,.03),(-.40,0,0,0)],56,60); s=smile(b,-.03,.028)
P(b,lambda q:mixc(mixc(C('#ffe9c4'),C('#42c8d8'),smooth(.15,-.25,q[:,0])),C('#7a4be0'),smooth(-.05,-.34,q[:,0])*(.5+.5*np.sin(q[:,0]*50+q[:,2]*30))),.25)
OBS.append(done('fish_guppy',[b,s]+eyes(.27,.082,.03,.055)+[ffin(lambda u:(-.37+0*u,0*u,(u-.5)*.09),-62,62,.52,'#7a4be0','#ff8f5a','#ffe26a',nu=44,nv=20,nr=5,rip=.03,lob=lambda u:.82+.10*np.abs(np.sin(u*pi*5))),ffin(lambda u:(-.02-.10*u,0*u,.14-.02*u),120,30,.30,'#ff8f5a','#ffe26a',nu=18,nv=12,nr=3,rip=.012),ffin(lambda u:(-.06-.1*u,0*u,-.12+.03*u),-80,-30,.14,'#42c8d8','#d8f8ff',nu=12,nv=8,nr=2,rip=.006)],ao=.2,ground=False,dist=.3))
# ---- Pufferfish: round, spotted, permanently surprised
b=ball(.36,(0,0,0),(1.08,1,.94),72,48); P(b,lambda q:mixc(mixc(C('#fff8e4'),C('#e8b84a'),smooth(-.10,.10,q[:,2])),C('#8a5a2a'),smooth(.02,.12,q[:,2])*np.array([1. if noise.voronoi(Vector(c)*9)[0][0]<.30 else 0. for c in q])*.8),.4); q_=[b]
for i in range(70):
    z=1-(i+.5)/70*2; r=math.sqrt(1-z*z); a=i*2.39996; d=np.array([r*math.cos(a)*1.08,r*math.sin(a),z*.94])
    if d[0]>.80 or (d[0]>.45 and abs(d[2])<.4): continue
    o=lathe([(.020,0),(0,.075)],8,3,False); xf(o,tuple(d*.352),tuple(Vector(d).to_track_quat('Z','Y').to_euler())); q_.append(P(o,'#fff0c8',.5))
q_+=eyes(.24,.235,.10,.092)+[P(ball(1,(.375,0,-.045),(.035,.055,.045),20,14),'#ff9a7a',.5),P(ball(1,(.402,0,-.045),(.012,.028,.022),14,10),'#5a1a14',.5)]+[P(ball(1,(.29,s_*.21,-.05),(.02,.045,.03),14,8),'#ff8f7a',.6) for s_ in(-1,1)]
q_+=[ffin(lambda u:(-.36+0*u,0*u,(u-.5)*.09),-42,42,.22,'#e8b84a','#fff0c8',nu=18,nv=10,nr=3,rip=.01),ffin(lambda u:(-.18-.10*u,0*u,.28-.05*u),110,40,.13,'#e8b84a','#fff0c8',nu=12,nv=8,nr=2,rip=.006)]+[ffin(lambda u:(.02-.04*u,s_*.34+0*u,.02-.10*u),20,-50,.20,'#e8b84a','#fff0c8',side=s_*.8,nu=14,nv=10,nr=2,rip=.008) for s_ in(-1,1)]
OBS.append(done('fish_puffer',q_,ao=.2,ground=False,dist=.3))
# ---- Baby ray
def ray(u,v):
    x=.42-.80*u; w=(.56*np.sin(pi*np.clip(u*.92+.05,0,1))**.75); a=v*tau; y=w*np.cos(a); t=.115*np.sin(pi*np.clip(u+.03,0,1))**.7*(1-np.abs(np.cos(a))**2.2*.94); return x-.16*np.abs(np.cos(a))**1.6*(1-u),y,t*np.sin(a)+.10*np.abs(np.cos(a))**2*np.sin(pi*u)
b=grid(ray,44,64,cv=True); P(b,lambda q:mixc(mixc(C('#fff4ec'),C('#4a6fd0'),smooth(-.02,.035,q[:,2]-.10*np.abs(q[:,1]/.56)**2)),C('#bfe0ff'),np.array([1. if noise.voronoi(Vector(c)*7)[0][0]<.22 else 0. for c in q])*smooth(.0,.05,q[:,2]-.10*np.abs(q[:,1]/.56)**2)),.3,0,0,lambda q:np.abs(q[:,1])*1.1)
r_=[b]+[P(ball(.045,(.27,s_*.12,.085),nu=16,nv=12),'#120a10',.08) for s_ in(-1,1)]+[P(ball(.014,(.302,s_*.13,.105),nu=8,nv=6),'#ffffff',.1,0,.8) for s_ in(-1,1)]+[P(ball(1,(.345,s_*.13,.03),(.015,.035,.018),12,8),'#ff8fa3',.6) for s_ in(-1,1)]+[P(tube([(-.36,0,0),(-.62,0,.03),(-.92,0,-.02)],lambda t:.026*(1-t*.8),8,20),'#4a6fd0',.4,0,0,lambda q:np.clip((-.3-q[:,0]),0,1)),P(tube([(.402-.4*y*y,y,.0+.9*y*y) for y in np.linspace(-.06,.06,9)],.007,8,12),'#2a2450',.4)]
OBS.append(done('fish_ray',r_,ao=.15,ground=False,dist=.3))
# ---- Guests, all facing +X
fur=grad('#a98468','#d9b898',0,.5)
g=[P(ball(1,(-.05,0,.20),(.22,.17,.20),32,22),fur,.9),P(ball(1,(.12,0,.38),(.15,.125,.12),28,20),fur,.9),P(ball(.028,(.275,0,.365),nu=12,nv=8),'#ff8fa3',.4)]+dots(.215,.075,.42,.024)
for s_ in(-1,1): g+=[P(xf(ball(1,(0,0,0),(.03,.085,.09),20,14),(.05,s_*.12,.50),(0,0,s_*.35)),fur,.9),P(xf(ball(1,(0,0,0),(.02,.06,.065),18,12),(.072,s_*.125,.50),(0,0,s_*.35)),'#ffb0b8',.8),P(tube([(.05,s_*.13,.24),(.17,s_*.10,.25),(.22,s_*.05,.27)],.026,8,8),fur,.9),P(ball(1,(.10,s_*.10,.03),(.09,.045,.03),14,8),'#ffb0b8',.7)]
g+=[P(tube([(-.24,0,.10),(-.42,.10,.05),(-.52,-.04,.10),(-.60,.05,.22)],lambda t:.018*(1-.6*t),8,24),'#ffb0b8',.6),P(xf(lathe([(0,0),(.11,0),(.115,.03),(.10,.045),(0,.05)],28,10),(.255,0,.22),(0,1.2,0)),'#d99a4a',.8)]
add('guest_mouse',g)
gr=grad('#4f9a3e','#a6d65a',0,.4)
g=[P(ball(1,(0,0,.17),(.25,.21,.17),36,22),lambda q:mixc(gr(q),C('#f4f0b8'),smooth(.05,.2,q[:,0])*smooth(.26,.12,q[:,2])),.25),P(tube([(.225-.6*y*y,y,.205+.7*y*y) for y in np.linspace(-.13,.13,13)],.010,8,20),'#2f5a24',.4)]
for s_ in(-1,1): g+=[P(ball(.070,(.12,s_*.11,.33),nu=20,nv=14),'#7fbf4a',.25),P(ball(.050,(.152,s_*.122,.345),nu=16,nv=12),'#fff6d0',.1),P(ball(1,(.192,s_*.132,.348),(.014,.028,.030),12,10),'#1a1016',.1),P(ball(1,(-.10,s_*.22,.10),(.17,.075,.095),20,14),gr,.3),P(ball(1,(.04,s_*.29,.02),(.12,.05,.02),14,8),'#8fcf52',.3),P(tube([(.12,s_*.15,.12),(.18,s_*.19,.04),(.24,s_*.19,.015)],.026,8,8),gr,.3)]
g+=[P(xf(lathe([(.085,0),(.075,.02),(.08,.06),(.07,.07)],24,8,False),(.0,0,.345),(0,-.12,0)),'#ffd45a',.2,1)]+[P(ball(.015,(.082*math.cos(a),.082*math.sin(a),.425),nu=8,nv=6),RED,.2) for a in np.linspace(0,tau,7)[:-1]]
add('guest_frog',g)
ye=grad('#ffc92a','#ffe98a',0,.5)
g=[P(ball(1,(-.03,0,.15),(.25,.18,.16),36,22),ye,.85),P(ball(.145,(.14,0,.38),nu=30,nv=20),ye,.85),P(ball(1,(.295,0,.355),(.075,.065,.022),18,10),'#ff8a2a',.4),P(ball(1,(.285,0,.335),(.055,.05,.016),16,8),'#e86f1a',.4),P(xf(ball(1,(0,0,0),(.09,.05,.05),14,10),(-.27,0,.23),(0,.7,0)),ye,.85)]+dots(.245,.075,.42,.024)+[P(xf(ball(1,(0,0,0),(.13,.03,.075),18,12),(-.05,s_*.175,.18),(0,.25,s_*.12)),'#ffbe1a',.85) for s_ in(-1,1)]+[P(tube([(.11,0,.51),(.09,.0,.57),(.05,.02,.60)],.010,6,6),'#ffc92a',.8)]
add('guest_duck',g,ground=False,ao=.3)
oc=grad('#e8557a','#ffb09a',.05,.6)
g=[P(ball(1,(0,0,.38),(.21,.20,.24),36,24),oc,.3)]+dots(.175,.085,.36,.034)+[P(tube([(.212-.5*y*y,y,.285+1.0*y*y) for y in np.linspace(-.05,.05,9)],.008,8,12),'#7a1a3a',.4)]
for i in range(8):
    a=i/8*tau+.39; g.append(P(tube([(.12*math.cos(a),.12*math.sin(a),.22),(.24*math.cos(a),.24*math.sin(a),.08),(.36*math.cos(a),.36*math.sin(a),.035),(.44*math.cos(a+.25),.44*math.sin(a+.25),.07),(.42*math.cos(a+.42),.42*math.sin(a+.42),.12)],lambda t:.065*(1-.78*t),12,26),oc,.3))
    for k in range(3): g.append(P(ball(.014,((.22+.06*k)*math.cos(a),(.22+.06*k)*math.sin(a),.085-.012*k+.045),nu=8,nv=6),'#ffd9d0',.4))
g+=[P(xf(lathe([(0,0),(.10,0),(.095,.03),(.12,.035),(.115,.075),(0,.085)],28,12),(-.01,0,.60),(0,.12,0)),'#fffaf0',.7),P(xf(lathe([(.098,0),(.102,.028)],28,4,False),(-.01,0,.602),(0,.12,0)),BLU,.6)]
add('guest_octopus',g)
sg=grad('#8a9ab0','#dfe8f0',.5,.0)
g=[P(tube([(-.52,0,.10),(-.25,0,.17),(.02,0,.22),(.18,0,.34),(.24,0,.46)],lambda t:.05+.15*math.sin(pi*min(1,t*.72+.12))**.9,24,30),sg,.35),P(ball(.155,(.27,0,.50),nu=30,nv=20),sg,.35),P(ball(1,(.39,0,.455),(.075,.085,.06),20,14),'#eef4fa',.5),P(ball(.026,(.452,0,.485),nu=12,nv=8),'#1a1016',.1)]+dots(.375,.09,.54,.034)
for s_ in(-1,1): g+=[P(xf(ball(1,(0,0,0),(.07,.16,.025),18,10),(.06,s_*.22,.08),(s_*-.45,0,s_*-.5)),sg,.4),P(xf(ball(1,(0,0,0),(.12,.05,.02),14,8),(-.60,s_*.06,.10),(0,0,s_*-.5)),sg,.4)]+[P(tube([(.43,s_*.05,.445),(.46,s_*.17,.45+.02*k)],.003,4,3),'#ffffff',.6) for k in(-1,0,1)]
g.append(P(ball(.105,(.40,0,.725),nu=24,nv=16),pie(RED,CR,6),.25)); add('guest_seal',g)
# ---- Treasures
def tr(n,p): OBS.append(done(n,p,ao=.4,dist=.3))
tr('tr_conker',[P(ball(1,(0,0,.17),(.18,.17,.16),32,22),lambda q:mixc(C('#5a2410'),C('#a3522a'),.5+.5*np.sin(q[:,0]*22+q[:,2]*14)*.7),.12),P(ball(1,(0,0,.31),(.09,.085,.03),18,10),'#e8d2a8',.7)]+[P(xf(lathe([(.0,0),(.022,0),(0,.08)],8,3,False),(.27+.07*math.cos(a),-.02+.07*math.sin(a),.05),(.6*math.cos(a),.6*math.sin(a),0)),'#8fbf4a',.6) for a in np.linspace(0,tau,7)[:-1]]+[P(ball(1,(.27,-.02,.05),(.10,.10,.05),18,10),'#7fae3a',.7)])
tr('tr_trowel',move([P(tube([(0,0,0),(0,0,.24)],lambda t:.035+.014*math.sin(t*pi*1.5),14,12),'#d9593c',.4),P(tube([(0,0,-.10),(0,0,0)],.014,10,4),'#c9d2d8',.25,1),P(mod(grid(lambda u,v:((v-.5)*.20*np.sin(pi*np.clip(u*.72+.28,0,1))**.6,.05*(v*2-1)**2,-.08-.30*u),18,12),'SOLIDIFY',thickness=.010),'#c9d2d8',.25,1)],(0,0,.42),(0,.35,0)))
tr('tr_ladybird',[P(ball(1,(0,0,.10),(.20,.17,.13),32,20),lambda q:mixc(C(RED),C('#1a1016'),(np.abs(q[:,1])<.010)*1.),.12),P(ball(1,(.18,0,.09),(.075,.09,.075),18,12),'#1a1016',.2)]+[P(ball(1,(x,s_*y,z),(.034,.034,.014),12,8),'#1a1016',.2) for x,y,z in((.06,.09,.195),(-.08,.08,.195),(-.02,.145,.13)) for s_ in(-1,1)]+[P(tube([(.23,s_*.03,.13),(.29,s_*.06,.20)],.006,6,5),BR,.3,1) for s_ in(-1,1)])
tr('tr_compass',[P(lathe([(0,0),(.22,0),(.24,.02),(.24,.06),(.215,.075),(.20,.06),(0,.06)],56,24),BR,.2,1),P(lathe([(0,.062),(.195,.062)],48,3,False),'#fffaf0',.4),P(make([(0,-.028,.075),(.17,0,.075),(0,.028,.075)],[(0,1,2)]),RED,.3),P(make([(0,-.028,.075),(-.17,0,.075),(0,.028,.075)],[(0,2,1)]),'#2a3550',.3),P(ball(.018,(0,0,.08),nu=10,nv=8),BR,.2,1),P(xf(grid(lambda u,v:((.05+.012*np.cos(v*tau))*np.cos(u*tau),.012*np.sin(v*tau),(.05+.012*np.cos(v*tau))*np.sin(u*tau)),24,8,True,True),(0,.29,.04),(pi/2,0,0)),BR,.2,1)]); xf(OBS[-1],(0,0,.23),(1.05,0,0))
tr('tr_anchor',[P(tube([(0,0,.06),(0,0,.46)],.026,10,5),'#3f5a86',.35,.5),P(tube([(-.13,0,.37),(.13,0,.37)],.022,10,4),'#3f5a86',.35,.5),P(tube([(-.20,0,.20),(-.15,0,.08),(0,0,.03),(.15,0,.08),(.20,0,.20)],.028,10,28),'#3f5a86',.35,.5),P(xf(grid(lambda u,v:((.045+.013*np.cos(v*tau))*np.cos(u*tau),.013*np.sin(v*tau),(.045+.013*np.cos(v*tau))*np.sin(u*tau)),24,8,True,True),(0,0,.51)),BR,.2,1),P(tube([(.02,-.03,.50),(.12,-.05,.40),(-.04,-.05,.28),(.10,-.05,.16)],.010,6,24),'#f0dcae',.9)])
tr('tr_dollar',[xf(P(lathe([(0,.0),(.20,.0),(.215,.015),(.18,.045),(0,.065)],56,24),lambda q:mixc(C('#fff6e8'),C('#d9b48a'),(np.hypot(q[:,0],q[:,1])<.15*np.abs(np.cos(np.arctan2(q[:,1],q[:,0])*2.5))**1.3)*(q[:,2]>.03)*.8),.8),(0,0,.22),(1.05,0,0))])
# ---- Hats (origin on Puffy's forehead, +Z up, +X forward)
def hat(n,p): OBS.append(done('hat_'+n,p,ground=False,ao=.35,dist=.25))
sc_=lambda q:mixc(C('#8a5a34'),C('#c98f5a'),.5+.5*np.sin(q[:,2]*120)*np.cos(np.arctan2(q[:,1],q[:,0])*14))
hat('acorn',[P(lathe([(.205,-.01),(.225,.02),(.20,.09),(.12,.16),(0,.185)],56,36),sc_,.8),P(tube([(0,0,.18),(.01,0,.25),(-.03,0,.29)],lambda t:.022+.006*t,10,8),'#7a4a2c',.8),leaf(.17,.06,'#d9782a','#ffc25a',(0,0,.18),2.4,.3)])
hat('daisy',flower(0,0,.0,.27,'#ffffff','#fff0c8',n=13,core='#ffc92a',wide=.52,layers=2)+[leaf(.24,.08,'#2f8f3e','#8ed25a',(-.05,0,-.02),a,.05) for a in(1.9,4.2)])
hat('bonnet',[P(mod(grid(lambda u,v:((.17+.17*v)*np.cos(u*tau)+.03*v,(.17+.17*v)*np.sin(u*tau),.02-.035*v+.018*np.sin(u*tau*12)*v),120,8,cu=True),'SOLIDIFY',thickness=.010),'#fff6ee',.8),P(lathe([(.18,.0),(.185,.09),(.14,.17),(0,.20)],48,24),lambda q:mixc(C('#ffb0c8'),C('#fff6ee'),((np.sin(np.arctan2(q[:,1],q[:,0])*12)>.55)&(np.sin(q[:,2]*110)>.2))*1.),.8),P(lathe([(.186,.015),(.197,.035),(.186,.06)],48,8),'#d8406a',.5)]+flower(.17,.10,.06,.075,'#ffd45a','#ff8a2a',.6,1.2))
hat('sailor',[P(lathe([(.155,-.01),(.165,.0),(.165,.06),(.155,.065)],48,10),BLU,.6),P(lathe([(.150,.05),(.19,.07),(.245,.12),(.235,.155),(.14,.17),(0,.175)],56,30),'#fffaf0',.7),P(ball(.032,(0,0,.18),nu=14,nv=10),RED,.7)]+[P(xf(mod(grid(lambda u,v:(-.02-.17*u,(v-.5)*.045,-.07*u+.012*np.sin(u*9)),12,3),'SOLIDIFY',thickness=.006),(-.155,s_*.03,.03),(0,0,s_*.3)),BLU,.6) for s_ in(-1,1)])
pc=[]
for k,cc in enumerate((RED,'#ffcf3a','#3fb6c4','#4fae7a','#8a5be0','#ff8a2a')): pc.append(P(mod(grid(lambda u,v:(.19*np.cos((k+u)/6*tau)*np.cos(v*pi/2),.19*np.sin((k+u)/6*tau)*np.cos(v*pi/2),.175*np.sin(v*pi/2)),10,14),'SOLIDIFY',thickness=.008),cc,.6))
hat('propeller',pc+[P(tube([(0,0,.17),(0,0,.25)],.012,8,3),BR,.25,1),P(ball(1,(.09,0,.25),(.09,.032,.010),16,8),'#ffcf3a',.3),P(ball(1,(-.09,0,.25),(.09,.032,.010),16,8),RED,.3),P(ball(.022,(0,0,.255),nu=12,nv=8),BR,.2,1)])
hat('captain',[P(lathe([(.165,-.01),(.172,.0),(.172,.065),(.165,.07)],48,10),'#16265e',.6),P(lathe([(.165,.06),(.20,.09),(.245,.14),(.225,.165),(0,.185)],56,26),'#fffaf0',.6),P(xf(ball(1,(0,0,0),(.12,.15,.014),26,10),(.14,0,.0),(0,.22,0)),'#16181f',.12),P(tube([(.176*math.cos(a),.176*math.sin(a),.02) for a in np.linspace(-1.2,1.2,17)],.010,8,24),BR,.2,1),P(ball(1,(.20,0,.095),(.018,.036,.036),16,10),BR,.2,1)])
hat('beret',[P(xf(lathe([(.14,.0),(.15,.01),(.24,.04),(.25,.07),(.18,.10),(0,.115)],56,28),(-.02,.03,0),(-.16,0,0)),'#c2283a',.9),P(tube([(-.02,.03,.11),(-.02,.02,.16)],.012,8,4),'#c2283a',.9)])
hat('party',[P(lathe([(.15,0),(.0,.36)],60,40,False),lambda q:np.stack([C(x) for x in('#3fb6c4','#ffcf3a','#ff6f91')])[(np.floor((np.arctan2(q[:,1],q[:,0])/tau+q[:,2]*3.2)*4).astype(int))%3],.5)]+[P(ball(.024,(.152*math.cos(a),.152*math.sin(a),.005),nu=10,nv=8),'#ffffff',.8) for a in np.linspace(0,tau,19)[:-1]]+[P(ball(.045,(0,0,.37),nu=16,nv=12),'#ff6f91',.9)])
hat('wizard',[P(lathe([(.15,.0),(.24,-.005),(.31,.005),(.30,.018),(.16,.025)],60,20),'#2a2f86',.7),P(tube([(0,0,.0),(0,0,.16),(-.02,0,.30),(-.10,0,.42)],lambda t:.16*(1-t)**.9+.006,36,30),lambda q:mixc(C('#2a2f86'),C('#6a4be0'),smooth(0,.4,q[:,2])),.7),P(lathe([(.152,.02),(.162,.03),(.152,.065)],48,8),BR,.25,1)]+[P(xf(ball(1,(0,0,0),(.022,.022,.008),6,4),(r_*math.cos(a),r_*math.sin(a),z_),(0,pi/2-.3,a)),'#ffe08a',.3,0,.6) for r_,a,z_ in((.125,.2,.10),(.105,1.4,.14),(.115,-1.0,.12),(.085,2.6,.19),(.08,-.3,.21),(.10,3.9,.15))])
export('friends.glb',OBS)
