"""Second wave: places neighbours visit, Puffy's outfits, a ball, and the objects used as buttons in the interface."""
import sys,os; sys.path.insert(0,os.path.dirname(__file__))
from lib import *
reset(); OBS=[]; BR='#e2a53c'; CR='#fff3dc'; RED='#e8432b'; BLU='#2456b8'
def add(n,p,**k): k.setdefault('dist',.8); OBS.append(done(n,p,**k)); return OBS[-1]
def flat(prof,seg=64,n=8,sm=False,loc=(0,0,0)): return xf(lathe(prof,seg,n,sm),loc,(pi/2,0,0))
def door(x,y,w,h,col,z=0,frame='#ffe3b0'):
    d=[P(xf(box(w+.08,.05,h,(0,0,h/2),.02),(x,y,z)),frame,.5),P(flat([(0,-.025),(w/2+.04,-.025),(w/2+.04,.025),(0,.025)],36,6,False,(x,y,z+h)),frame,.5)]
    d+=[P(box(w,.05,h,(x,y-.02,z+h/2),.015),col,.45),P(flat([(0,-.025),(w/2,-.025),(w/2,.025),(0,.025)],36,6,False,(x,y-.02,z+h)),col,.45),P(ball(.018,(x+w*.32,y-.055,z+h*.52),nu=12,nv=8),BR,.25,1)]
    return d
def pane(x,y,z,r,ang=0):
    q=[P(flat([(r*.98,-.03),(r*1.25,-.03),(r*1.25,.03),(r*.98,.03)],36,6),BR,.3,1),P(flat([(0,-.008),(r,-.008),(r,.008),(0,.008)],36,6),'#ffdf8a',.3,0,.55),P(box(.016,.022,r*2,(0,-.012,0),.003),BR,.3,1),P(box(r*2,.022,.016,(0,-.012,0),.003),BR,.3,1)]
    return [xf(o,(x,y,z),(0,0,ang)) for o in q]
def stone(x,y,s,seed): return P(jitter(ball(s,(x,y,s*.4),(1,.9,.65),18,12),s*.28,3/s*.3,seed),grad('#5d7f88','#9fc2c0',0,s),.8)
# ------------------------------------------------ Soap-dish bath house (2x2): a scallop soap dish on brass feet, duck tap, foam
b=[]
def dish(u,v):
    a=u*tau; rp=1+.045*np.cos(a*18)*smooth(.25,.8,v); r=.30+.50*np.sin(v*pi/2)**.8; return r*rp*np.cos(a)*1.0,r*rp*np.sin(a)*.82,.20+.44*v**1.7
d=grid(dish,144,24,cu=True); mod(d,'SOLIDIFY',thickness=.045); b.append(P(d,grad('#ff9fb4','#ffe1e4',.2,.62),.2))
b.append(P(xf(lathe([(0,.18),(.31,.18),(.33,.21),(.30,.24),(0,.24)],64,20),(0,0,0),(0,0,0),(1,.82,1)),'#ff9fb4',.2))
for i in range(4): a=i*pi/2+pi/4; b.append(P(tube([(.36*math.cos(a),.30*math.sin(a),.25),(.48*math.cos(a),.40*math.sin(a),.16),(.44*math.cos(a),.37*math.sin(a),.05)],lambda t:.042+.03*t*t,12,16),BR,.25,1))
b.append(P(xf(lathe([(0,.50),(.655,.50)],64,4,False),(0,0,0),(0,0,0),(1,.82,1)),'#7fe6e6',.06,0,.18))
R=random.Random(4)
for i in range(46):
    a=R.random()*tau; r=.62*R.random()**.45; s=.045+.075*R.random(); b.append(P(ball(s,(r*math.cos(a),r*.80*math.sin(a),.52+s*.25),nu=16,nv=10),'#fbffff',.12,0,.10))
b+=[P(tube([(0,.60,.05),(0,.66,.55),(0,.60,1.02),(0,.34,1.12),(0,.20,.96)],.05,16,44),BR,.22,1),P(flat([(.05,-.03),(.085,-.03),(.085,.03),(.05,.03)],24,6),BR,.22,1)]
xf(b[-1],(0,.20,.96),(pi/2,0,0))
for s,c in((-1,RED),(1,BLU)): b+=[P(tube([(0,.65,.70),(s*.17,.65,.72)],.024,10,8),BR,.25,1),P(ball(.055,(s*.19,.65,.72),nu=18,nv=12),c,.25)]
# striped towel on a matchstick rail
b+=[P(tube([(.72,-.40,0),(.72,-.40,.66)],.022,10,6),'#e8c48c',.7),P(tube([(.72,.02,0),(.72,.02,.66)],.022,10,6),'#e8c48c',.7),P(tube([(.72,-.44,.64),(.72,.06,.64)],.018,10,6),'#e8c48c',.7)]
tw=grid(lambda u,v:(.72+.035*np.cos(u*pi)*1.0+.012*np.sin(v*9),-.34+.30*v,.665-.46*np.abs(u*2-1)**1.0*1.0),36,18); b.append(P(tw,lambda c:mixc(C('#fff8ee'),C(BLU),(np.sin(c[:,2]*52)>.35)*1.),.9))
b+=[stone(-.70,-.55,.12,3),stone(-.56,-.68,.07,5),P(box(.20,.14,.08,(-.52,.62,.04),.03,(0,0,.3)),'#a8e6c3',.3)]
add('bath_house',b)
# ------------------------------------------------ Cotton-reel carousel (2x2), spinning top is a separate mesh
c=[P(lathe([(0,0),(.80,0),(.84,.03),(.80,.09),(.70,.12),(0,.12)],72,40),grad('#d99a5c','#f0c088',0,.12),.5)]
for i in range(16): a=i/16*tau; c.append(P(ball(.035,(.79*math.cos(a),.79*math.sin(a),.10),nu=12,nv=8),'#fff0b0' if i%2 else '#ff8a6a',.25,0,.5))
def thread(co):
    k=np.sin(co[:,2]*150)*.5+.5; return mixc(C('#c92f3a'),C('#ff6a5f'),k)
c+=[P(lathe([(.17,.12),(.27,.13),(.27,.18),(.17,.20)],48,16),'#f0c088',.5),P(lathe([(.165+.006*math.sin(i*2.2),.20+i*.0095) for i in range(66)],48,132),thread,.75),P(lathe([(.17,.82),(.27,.84),(.27,.89),(.15,.91)],48,16),'#f0c088',.5)]
c+=[stone(.80,-.72,.10,8),stone(-.82,-.66,.08,2)]
add('carousel',c)
t=[]; n=12
def canopy(u,v): a=u*tau; r=.06+.80*v; return r*np.cos(a),r*np.sin(a),1.46-.36*v**1.35+.018*np.cos(a*n)*v
def stripe(co): a=np.arctan2(co[:,1],co[:,0])/tau*n; return mixc(C(CR),C('#2f9ec4'),((np.floor(a+.5+.04)%2)==0)*1.)
cp=grid(canopy,144,22,cu=True); mod(cp,'SOLIDIFY',thickness=.022); t.append(P(cp,stripe,.55))
for i in range(n*2):
    a=(i+.5)/(n*2)*tau; t.append(P(xf(ball(1,(0,0,0),(.075,.018,.07),16,10),(.855*math.cos(a),.855*math.sin(a),1.085),(0,0,a+pi/2)),('#2f9ec4' if i%4<2 else CR),.55))
t+=[P(ball(.075,(0,0,1.52),nu=20,nv=14),BR,.2,1),P(tube([(0,0,1.44),(0,0,.92)],.03,12,4),BR,.25,1)]
SEATS=6
for i in range(SEATS):
    a=i/SEATS*tau; x,y=.60*math.cos(a),.60*math.sin(a); t.append(P(tube([(x,y,1.22),(x,y,.36)],.014,10,14),BR,.2,1))
    cup=lathe([(0,.0),(.07,.0),(.115,.05),(.145,.14),(.135,.14),(.105,.055),(0,.02)],36,30); xf(cup,(x,y,.30)); t.append(P(cup,('#ff8f9e','#ffd45a','#8fdcc0')[i%3],.18))
    t.append(P(xf(tube([(.13,0,.10),(.20,0,.09),(.19,0,.03),(.11,0,.04)],.014,10,18),(x,y,.30),(0,0,a+.6)),('#ff8f9e','#ffd45a','#8fdcc0')[i%3],.18))
add('carousel_spin',t,ground=False,ao=.5)
# ------------------------------------------------ Toaster bakery (2x2), toast is a separate mesh
k=[]; body=box(1.24,.74,.80,(0,0,.52),.20,cuts=2); k.append(P(body,grad('#8fd3cf','#c9f2e8',.1,.9),.16))
k+=[P(box(1.28,.78,.09,(0,0,.14),.035),'#fff6e6',.35),P(box(1.0,.46,.02,(0,0,.925),.008),'#dfe6ea',.15,1)]
for y in(-.14,.14): k.append(P(box(.92,.13,.02,(0,y,.936),.004),'#2a1a14',.8,0,.05))
for sx in(-1,1):
    for sy in(-1,1): k.append(P(lathe([(0,0),(.06,0),(.075,.05),(.05,.10),(0,.10)],20,14),'#3a3340',.5)); xf(k[-1],(sx*.50,sy*.27,0))
k+=door(-.02,-.38,.25,.30,RED,.12)
for x in(-.40,.38): k+=pane(x,-.385,.50,.10)
# awning over the door
aw=grid(lambda u,v:(-.62+1.24*u,-.36-.30*v,.80-.16*v**1.4-.015*np.abs(np.sin(u*pi*8))*smooth(.8,1,v)),96,12); mod(aw,'SOLIDIFY',thickness=.018); k.append(P(aw,lambda q:mixc(C(CR),C(RED),(np.floor((q[:,0]+.62)/.155)%2==0)*1.),.7))
k+=[P(box(.05,.07,.20,(.66,-.02,.60),.02),'#3a3340',.4),P(ball(.055,(.70,-.02,.70),(1,1.4,.8),18,12),RED,.25)]
def bun(x,y,z,s=.07): return [P(ball(s,(x,y,z),(1.15,.95,.72),20,14),grad('#f3c07a','#b9672a',z-.02,z+s*.6),.55)]+[P(ball(.007,(x+s*.5*math.cos(q),y+s*.4*math.sin(q),z+s*.60),nu=6,nv=4),CR,.6) for q in(0,2,4)]
k+=[P(box(.44,.20,.22,(.46,-.62,.11),.02),'#c98f52',.7),P(box(.48,.24,.035,(.46,-.62,.235),.012),'#e8c48c',.6)]
for x in(.32,.46,.60): k+=bun(x,-.62,.285)
k+=[stone(-.62,-.60,.10,6),P(lathe([(0,0),(.08,0),(.10,.12),(.09,.14),(0,.14)],24,14),BLU,.3)]; xf(k[-1],(-.36,-.60,0))
for i in range(7): a=i*2.4; k.append(P(ball(.045,(-.36+.05*math.cos(a),-.60+.05*math.sin(a),.17+.02*(i%3)),nu=12,nv=8),('#ff6f91','#ffd45a','#ffffff')[i%3],.6))
add('bakery',k)
def toast(y):
    pr=[(-.19,0),(-.20,.24),(-.25,.31),(-.23,.40),(-.13,.44),(0,.45),(.13,.44),(.23,.40),(.25,.31),(.20,.24),(.19,0)]; s=spline(pr); q=s(np.linspace(0,1,40)); v=[(p[0],y-.045,p[1]) for p in q]+[(p[0],y+.045,p[1]) for p in q]; m=len(q)
    f=[tuple(range(m-1,-1,-1)),tuple(range(m,2*m))]+[(i,(i+1)%m,(i+1)%m+m,i+m) for i in range(m)]; o=make(v,f); mod(o,'BEVEL',width=.02,segments=3,limit_method='ANGLE'); return o
T=[]
for y in(-.14,.14): T+=[P(toast(y),'#b9672a',.7),P(xf(toast(0),(0,y-.012,.035),(0,0,0),(.84,1.12,.86)),'#f3cf94',.8)]
add('bakery_toast',T,ground=False,ao=.2)
# ------------------------------------------------ Storybook library (2x2): an open book as the roof, a stack of books as walls
l=[]; z=0
for i,(w,dp,h,col,an) in enumerate(((1.36,1.06,.20,'#2f6f9f',.03),(1.24,.98,.17,'#d9593c',-.05),(1.18,.94,.22,'#2f9a68',.04),(1.10,.90,.16,'#e2a53c',-.03))):
    l+=[P(xf(box(w,dp,.028,(0,0,.014),.012),(0,0,z),(0,0,an)),col,.6),P(xf(box(w,dp,.028,(0,0,h-.014),.012),(0,0,z),(0,0,an)),col,.6),P(xf(box(.05,dp,h,(-w/2+.02,0,h/2),.022),(0,0,z),(0,0,an)),col,.6),P(xf(box(w-.10,dp-.07,h-.05,(.02,0,h/2),.006,cuts=1),(0,0,z),(0,0,an)),lambda q:mixc(C('#fff4da'),C('#d9c49a'),(np.sin(q[:,2]*420)*.5+.5)*.5),.9)]
    for s in(-1,1): l.append(P(xf(box(.056,.03,h*.92,(-w/2+.02,s*dp*.32,h/2),.008),(0,0,z),(0,0,an)),BR,.3,1))
    z+=h
l+=door(-.02,-.535,.27,.34,'#1f4f7a',.0)
for x,zz in((-.40,.50),(.40,.50)): l+=pane(x,-.50,zz,.095)
def leaf(sg,o):
    def g(u,v): x=u*.86; return sg*x,(v-.5)*1.16,z+.42-.36*u**1.15+.10*np.sin(u*pi)+o*.014*smooth(0,.3,u)
    return g
for sg in(-1,1):
    for o in range(3):
        m=grid(leaf(sg,o),24,16); mod(m,'SOLIDIFY',thickness=.012)
        def ink(q,sg=sg,o=o):
            ln=(np.sin(q[:,0]*62)>.45)*(np.abs(q[:,1])<.46)*(np.abs(q[:,0])>.12)*(np.abs(q[:,0])<.78)*(o==2); return mixc(C('#fff8e6'),C('#8aa0b8'),ln*.65)
        l.append(P(m,ink,.9))
    cv=grid(leaf(sg,-2.4),24,16); xf(cv,(0,0,-.02),(0,0,0),(1.05,1.06,1)); mod(cv,'SOLIDIFY',thickness=.03); l.append(P(cv,'#a8324a',.55))
l.append(P(tube([(.02,-.60,z+.44),(.03,-.66,z+.28),(.0,-.67,z+.05),(.04,-.66,z-.12)],.03,8,20,.2),RED,.6))
for y in(-1,1): l.append(P(box(.05,.03,z,(y*.52,-.46,z/2),.01),'#e8c48c',.7))
l+=[stone(.76,-.62,.11,9),stone(-.76,-.55,.08,1)]
# reading lamp made from a thimble
l+=[P(tube([(.70,-.36,0),(.70,-.36,.72),(.62,-.42,.92),(.50,-.52,.90)],.018,10,24),BR,.25,1),P(xf(lathe([(.02,.08),(.06,.075),(.10,-.05),(.088,-.05),(.05,.06)],28,20),(.48,-.54,.86),(.35,.2,0)),BR,.25,1),P(ball(.045,(.475,-.55,.825),nu=16,nv=10),'#fff0b0',.3,0,.9)]
add('library',l)
# ------------------------------------------------ outfits: origin sits on Puffy's forehead, +Z up, +X forward
h=[]; brim=lathe([(.10,.0),(.20,-.004),(.30,-.02),(.325,-.012),(.30,-.004),(.19,.016),(.16,.02)],64,30,ripple=lambda a,v:1+.018*np.sin(a*5)*v); weave=lambda q:mixc(C('#e8b95c'),C('#fbe0a0'),np.sin(np.hypot(q[:,0],q[:,1])*190+np.arctan2(q[:,1],q[:,0])*2)*.5+.5)
h+=[P(brim,weave,.85),P(lathe([(.172,.0),(.165,.09),(.13,.135),(0,.15)],56,30),lambda q:mixc(C('#e8b95c'),C('#fbe0a0'),np.sin(q[:,2]*210)*.5+.5),.85),P(lathe([(.170,.012),(.180,.03),(.170,.055)],56,12),RED,.5)]
add('hat_straw',h,ground=False,ao=.35,dist=.25)
f=[P(tube([(.215*math.cos(a),.215*math.sin(a),-.01+.02*math.sin(a*3)) for a in np.linspace(0,tau,25)],.026,10,72),'#2f8f4e',.7)]
def flower(x,y,zz,s,c1,c2,ang,tilt=.55):
    o=[]
    for i in range(5):
        pt=grid(lambda u,v:(.10*s+.9*s*u*1.0,(v-.5)*1.05*s*np.sin(pi*np.clip(u*.85+.12,0,1))**.7,.30*s*u**2+.10*s*np.cos((v-.5)*pi)),10,8); mod(pt,'SOLIDIFY',thickness=.012*s/.1*.5); P(pt,lambda q,s=s:mixc(C(c2),C(c1),smooth(.12*s,.62*s,np.hypot(q[:,0],q[:,1]))),.6); xf(pt,(0,0,0),(0,0,i/5*tau)); o.append(pt)
    o+=[P(tube([(0,0,0),(.05*s,0,.55*s),(.15*s,0,.75*s)],.07*s,8,8),'#ffd45a',.5)]
    for q in o: xf(q,(0,0,0),(0,tilt,0)); xf(q,(x,y,zz),(0,0,ang))
    return o
for i,(c1,c2) in enumerate((('#ff4f6d','#a8123a'),('#fff6ee','#ffc23a'),('#ffb02e','#e8432b'),('#fff6ee','#ff7fae'),('#ff4f6d','#a8123a'),('#ffb02e','#e8432b'),('#fff6ee','#ffc23a'),('#ff7fae','#c92f6a'),('#fff6ee','#ff7fae'))):
    a=i/9*tau; f+=flower(.215*math.cos(a),.215*math.sin(a),.012,.085 if i%2 else .10,c1,c2,a)
for i in range(14): a=(i+.5)/14*tau; lf=grid(lambda u,v:(u*.12,(v-.5)*.06*np.sin(pi*u),.03*np.sin(u*pi)),8,4); mod(lf,'SOLIDIFY',thickness=.006); f.append(P(xf(lf,(.22*math.cos(a),.22*math.sin(a),-.012),(0,.2,a)),'#46b35e',.6))
add('hat_flowers',f,ground=False,ao=.4,dist=.2,angle=50)
g=[P(lathe([(.13,.0),(.23,-.012),(.262,.012),(.25,.026),(.22,.008),(.145,.018)],64,30),'#1c1a2e',.35),P(lathe([(.145,.0),(.138,.12),(.152,.27),(.150,.285),(0,.288)],64,40),'#1c1a2e',.32),P(lathe([(.146,.014),(.156,.03),(.152,.062),(.142,.07)],64,12),'#8a5be0',.4)]
fe=grid(lambda u,v:(.03+.05*u+.02*np.sin(u*3),.15+(v-.5)*.09*np.sin(pi*np.clip(u*.9+.08,0,1))+.05*u,.03+.30*u-.05*u*u),18,8); mod(fe,'SOLIDIFY',thickness=.006); g.append(P(fe,grad('#ffb02e','#ff4f6d',.05,.3),.6))
add('hat_top',g,ground=False,ao=.35,dist=.25)
w=[P(lathe([(.170,-.01),(.182,.0),(.182,.035),(.170,.045),(.160,.035),(.160,0),(.170,-.01)],64,24),BR,.18,1)]
def cr(u,v): a=u*tau; hh=.05+.115*np.abs(np.cos(a*2.5))**1.6; r=.172+.035*v; return r*np.cos(a),r*np.sin(a),.03+hh*v
cw=grid(cr,120,10,cu=True); mod(cw,'SOLIDIFY',thickness=.012); w.append(P(cw,'#f2bd4a',.18,1))
for i in range(5): a=i/5*tau; w+=[P(ball(.026,(.21*math.cos(a),.21*math.sin(a),.205),nu=16,nv=12),'#ffeaf4',.12),P(ball(.018,(.184*math.cos(a+tau/10),.184*math.sin(a+tau/10),.018),nu=12,nv=8),(RED,'#2ba3d9')[i%2],.08,0,.25)]
w.append(P(ball(1,(0,0,.02),(.155,.155,.10),28,16),'#b3223a',.85))
add('hat_crown',w,ground=False,ao=.35,dist=.2)
# ------------------------------------------------ ball
add('toy_ball',[P(ball(.26,nu=48,nv=32),lambda q:np.where((np.hypot(q[:,0],q[:,1])<.075)[:,None],C(CR),np.stack([C(x) for x in(RED,CR,'#ffcf3a',CR,BLU,CR)])[(np.floor((np.arctan2(q[:,1],q[:,0])/tau+.5)*6).astype(int))%6]),.25)],ground=False,ao=0)
# ------------------------------------------------ interface objects
v=[P(lathe([(0,0),(.40,0),(.425,.02),(.41,.045),*[(.41,.05+.011*i) for i in range(1,63)],(.41,.74),(.425,.765),(.40,.785),(0,.785)],80,210,False),lambda q:mixc(mixc(C(RED),C(CR),smooth(.16,.165,q[:,2])*smooth(.63,.625,q[:,2])),C('#dfe6ea'),(q[:,2]<.05)*1.+(q[:,2]>.74)*1.),.28,lambda q:((q[:,2]<.05)|(q[:,2]>.74))*.9),P(lathe([(0,.80),(.40,.80),(.43,.82),(.43,.90),(.40,.925),(0,.925)],80,40,False),BLU,.25)]
def lab(o): return xf(o,(0,-.41,.395))
v+=[lab(P(ball(1,(-.045,0,0),(.165,.035,.115),30,16),'#ff7a1e',.3)),lab(P(xf(make([(.08,0,0),(.24,0,.115),(.20,0,0),(.24,0,-.115)],[(0,1,2),(0,2,3)]),(0,-.008,0)),'#ff7a1e',.4)),lab(P(ball(.022,(-.13,-.026,.03),nu=12,nv=8),'#16265e',.2))]
for i in range(9): a=i*2.4; v.append(P(ball(.05,(.42+.10*math.cos(a)*(i%3)*.6,-.42+.08*math.sin(a),.025+.04*(i%3==0)),(1,.8,.3),12,8),('#e8541a','#ffb02e','#d93a1a')[i%3],.7))
add('ic_tin',v,ao=.5)
s=[P(jitter(box(.92,.60,.30,(0,0,.17),.09,cuts=6),.012,9),lambda q:mixc(C('#ffcf3a'),C('#c98a12'),smooth(.30,.55,nz(q,11))),.95),P(box(.94,.62,.12,(0,0,.37),.05,cuts=4),lambda q:mixc(C('#2f9a68'),C('#4fc48a'),nz(q,30)*.5+.5),.95)]
for x,y,zz,r in((-.42,-.30,.30,.13),(-.26,-.36,.15,.085),(-.50,-.18,.52,.09),(.40,-.34,.12,.10),(-.34,-.34,.56,.055)): s.append(P(ball(r,(x,y,zz),nu=28,nv=18),'#e8fbff',.04,0,.12))
add('ic_sponge',s,ao=.5)
def heart(u,v):
    a=u*tau; b=(v-.5)*pi; x=16*np.sin(a)**3; zz=13*np.cos(a)-5*np.cos(2*a)-2*np.cos(3*a)-np.cos(4*a); k=np.cos(b)**.75; return x*.028*k,.17*np.sin(b),(zz+2)*.028*k+.46
add('ic_heart',[P(grid(heart,96,28,cu=True),grad('#e8243f','#ff6a7a',.05,.9),.14),P(ball(1,(-.20,-.135,.66),(.075,.03,.055),18,12),'#ffd9de',.1,0,.2)],ground=False,ao=.15)
u=[]; bk=lathe([(.0,0),(.27,0),(.30,.02),*[(.30+.095*i/40,.02+.58*i/40) for i in range(1,40)],(.395,.60),(.42,.61),(.42,.65),(.375,.65),(.28,.05),(0,.05)],72,150,False); u.append(P(bk,lambda q:mixc(C(BLU),C('#ffcf3a'),smooth(.56,.565,q[:,2])),.25)); u.append(P(ball(1,(0,0,.60),(.375,.375,.16),40,16),lambda q:mixc(C('#e8c088'),C('#f7dfae'),nz(q,16)*.5+.5),.95))
u.append(P(tube([(-.41*math.cos(a),-.10*math.sin(a)-.02,.63+.44*math.sin(a)) for a in np.linspace(0,pi,14)],.022,12,40),'#dfe6ea',.2,1))
u+=[xf(P(tube([(0,0,.10),(0,0,.62)],.036,14,10),'#c98f52',.5),(.13,-.02,.66),(-.15,.32,0)),xf(P(tube([(-.09,0,.64),(.09,0,.64)],.040,14,8),RED,.3),(.13,-.02,.66),(-.15,.32,0))]
u+=[P(xf(ball(1,(0,0,0),(.13,.05,.12),24,14),(-.15,-.24,.74),(.5,0,.2)),'#ff9fb4',.3),P(xf(ball(1,(0,0,0),(.095,.04,.09),24,14),(-.02,-.345,.30),(0,0,0)),CR,.3)]
add('ic_bucket',u,ao=.5)
j=[P(box(.74,.17,.94,(0,0,.47),.03),'#fff4da',.9),P(box(.80,.045,1.0,(0,-.095,.50),.02),BLU,.45),P(box(.80,.045,1.0,(0,.095,.50),.02),BLU,.45),P(box(.06,.22,1.0,(-.385,0,.50),.03),'#16265e',.45),P(box(.05,.235,.12,(.33,0,.50),.012),BR,.25,1)]
j+=[P(ball(1,(-.02,-.125,.52),(.19,.028,.14),30,16),'#ff7a1e',.3),P(xf(make([(.12,0,0),(.29,0,.13),(.25,0,0),(.29,0,-.13)],[(0,1,2),(0,2,3)]),(0,-.135,.52)),'#ff7a1e',.4),P(ball(.022,(-.12,-.150,.555),nu=12,nv=8),'#16265e',.2),P(box(.09,.01,.30,(.18,0,.92),.004),RED,.6)]
add('ic_book',j,ao=.4)
m=[P(box(.98,.36,.62,(0,0,.33),.08,cuts=1),CR,.35),P(box(.985,.365,.22,(0,0,.33),.03),RED,.5),P(flat([(.0,-.10),(.20,-.10),(.235,-.06),(.235,.10),(0,.10)],64,24,False,(0,-.22,.33)),'#dfe6ea',.18,1),P(ball(1,(0,-.30,.33),(.17,.06,.17),36,20),'#16265e',.05),P(ball(1,(-.055,-.355,.39),(.035,.01,.03),12,8),'#ffffff',.1,0,.5),P(box(.26,.22,.12,(0,0,.68),.03),'#dfe6ea',.2,1),P(lathe([(0,0),(.055,0),(.055,.05),(0,.06)],24,12),'#ffcf3a',.3)]; xf(m[-1],(.34,0,.64))
add('ic_camera',m,ao=.35)
b2=[P(box(.98,.62,.012,(0,0,.31),0,(pi/2,0,0)),'#fffdf6',.8),P(make([(-.49,-.012,.62),(.49,-.012,.62),(0,-.02,.25)],[(0,2,1)]),'#e6eef8',.8),P(flat([(0,-.02),(.095,-.02),(.10,0),(.0,.0)],32,8,False,(0,-.022,.28)),RED,.4)]
for i in range(18): b2.append(P(box(.05,.014,.02,(-.46+.054*i,-.004,.612),0),(RED,BLU)[i%2],.7)); b2.append(P(box(.05,.014,.02,(-.46+.054*i,-.004,.008),0),(BLU,RED)[i%2],.7))
add('ic_letter',b2,ground=False,ao=0)
# a letter in a bottle, for Belle's mail
bo=[P(lathe([(0,0),(.17,0),(.20,.03),(.20,.44),(.15,.55),(.065,.62),(.062,.74),(.078,.75),(.078,.78),(.05,.78)],56,60),'#a6e3d8',.05,0,.10),P(tube([(0,0,.74),(0,0,.86)],lambda t:.05+.012*t,20,4),'#c98f52',.9),P(tube([(0,0,.62),(.07,-.02,.62)],.02,8,4),RED,.7),P(lathe([(.0,.10),(.09,.10),(.09,.46),(0,.46)],28,10,False),'#fff4da',.8),P(lathe([(.092,.25),(.096,.28),(.092,.31)],28,6),RED,.6)]
add('letter_bottle',[P(box(.29,.012,.27,(0,-.196,.25),.004),'#fff4da',.8),P(ball(1,(0,-.21,.25),(.04,.012,.04),14,8),RED,.4)]+bo,ground=False,ao=0)
export('extras.glb',OBS)
