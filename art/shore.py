"""Chapter pack: the seaside. Everything came out of hut number eleven."""
import sys,os; sys.path.insert(0,os.path.dirname(__file__))
from kit import *
reset(); random.seed(33); np.random.seed(33); OBS=[]
def add(n,p,**k): k.setdefault('dist',.8); OBS.append(done(n,p,**k)); return OBS[-1]
WH='#fffaf0'; PK='#ff8fa3'; AQ='#3fb6c4'; YE='#ffcf3a'
def prism(w,d,z0,z1,over=.06,ov2=.08):
    W=w/2+over; D=d/2+ov2; return make([(-W,-D,z0),(W,-D,z0),(W,D,z0),(-W,D,z0),(0,-D,z1),(0,D,z1)],[(0,1,4),(3,5,2),(0,4,5,3),(1,2,5,4),(0,3,2,1)])
# ---- Beach hut (1x1)
h=[P(box(.92,.92,.05,(0,0,.11),.012),'#e8c48c',.7)]+[P(box(.07,.07,.12,(x,y,.05),.012),'#b98a5a',.8) for x in(-.36,.36) for y in(-.36,.36)]
h+=boards(.74,.66,.56,7,WH,AQ,(0,.06,.13))
h+=[P(xf(prism(.74,.66,.69,1.02,0,-.01),(0,.06,0)),AQ,.6)]
for s in(-1,1): h.append(P(xf(box(.60,.86,.045,(0,0,0),.012),(s*.225,.04,.875),(0,s*.72,0)),RED,.55)); h.append(P(xf(box(.56,.035,.07,(0,0,0),.01),(s*.225,-.395,.845),(0,s*.72,0)),WH,.5))
h+=door(0,-.285,.24,.28,YE,.13)+[P(box(.16,.02,.10,(0,-.29,.70),.012),WH,.5)]+[P(box(.018,.012,.06,(x,-.305,.70),.002),BLU,.5) for x in(-.022,.022)]
h+=[P(box(.30,.14,.05,(0,-.52,.04),.012),'#e8c48c',.7),P(xf(ball(1,(0,0,0),(.05,.025,.16),14,10),(.30,-.36,.30),(.12,0,.1)),PK,.35),P(ball(.055,(-.34,-.42,.19),nu=14,nv=10),pie(RED,WH,6),.35)]
add('beach_hut',h)
# ---- Ice-cream kiosk (2x2)
def waffle(q): a=np.arctan2(q[:,1],q[:,0]); w=np.maximum(np.sin(a*9+q[:,2]*15),np.sin(a*9-q[:,2]*15)); return mixc(C('#e8a552'),C('#b9702a'),(w>.80)*1.)
cone=lathe([(.30,.10),(.36,.12),(.74,1.02),(.80,1.06),(.80,1.16),(.72,1.18)],96,70,False); mod(cone,'SOLIDIFY',thickness=.03); i_=[P(cone,waffle,.75),P(lathe([(0,0),(.62,0),(.66,.04),(.62,.10),(0,.12)],56,16),WH,.5)]
def swirl(cx,cy,z,r,c1,c2,seed):
    return P(jitter(lathe([(r*.86,0),(r*1.05,.05),(r*1.04,.16),(r*.92,.36*r/.5),(r*.62,.62*r/.5),(r*.2,.80*r/.5),(0,.82*r/.5)],56,34,ripple=lambda a,v:1+.05*np.sin(a*7+v*9)*np.sin(v*pi)),.02,4,seed),lambda q:mixc(C(c1),C(c2),.5+.5*nz(q,5)),.4)
for cx,cy,z,r,c1,c2 in((-.36,-.06,1.12,.42,PK,'#ffd3da'),(.36,-.06,1.12,.42,'#fff0c0','#fffaf0'),(0,.16,1.46,.44,'#8fe0c0','#d8ffe9')): i_.append(xf(swirl(0,0,0,r,c1,c2,cx*9),(cx,cy,z)))
i_+=[P(ball(.10,(.02,.12,2.20),nu=24,nv=16),RED,.12),P(tube([(.02,.12,2.28),(.06,.12,2.42),(.16,.10,2.48)],.012,6,14),'#4a7a3a',.6),P(xf(lathe([(0,0),(.05,0),(.05,.62),(0,.62)],16,10,False),(.44,.24,1.62),(0,.38,0)),stripes('#b9702a','#e8b070',16,2),.7)]
R=random.Random(5)
for k in range(46):
    a=R.random()*tau; rr=.40*R.random()**.5; sx=R.choice((-.36,.36)); zz=1.12+.62*math.sqrt(max(0,1-(rr/.44)**2)); i_.append(P(xf(tube([(-.03,0,0),(.03,0,0)],.011,6,2),(sx+rr*math.cos(a),-.06+rr*math.sin(a),zz),(0,.3,R.random()*3)),(RED,YE,AQ,BLU)[k%4],.4))
i_+=door(0,-.47,.23,.30,AQ,.12)
hatch=[P(box(.52,.05,.24,(0,0,.12),.015),'#ffdf8a',.3,0,.55),P(box(.64,.18,.04,(0,-.06,-.01),.012),WH,.5)]; move(hatch,(0,-.60,.70)); i_+=hatch
aw=grid(lambda u,v:(-.44+.88*u,-.62-.32*v,1.03-.14*v**1.3-.014*np.abs(np.sin(u*pi*7))*smooth(.8,1,v)),84,10); mod(aw,'SOLIDIFY',thickness=.016); i_.append(P(aw,stripes(PK,WH,7.95,0,0),.6))
i_+=[stone(.70,-.66,.09,3),stone(-.74,-.60,.12,5)]; add('ice_cream',i_)
# ---- Helter-skelter (2x2)
def tw(q): return mixc(C(RED),C(YE),(np.floor(np.arctan2(q[:,1],q[:,0])/tau*10+q[:,2]*1.6)%2==0)*1.)
s=[P(lathe([(0,0),(.84,0),(.88,.04),(.84,.12),(0,.13)],64,16),WH,.5),P(lathe([(.46,.12),(.44,.40),(.33,1.62),(.32,1.70)],90,90,False),tw,.45),P(lathe([(.32,1.68),(.46,1.70),(.46,1.76),(0,1.77)],48,12,False),WH,.5)]
for k in range(8): a=k/8*tau; s.append(P(tube([(.41*math.cos(a),.41*math.sin(a),1.76),(.41*math.cos(a),.41*math.sin(a),2.06)],.02,8,3),WH,.5))
s+=[P(lathe([(.52,2.04),(.50,2.08),(.26,2.34),(.05,2.62),(0,2.64)],72,36),pie(BLU,WH,10),.5),P(ball(.05,(0,0,2.68),nu=16,nv=12),BR,.2,1),P(tube([(0,0,2.68),(0,0,3.00)],.012,6,4),BR,.3,1)]
def slide(u,v):
    a=u*tau*2.25+pi*.55; R=.56+.20*u; w=(v-.5)*2; r=R+.13*w; zz=1.66*(1-u)**1.0+.12+.10*w**2*1.0+.06*smooth(.9,1,u); return r*np.cos(a),r*np.sin(a),zz
sl=grid(slide,150,8); mod(sl,'SOLIDIFY',thickness=.022); s.append(P(sl,lambda q:mixc(C(AQ),C('#a8eef0'),.4),.18))
for k in range(9):
    u=(k+.4)/9.6; a=u*tau*2.25+pi*.55; R=.56+.20*u; zz=1.66*(1-u)+.10
    if zz>.25: s.append(P(tube([(.40*math.cos(a),.40*math.sin(a),zz-.10),(R*math.cos(a),R*math.sin(a),zz)],.016,6,4),WH,.5))
s+=door(0,-.445,.22,.28,BLU,.12)+[P(box(.40,.30,.03,(-.55,-.62,.14),.01,(0,0,.4)),PK,.8)]
for k in range(12): a=k/12*tau; s.append(P(ball(.026,(.86*math.cos(a),.86*math.sin(a),.09),nu=10,nv=8),'#fff0b0',.25,0,.5))
add('helter',s)
o=add('helter_flag',[P(mod(grid(lambda u,v:(.02+.36*u,.03*np.sin(u*7),(v-.5)*.20*(1-u*.85)),16,5),'SOLIDIFY',thickness=.01),RED,.7)],ground=False,ao=0); o.location=(0,0,2.90)
# ---- Puppet theatre (2x2)
t=[P(box(1.24,.84,.10,(0,.10,.05),.02),'#c98f52',.7),*boards(1.12,.70,.74,11,WH,RED,(0,.12,.10),.75),P(box(1.24,.24,.05,(0,-.27,.86),.015),BR,.35,.6)]
for x in(-.52,.52): t+=boards(.15,.70,.66,3,WH,RED,(x,.12,.88),.75)
t+=[P(box(1.0,.04,.66,(0,.44,1.21),.01),lambda q:mixc(C('#2a62c8'),C('#9fe0f0'),smooth(1.5,.95,q[:,2])),.8),P(ball(1,(.24,.41,1.36),(.10,.02,.10),20,12),YE,.6,0,.3),P(ball(1,(-.18,.40,.98),(.34,.02,.13),24,10),'#4fae7a',.8)]
arch=lambda u,v:((u-.5)*1.28,-.27-.0*v,1.50+.44*np.sqrt(np.maximum(0,1-(u*2-1)**2))*v+.16*v)
a_=grid(lambda u,v:((u-.5)*1.28,-.24+0*u,1.44+v*(.22+.42*np.sqrt(np.maximum(0,1-(u*2-1)**2)))),40,8); mod(a_,'SOLIDIFY',thickness=.05); t.append(P(a_,'#2456b8',.55)); t+=[P(tube([((u-.5)*1.28,-.27,1.44+.22+.42*math.sqrt(max(0,1-(u*2-1)**2))) for u in np.linspace(0,1,31)],.028,8,60),BR,.25,1)]
t+=[P(box(1.16,.72,.04,(0,.12,1.55),.01),'#a8202a',.8)]+[P(ball(.05,(x,-.29,1.76),(1,.5,1),12,8),'#ffe08a',.3,0,.5) for x in(-.28,0,.28)]
for sd in(-1,1): cu=grid(lambda u,v:(sd*(.46-.24*u*(1-.55*np.sin(v*pi)**2)),-.20+.025*np.sin(u*22),.90+.60*v),30,14); mod(cu,'SOLIDIFY',thickness=.012); t.append(P(cu,'#c2283a',.85))
def pup(x,c1,c2,hat): return [P(lathe([(.10,0),(.085,.14),(.03,.22)],24,12),c1,.8),P(ball(.085,(0,0,.29),nu=20,nv=14),c2,.5),P(ball(.018,(-.03,-.078,.31),nu=8,nv=6),'#1a1016',.1),P(ball(.018,(.03,-.078,.31),nu=8,nv=6),'#1a1016',.1),P(lathe([(.09,.34),(.05,.42),(0,.50)],20,8,False),hat,.6),P(ball(.022,(0,0,.505),nu=8,nv=6),YE,.4)]
t+=move(pup(0,BLU,'#ff8a3a',RED),(-.17,.02,.92),(0,-.14,.2))+move(pup(0,'#4fae7a','#ffcf5a','#8a5be0'),(.17,.02,.92),(0,.14,-.2))
for k,(x,y) in enumerate(((-.52,-.66),(0,-.76),(.52,-.66))): t+=[P(xf(lathe([(0,0),(.12,0),(.13,.03),(.10,.12),(.13,.14),(0,.15)],24,16),(x,y,0)),(PK,YE,AQ)[k],.5)]
add('puppets',t)
# ---- Lighthouse (2x2, landmark) with a turning lamp
l=[P(jitter(lathe([(0,0),(.90,0),(.92,.10),(.78,.26),(.58,.34),(0,.36)],56,20),.06,3,4),grad('#7f8f94','#cfd6cc',0,.34),.85),P(lathe([(.52,.30),(.50,.42),(.40,1.30),(.34,2.24),(.36,2.30)],64,80),lambda q:mixc(C(WH),C(RED),(np.floor((q[:,2]-.30)/.40)%2==1)*1.),.45)]
l+=[P(lathe([(.34,2.28),(.52,2.32),(.52,2.38),(0,2.39)],56,14,False),BLU,.4),P(lathe([(0,2.38),(.24,2.38),(.24,2.44),(0,2.44)],32,8,False),WH,.5)]
for k in range(14): a=k/14*tau; l.append(P(tube([(.48*math.cos(a),.48*math.sin(a),2.38),(.48*math.cos(a),.48*math.sin(a),2.56)],.011,6,3),WH,.4))
l.append(P(tube([(.48*math.cos(a),.48*math.sin(a),2.56) for a in np.linspace(0,tau,41)],.014,8,64),WH,.4))
for k in range(8): a=k/8*tau; l.append(P(tube([(.26*math.cos(a),.26*math.sin(a),2.44),(.26*math.cos(a),.26*math.sin(a),2.86)],.016,6,3),BLU,.4))
l+=[P(lathe([(.34,2.84),(.33,2.90),(.20,3.06),(.05,3.16),(0,3.17)],48,24),RED,.35),P(ball(.055,(0,0,3.20),nu=16,nv=12),BR,.2,1)]
l+=door(0,-.50,.23,.30,BLU,.32)+ringpane(.435,1.10,.075,.25,.08)+ringpane(.385,1.75,.07,-.3,.08)+[P(box(.34,.26,.08,(0,-.72,.20),.02),'#cfd6cc',.8),P(box(.38,.24,.08,(0,-.86,.08),.02),'#cfd6cc',.8)]
l+=[P(xf(lathe([(.10,0),(.15,.02),(.15,.05),(.10,.06)],32,10),(.62,-.52,.40),(pi/2-.4,0,.5)),pie(RED,WH,8),.4)]+tuft(-.66,-.46,.2,6,3); add('lighthouse',l)
lp=[P(ball(.12,nu=24,nv=16),'#fff3c4',.1,0,1),P(xf(lathe([(.05,0),(.16,.12),(.17,.13),(.03,.0)],28,10,False),(0,0,0),(pi/2,0,0)),BR,.15,1)]
o=add('lighthouse_lamp',lp,ground=False,ao=0); o.location=(0,0,2.64)
# ---- Pier pavilion (3x3, landmark): a ballroom under a shell dome
v=[P(box(2.84,2.84,.10,(0,0,.30),.02,cuts=1),'#d9b07a',.7)]+[P(tube([(x,y,0),(x,y,.27)],.07,10,3),'#8a6a4a',.85) for x in(-1.25,0,1.25) for y in(-1.25,0,1.25)]
for k in range(14): v.append(P(box(2.84,.012,.012,(0,-1.32+k*.203,.352),0),'#a67c4e',.8))
v+=[P(lathe([(0,.35),(1.14,.35),(1.18,.40),(1.14,.46),(0,.46)],64,14),WH,.5)]
for k in range(12):
    a=(k+.5)/12*tau; x,y=1.02*math.cos(a),1.02*math.sin(a); v.append(P(xf(lathe([(.075,0),(.05,.06),(.045,.72),(.08,.80)],16,16),(x,y,.46)),WH,.45))
    if 3*pi/2-.30<a<3*pi/2+.30: continue
v+=[P(lathe([(1.10,1.24),(1.16,1.26),(1.18,1.36),(1.10,1.40),(0,1.41)],72,14,False),PK,.5),P(lathe([(.80,.46),(.80,1.26)],48,6,False),'#ffdf9a',.4,0,.40)]
def dome(u,v_): a=u*tau; e=v_*pi/2; r=1.08*np.cos(e)*(1+.045*np.cos(a*18)*np.cos(e)); return r*np.cos(a),r*np.sin(a),1.38+.92*np.sin(e)
v.append(P(grid(dome,216,30,cu=True),lambda q:mixc(C('#8fdcd8'),C('#f3fffb'),smooth(1.4,2.3,q[:,2])*.8+.2*np.cos(np.arctan2(q[:,1],q[:,0])*18)),.25))
v+=[P(lathe([(.20,2.24),(.24,2.28),(.20,2.34),(.18,2.58),(.24,2.60),(.05,2.84),(0,2.86)],40,30),PK,.4),P(ball(.10,(0,0,2.92),nu=24,nv=16),'#ffeaf4',.1),P(tube([(0,0,2.98),(0,0,3.24)],.014,6,4),BR,.25,1),P(ball(1,(.0,0,3.30),(.10,.03,.10),16,10),YE,.25,.6)]
v+=door(0,-.82,.34,.42,'#2456b8',.46)
for s_ in(-1,1):
    for yy in(-1.28,): v+=[P(tube([(s_*1.28,yy,.35),(s_*1.28,yy,1.02)],.026,8,4),BLU,.4),P(ball(.085,(s_*1.28,yy,1.08),nu=18,nv=12),'#fff0b0',.2,0,.9)]
    v+=[P(tube([(s_*1.36,yy,.35),(s_*1.36,yy,.62)],.018,6,3),WH,.5) for yy in np.linspace(-1.3,1.3,9)]+[P(tube([(s_*1.36,-1.36,.63),(s_*1.36,1.36,.63)],.024,8,4),WH,.5)]
v+=bunting([(1.14*math.cos(a),1.14*math.sin(a),1.24-.09*abs(math.sin(a*6))) for a in np.linspace(0,tau,73)],[RED,YE,AQ,WH],34,.10)
v+=[P(box(.70,.26,.10,(0,-1.52,.18),.02),'#d9b07a',.7),P(box(.70,.26,.10,(0,-1.66,.06),.02),'#d9b07a',.7)]; add('pavilion',v,dist=1.0,ao=.6)
# ---- decorations
w=[P(tube([(0,0,0),(0,0,.92)],.022,8,6),WH,.6)]+tuft(0,0,.14,5,3); add('pinwheel',w)
pw=[]
for k in range(6):
    b=mod(grid(lambda u,v:(u*.36,(-.02+.20*v*(1-abs(1)*u*.35)),-.10*np.sin(v*pi*.9)*(1-u*.2)),10,8),'SOLIDIFY',thickness=.008); P(b,(RED,YE,AQ)[k%3],.4); xf(b,(0,0,0),(pi/2,0,0)); xf(b,(0,0,0),(0,k/6*tau,0)); pw.append(b)
pw.append(P(ball(.045,(0,-.05,0),nu=16,nv=10),BR,.2,1)); o=add('pinwheel_spin',pw,ground=False,ao=.15); o.location=(0,-.05,.92)
d=[]
for x in(-.26,.26): d+=[P(tube([(x,-.36,0),(x,.34,.72)],.022,8,4),'#d9a866',.6),P(tube([(x*.9,.36,0),(x*.9,-.16,.44)],.020,8,4),'#d9a866',.6)]
d+=[P(tube([(-.28,-.34,.03),(.28,-.34,.03)],.018,8,4),'#d9a866',.6),P(tube([(-.28,.34,.72),(.28,.34,.72)],.020,8,4),'#d9a866',.6)]
sl_=grid(lambda u,v:((u-.5)*.46,-.34+.68*v,.05+.68*v-.24*np.sin(v*pi)),24,18); mod(sl_,'SOLIDIFY',thickness=.012); d.append(P(sl_,stripes(BLU,WH,17.4,0,.5),.85)); d.append(P(box(.34,.12,.07,(0,.27,.66),.03,(.8,0,0)),RED,.8)); add('deckchair',d)
sa=lambda q:mixc(C('#e2b06a'),C('#fbe0a8'),.5+.5*nz(q,14))
b=[P(xf(lathe([(0,0),(.17,0),(.13,.26),(.15,.27),(.15,.32),(0,.32)],20,12,False),(x,y,0)),sa,.95) for x,y in((-.18,.10),(.18,.10),(0,-.14))]+[P(xf(lathe([(.10,0),(0,.16)],16,6,False),(0,-.14,.32)),sa,.95)]
b+=[P(tube([(0,-.14,.44),(0,-.14,.66)],.008,6,3),CR,.7),P(make([(0,-.14,.66),(0,-.14,.54),(.14,-.14,.60)],[(0,1,2)]),RED,.7)]
bk=[P(lathe([(0,0),(.10,0),(.14,.22),(.155,.23),(.13,.225),(.09,.02),(0,.02)],28,20,False),BLU,.3),P(tube([(-.13,0,.21),(0,.10,.27),(.13,0,.21)],.010,6,14),CR,.4)]; b+=move(bk,(.34,-.26,.11),(0,1.35,.5))
add('bucket_castle',b)
export('shore.glb',OBS)
