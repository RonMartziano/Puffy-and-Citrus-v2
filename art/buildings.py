import sys,os; sys.path.insert(0,os.path.dirname(__file__))
from lib import *
reset(); random.seed(7); np.random.seed(7); OBS=[]
GLOW='#ffd58a'; BR='#e0a848'
def add(name,parts,**k): OBS.append(done(name,parts,**k)); return OBS[-1]
def door(x,y,z,w,h,rot=0,col='#2f7f86',glow=False):
    """arched door facing -Y"""
    def arch(w,h,d):
        a=np.linspace(0,pi,13); pts=[(-w/2,0),(w/2,0)]+[(w/2*math.cos(t),h-w/2+w/2*math.sin(t)) for t in a]
        n=len(pts); v=[(p[0],-d,p[1]) for p in pts]+[(p[0],d,p[1]) for p in pts]
        o=make(v,[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]); return mod(o,'BEVEL',width=.008,segments=2,limit_method='ANGLE')
    ps=[P(arch(w*1.28,h*1.12,.03),'#fff0d6',.6),P(xf(arch(w,h,.03),(0,-.018,0)),col if not glow else GLOW,.5,0,.9 if glow else 0)]
    if not glow: ps+=[P(ball(w*.07,(w*.27,-.055,h*.45),nu=10,nv=8),BR,.25,1)]+[P(box(.006,.004,h*.72,(dx*w,-.049,h*.42),.001),'#225f66',.7) for dx in(-.18,.05)]
    for p in ps: xf(p,(x,y,z),(0,0,rot))
    return ps
def window(x,y,z,r,rot=0,frame='#fff0d6',tilt=0):
    t=grid(lambda u,v:((r+r*.2*np.cos(v*tau))*np.cos(u*tau),r*.25*np.sin(v*tau),(r+r*.2*np.cos(v*tau))*np.sin(u*tau)),28,8,True,True)
    ps=[P(ball(1,sc=(r,.018,r),nu=24,nv=12),GLOW,.3,0,1),P(t,frame,.55),P(box(r*2,.014,r*.14,(0,-.02,0),.003),frame,.55),P(box(r*.14,.014,r*2,(0,-.02,0),.003),frame,.55)]
    for p in ps: xf(xf(p,(0,0,0),(tilt,0,0)),(x,y,z),(0,0,rot))
    return ps
def stone(x,y,r,h=.05,c='#cfc4ae',s=0): return P(jitter(ball(1,(0,0,0),(r,r*.85,h),16,10),r*.15,3,s+x*7),c,.85) if 0 else P(xf(jitter(ball(1,(0,0,0),(r,r*.85,h),16,10),r*.12,3,s+x*7),(x,y,h*.3)),c,.85)
def scallop(R,col,col2,ribs=11,puff=.32,n=60,m=26):
    """fan shell in XZ plane, hinge at origin, opening upward, bulging to -Y"""
    def g(u,v):
        a=(u-.5)*2.5; L=R*(1+.05*np.cos(u*ribs*tau))*v; b=1-.10*np.abs(u-.5)**2*4
        return L*np.sin(a)*b,-puff*R*np.sin(np.clip(v,0,1)*pi*.62)**.8*np.cos((u-.5)*2.3)-.03*R*np.cos(u*ribs*tau)*v,L*np.cos(a)*b
    o=mod(grid(g,n,m),'SOLIDIFY',thickness=.022*R/.5); A,B=C(col),C(col2)
    return P(o,lambda co:mixc(A,B,np.linalg.norm(co,axis=1)/R*(.75+.25*np.sin(np.linalg.norm(co,axis=1)/R*34))),.35)
def ctube(x,y,h,r,col,tip,s=0):
    k=random.uniform(-.06,.06); pr=[(r*.8,0),(r*.82,h*.5),(r*1.05,h*.93),(r*1.0,h),(r*.72,h*.97),(r*.6,h*.7),(0,h*.62)]
    o=lathe(pr,16,16); c=cos(o); c[:,0]+=k*(c[:,2]/h)**2*2+x; c[:,1]+=y+s*(c[:,2])**2*.2; return P(setcos(o,c),grad(col,tip,h*.3,h),.6)
def blade(x,y,h,w,col,tip,yaw,ph):
    def g(u,v):
        W=w*np.sin(pi*(.12+.86*u))**.7*(1+.18*np.sin(u*26+ph)); q=(v-.5)*2; ox=.09*h*np.sin(u*4+ph)*u; oy=.07*h*np.cos(u*3.2+ph)*u; tw=ph+u*2.2
        return x+ox+q*W*np.cos(yaw+tw*.3),y+oy+q*W*np.sin(yaw+tw*.3),u*h
    return P(grid(g,22,3),grad(col,tip,0,h),.45,0,lambda co:.10*smooth(h*.6,h,co[:,2]),lambda co:np.clip(co[:,2]/1.6,0,1)**1.4)
def barnacles(n,R,seed=0):
    out=[]; rn=random.Random(seed)
    for i in range(n):
        a=rn.uniform(0,tau); r=R*rn.uniform(.94,1.05); s=rn.uniform(.02,.045); out.append(P(xf(lathe([(s,0),(s*.6,s*.9),(s*.35,s*.8),(0,s*.4)],8,6),(r*math.cos(a),r*math.sin(a),0)),'#efe4d2',.8))
    return out
# ---- 1 Shell cottage
def cottage():
    p=[P(lathe([(.36,0),(.375,.10),(.365,.26),(.31,.36),(0,.40)],40,20),grad('#e9cfae','#fff0dc',0,.3),.75)]
    def roof(u,v):
        T=3.3; a=u*T*tau; k=(1-u)**.92; R=.27*k+.004; t=(.215*k+.012)*(1+.055*np.cos(a*9)*k); b=v*tau
        r=R+t*np.cos(b); return r*np.cos(a-1.2),r*np.sin(a-1.2),.42+.52*u+.0*b+t*.82*np.sin(b)
    o=grid(roof,190,16,cv=True); p.append(P(o,lambda co:mixc(mixc(C('#ff7f63'),C('#ffc49a'),.5+.5*np.sin(np.arctan2(co[:,1],co[:,0])*9)),C('#fff0dc'),smooth(.72,1.02,co[:,2])),.32))
    p+=door(0,-.375,0,.19,.27)+window(.245,-.27,.20,.058,.72)+window(-.245,-.27,.20,.058,-.72)
    p+=[ctube(-.36,.20,.52,.055,'#ff9db0','#ffe0dc'),stone(0,-.50,.09),stone(.05,-.64,.075,s=2),P(tube([(.34,-.36,0),(.35,-.37,.18),(.31,-.42,.24)],.010,8,12),'#6d4b34',.8),P(ball(.032,(.30,-.425,.205),nu=14,nv=10),GLOW,.3,0,1.2)]
    return p+barnacles(9,.39,3)
add('shell_cottage',cottage())
# ---- 2 Kelp bed in a sardine tin
def kelp():
    def rr(sx,sy,r,k=10):
        q=[]
        for cx,cy,a0 in((sx-r,sy-r,0),(-sx+r,sy-r,90),(-sx+r,-sy+r,180),(sx-r,-sy+r,270)):
            for a in np.linspace(a0,a0+90,k): q.append((cx+r*math.cos(math.radians(a)),cy+r*math.sin(math.radians(a))))
        return np.array(q)
    def ring(prof):
        base=rr(.44,.33,.13); n=len(base); v=[];f=[]
        for (o,z) in prof:
            s=(np.array([.44,.33])+o)/np.array([.44,.33]); v+=[(x*s[0],y*s[1],z) for x,y in base]
        for i in range(len(prof)-1):
            for j in range(n): f.append((i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j))
        return make(v,f)
    p=[P(ring([(-.02,0),(0,.02),(0,.07),(.008,.08),(0,.09),(0,.17),(.018,.185),(.018,.20),(-.012,.20),(-.015,.12)]),'#c9d3d6',.28,1),
       P(ring([(.003,.095),(.004,.10),(.004,.155),(.003,.16)]),'#ff7b4d',.5),P(ring([(-.012,.155),(-.2,.165),(-.32,.17)]),'#6b4a35',.95)]
    p.append(P(jitter(ball(1,(0,0,.14),(.41,.30,.055),30,12),.03,6),'#73503a',.95))
    def curl(u,v):
        a=u*4.4*pi; r=.085-.016*u*2.2; return (v-.5)*.60,.33+.02+r*np.sin(a)*1,.23+r*np.cos(a)*-1+.0*v
    p.append(P(mod(grid(curl,60,6),'SOLIDIFY',thickness=.008),'#dfe6e6',.25,1))
    for i in range(15):
        x=(i%5-2)*.155+random.uniform(-.03,.03); y=(i//5-1)*.15+random.uniform(-.03,.03); p.append(blade(x,y,random.uniform(.55,1.05),random.uniform(.035,.055),'#1f7a4d','#b5e04f',random.uniform(0,3),random.uniform(0,6)))
    return p
add('kelp_bed',kelp())
# ---- 3 Pearl oyster
def oyster():
    p=[P(jitter(ball(1,(0,.02,.05),(.44,.36,.13),32,16),.09,3),grad('#8c8494','#c9bfc4',0,.2),.9)]
    lo=scallop(.62,'#6e5b8c','#c9b2df',9,.30); xf(lo,(0,0,0),(-pi/2+.0,0,0)); xf(lo,(0,.30,.16),(0,0,0),(1,1,1)); xf(lo,(0,0,0))
    # lower valve lies flat, opening forward; upper is propped open
    lo=[lo]; c=cos(lo[0]); c[:,1]=.30-(c[:,1]-.30); setcos(lo[0],c); lo[0].data.flip_normals(); p+=lo
    up=scallop(.62,'#6e5b8c','#d3bde6',9,.30); xf(up,(0,0,0),(0,0,pi)); xf(up,(0,.30,.20),(.55,0,0)); p.append(up)
    inn=scallop(.57,'#ffd9ea','#fff6f2',9,.27); xf(inn,(0,0,0),(0,0,pi)); xf(inn,(0,.275,.21),(.55,0,0)); p.append(inn)
    p.append(P(ball(1,(0,.0,.235),(.30,.23,.075),30,14),'#ff9db0',.55)); 
    p+=[ctube(.38,.12,.26,.045,'#ffb03a','#ffe9a8'),ctube(.43,-.02,.17,.035,'#ffb03a','#ffe9a8'),ctube(-.42,.05,.2,.04,'#ff7f8e','#ffd6d0')]; return p
add('oyster',oyster())
add('oyster_pearl',[P(ball(.135,nu=36,nv=24),lambda co:mixc(C('#fff3ee'),C('#ffd6ec'),smooth(.05,-.12,co[:,2])),.08,.15,.18)],ao=0,origin=(0,0,0)).location=(0,-.03,.38)
# ---- 4 Bulb lantern
def lantern():
    p=[P(tube([(.02,.0,0),(-.05,.02,.35),(.02,.0,.72),(.16,-.02,.98),(.28,-.03,.96)],lambda t:.050-.026*t,12,44),grad('#6b4630','#a87a52',0,1),.85)]
    p+=[P(tube([(-.03,0,.4),(-.16,.05,.56),(-.17,.07,.68)],lambda t:.024-.014*t,8,12),'#a87a52',.85),P(tube([(.27,-.03,.97),(.285,-.03,.90),(.28,-.03,.84)],.009,8,10),'#4a3a30',.8)]
    p.append(P(xf(lathe([(0,.0),(.03,-.003),(.05,-.02),(.05,-.045),(.056,-.052),(.05,-.062),(.056,-.072),(.05,-.082),(.056,-.092),(.05,-.105),(.052,-.12)],24,44),(.28,-.03,.85)),BR,.28,1))
    p.append(P(xf(lathe([(.048,-.11),(.062,-.16),(.115,-.23),(.14,-.31),(.115,-.40),(.05,-.44),(0,-.447)],32,32),(.28,-.03,.85)),'#ffe2a0',.12,0,1.25))
    p+=[stone(-.05,-.08,.12,.08),stone(.10,.06,.10,.06,s=3),stone(-.10,.09,.08,.05,s=5)]
    for i in range(5): p.append(blade(random.uniform(-.2,.2),random.uniform(-.15,.2),random.uniform(.15,.3),.02,'#2c8a63','#a6e36a',random.uniform(0,3),i))
    return p
add('lantern',lantern())
# ---- 5 Thimble filter
def filt():
    z=lathe([(.33,0),(.335,.02),(.32,.05),(.31,.06),(.275,.42),(.22,.60),(.12,.68),(0,.70)],72,60); c=cos(z)
    a=np.arctan2(c[:,1],c[:,0]); m=(c[:,2]>.14)&(c[:,2]<.6); d=np.cos(a*18+np.floor(c[:,2]*22)*pi)*np.cos(c[:,2]*22*tau/2); r=np.hypot(c[:,0],c[:,1])[:,None]; c[:,:2]-=(c[:,:2]/np.maximum(r,1e-4))*(m*np.clip(d,0,1)*.011)[:,None]; setcos(z,c)
    p=[P(z,'#d9dde2',.24,1),P(lathe([(.345,.07),(.352,.085),(.345,.10)],48,8),BR,.25,1)]
    p+=[P(tube([(.27,0,.2),(.42,0,.2),(.45,0,.32),(.45,0,.70),(.44,0,.83)],.045,16,44),'#d98452',.3,1),P(lathe([(.045,0),(.09,.06),(.092,.075),(.05,.06),(0,.03)],20,14),'#d98452',.3,1)]; xf(p[-1],(.44,0,.82))
    for z0 in(.38,.62): p.append(P(xf(lathe([(.045,0),(.06,.004),(.06,.03),(.045,.034)],20,8,False),(.45,0,z0)),'#e8a070',.3,1))
    # valve wheel & gauge
    w=grid(lambda u,v:((.085+.014*np.cos(v*tau))*np.cos(u*tau),.014*np.sin(v*tau),(.085+.014*np.cos(v*tau))*np.sin(u*tau)),32,10,True,True); xf(w,(0,-.345,.30)); p.append(P(w,'#ff5c4d',.4))
    for k in range(3): p.append(P(box(.17,.012,.014,(0,-.345,.30),.004,(0,k*pi/3,0)),'#ff5c4d',.4))
    p.append(P(tube([(0,-.27,.30),(0,-.36,.30)],.018,10,4),BR,.3,1)); p+=window(-.20,-.235,.36,.055,-.7,BR)
    p+=[stone(.3,-.25,.08),stone(-.32,.16,.10,s=2),ctube(-.34,-.12,.2,.04,'#7ad3c8','#e2fff4')]; return p
add('filter',filt())
# ---- 6 Teacup cafe (2x2)
def cafe():
    A=C('#fffaf0'); M=C('#8fd9c4'); 
    p=[P(lathe([(0,.03),(.45,.03),(.50,0),(.54,.0),(.62,.04),(.88,.12),(.895,.135),(.87,.142),(.60,.075),(0,.06)],72,50),lambda co:mixc(A,M,smooth(.76,.79,np.hypot(co[:,0],co[:,1]))*smooth(.86,.84,np.hypot(co[:,0],co[:,1]))),.18)]
    def cc(co):
        z=co[:,2]; a=np.arctan2(co[:,1],co[:,0]); c=mixc(A,M,smooth(.80,.81,z)*smooth(.875,.865,z)); c=mixc(c,C('#ff8d8d'),smooth(.075,.055,np.hypot(((a*8/tau)%1-.5)*.42,(z-.68)))); return mixc(c,C('#ffd45a'),smooth(.03,.02,np.hypot(((a*8/tau)%1-.5)*.42,(z-.68))))
    cup=lathe([(.24,.06),(.27,.075),(.26,.12),(.36,.20),(.50,.38),(.57,.62),(.60,.92),(.605,.94),(.575,.94),(.55,.80),(0,.78)],112,96); p.append(P(cup,cc,.16))
    p.append(P(tube([(.55,.0,.78),(.80,.0,.84),(.90,.0,.62),(.74,.0,.42),(.46,.0,.40)],lambda t:.050,16,44),A,.16))
    p.append(P(ball(1,(0,0,.86),(.565,.565,.05),40,10),'#c98a55',.25)); 
    for i in range(14):
        a=i*2.4; r=.42*math.sqrt(i/14); p.append(P(ball(random.uniform(.05,.09),(r*math.cos(a),r*math.sin(a),.90),nu=14,nv=10),'#fff1dc',.25))
    # counter + awning
    p+=door(-.17,-.475,.10,.2,.33,-.1,'#ff7f6b'); p+=window(.24,-.525,.42,.085,.42)
    aw=grid(lambda u,v:((u-.5)*.92*(1+.12*v),-.50-.30*v+.10*np.abs(u-.5)**2*4,.70-.15*v-.03*v*v+.018*np.cos(u*8*tau)*(v>.98)),64,10); aw=mod(aw,'SOLIDIFY',thickness=.012)
    p.append(P(aw,lambda co:mixc(C('#ff7f6b'),A,smooth(-.2,.2,np.sin(co[:,0]/(1+.12*((-co[:,1]-.5)/.3))/.92*8*pi))),.7))
    for s in(-1,1): p.append(P(tube([(s*.47,-.76,.06),(s*.47,-.76,.55)],.013,8,6),BR,.3,1))
    # spool table + button stools
    p+=[P(xf(lathe([(0,0),(.12,0),(.12,.03),(.06,.05),(.06,.15),(.12,.17),(.12,.20),(0,.20)],24,8,False),(.52,-.72,.10)),'#d9a566',.7),P(xf(lathe([(.062,.05),(.095,.06),(.095,.14),(.062,.15)],24,8),(.52,-.72,.10)),'#4bb8c9',.8)]
    # spoon
    p.append(P(tube([(-.25,.15,.88),(-.52,.36,1.12),(-.72,.52,1.34)],lambda t:.017+.012*smooth(.7,1,t),12,20,.6),'#dfe4e8',.2,1)); p.append(P(xf(ball(1,(0,0,0),(.10,.07,.025),20,12),(-.76,.55,1.385),(0,.65,-.63)),'#dfe4e8',.2,1))
    # sign
    p+=[P(tube([(.70,-.52,.10),(.70,-.52,.62)],.016,8,6),'#8a5c3c',.8),P(box(.26,.03,.17,(.70,-.545,.60),.02),'#2f7f86',.6),P(xf(lathe([(.03,0),(.05,.03),(.055,.07),(0,.07)],16,8),(.695,-.568,.565),(0,0,0),(1,.25,1)),A,.5)]
    return p
add('teacup_cafe',cafe(),dist=1.0)
# ---- 7 Teapot townhouse (2x2)
def teapot():
    K=C('#ff8f7f'); L=C('#ffe3d2'); 
    def g(co):
        z=co[:,2]; a=np.arctan2(co[:,1],co[:,0]); row=np.floor(z/.15); u=((a*14/tau)+row*.5)%1-.5; v=(z/.15)%1-.5
        c=mixc(K,L,smooth(.17,.13,np.hypot(u*.9,v))*(z>.30)*(z<1.05)); return mixc(c,L,smooth(.22,.20,z)+smooth(1.10,1.12,z)*smooth(1.17,1.15,z))
    p=[P(lathe([(0,.0),(.42,.0),(.45,.03),(.42,.07),(.56,.18),(.69,.42),(.70,.66),(.58,.96),(.42,1.12),(.40,1.17),(.36,1.17),(0,1.15)],112,120),g,.17)]
    p.append(P(lathe([(.40,1.16),(.41,1.19),(.36,1.26),(.20,1.35),(.07,1.39),(.05,1.42),(.085,1.47),(.08,1.53),(0,1.56)],56,50),lambda co:mixc(K,L,smooth(1.37,1.39,co[:,2])),.17))
    p.append(P(tube([(.60,0,.42),(.86,0,.55),(.93,0,.86),(1.05,0,1.12),(1.12,0,1.16)],lambda t:.145-.085*t+.012*smooth(.9,1,t),20,48),K,.17))
    p.append(P(tube([(-.52,0,1.02),(-.86,0,1.12),(-1.0,0,.82),(-.90,0,.50),(-.62,0,.38)],lambda t:.052+.012*math.cos(t*tau),16,56,1.2),K,.17))
    def on(a,z,r): return (r*math.sin(a),-r*math.cos(a))
    p+=door(0,-.655,.09,.29,.46,0,'#2f7f86')
    for a,z,r,s in((.62,.50,.71,.085),(-.62,.50,.71,.085),(0,.80,.665,.09),(.75,.86,.63,.07),(-.75,.86,.63,.07)): x,y=on(a,z,r); p+=window(x,y,z,s,a,tilt=-.25 if z>.7 else 0)
    # balcony + flower boxes
    for a in(.62,-.62):
        x,y=on(a,.4,.755); p.append(P(box(.22,.07,.06,(x,y,.385),.012,(0,0,a)),'#8a5c3c',.8))
        for k in(-1,0,1): p.append(P(ball(.036,(x+k*.07*math.cos(a),y+k*.07*math.sin(a),.44),nu=12,nv=8),('#ffd45a','#ff6f91','#b98cff')[k+1],.6))
    for i in range(3): p.append(P(box(.42-.07*i,.13,.045,(0,-.80+.09*i,.022+.045*i),.014),'#e9dcc4',.8))
    # ladder of matchsticks up to spout
    for s in(-1,1): p.append(P(box(.022,.022,1.05,(.80+s*.0,-.20+s*.07,.50),.004,(0,.10,0)),'#e8c48c',.8)); p.append(P(ball(.022,(.855,-.20+s*.07,1.04),nu=10,nv=8),'#ff4d3d',.6))
    for k in range(6): p.append(P(tube([(.76+.018*k,-.27,.16+.15*k),(.76+.018*k,-.13,.16+.15*k)],.010,8,3),'#e8c48c',.8))
    return p+[stone(.45,-.75,.10),stone(-.5,-.72,.13,.09,s=4),ctube(-.66,-.52,.24,.05,'#ffb03a','#ffe9a8')]
add('teapot_house',teapot(),dist=1.0)
# ---- 8 Bell-jar greenhouse (2x2)
def green():
    p=[P(lathe([(0,.10),(.70,.10),(.70,.13),(.78,.13),(.80,.10),(.78,.05),(.84,.02),(.84,0),(0,0)],72,8,False),'#9a6a43',.6),P(lathe([(.745,.12),(.765,.135),(.765,.165),(.735,.17),(.715,.15)],64,14),BR,.25,1),P(jitter(ball(1,(0,0,.11),(.70,.70,.085),40,12),.03,5),'#5f4231',.95)]
    for i in range(26):
        a=i*2.4; r=.58*math.sqrt(i/26); x,y=r*math.cos(a),r*math.sin(a); h=(1.05-r*.9)*random.uniform(.6,1)
        if i%3==0:
            p.append(P(tube([(x,y,.12),(x*1.05,y*1.05,.12+h*.8)],.013,6,8),'#3f8f4a',.7))
            for k in range(5): b=k/5*tau; p.append(P(ball(1,(x*1.05+.05*math.cos(b),y*1.05+.05*math.sin(b),.13+h*.8),(.036,.036,.018),12,8),('#ff8fb0','#ffd45a','#ffffff')[i%9//3],.5,0,.12))
            p.append(P(ball(.028,(x*1.05,y*1.05,.145+h*.8),nu=10,nv=8),'#ff9a2e',.5,0,.2))
        else:
            for k in range(6):
                b=k/6*tau+i; L=h*.55; p.append(P(tube([(x,y,.12),(x+.09*math.cos(b),y+.09*math.sin(b),.12+L*.7),(x+.17*math.cos(b),y+.17*math.sin(b),.12+L*.62)],lambda t:.022*math.sin(pi*(t*.9+.08)),6,10,.35),('#3f9b4a','#6cc24a','#2c7f58')[k%3],.5))
    p.append(P(lathe([(0,1.50),(.035,1.50),(.04,1.53),(.085,1.57),(.09,1.62),(.05,1.67),(0,1.68)],28,24),BR,.25,1))
    for k in range(6): a=k/6*tau+.52; p.append(P(tube([(.735*math.cos(a),.735*math.sin(a),.15),(.74*math.cos(a),.74*math.sin(a),.75),(.60*math.cos(a),.60*math.sin(a),1.20),(.30*math.cos(a),.30*math.sin(a),1.44),(.02*math.cos(a),.02*math.sin(a),1.51)],.014,8,34),BR,.25,1))
    p+=door(0,-.765,.10,.26,.42,0,'#4bb878'); p+=[P(box(.34,.14,.05,(0,-.90,.025),.014),'#e9dcc4',.8)]; return p
add('greenhouse',green(),dist=.6)
add('greenhouse_glass',[P(lathe([(.725,.14),(.73,.75),(.59,1.20),(.29,1.435),(0,1.505)],56,36),'#dffcff',.05)],ao=0)
# ---- 9 Music box theatre (2x2)
def music():
    W=lambda co:mixc(C('#7a3f2a'),C('#a65f3c'),.5+.5*np.sin(co[:,2]*70+4*np.sin(co[:,0]*3)+co[:,1]*8))
    p=[]
    for x,y,sx,sy in((0,.62,1.7,.08),(-.81,0,.08,1.3),(.81,0,.08,1.3),(0,-.62,1.7,.08)):p.append(P(box(sx,sy,.46 if y>-.5 else .30,(x,y,.27 if y>-.5 else .19),.025,cuts=6),W,.35))
    p+=[P(box(1.78,1.40,.06,(0,0,.03),.02),'#5a2c1e',.4),P(box(1.56,1.18,.05,(0,0,.24),.01),'#c4305a',.85)]
    for x in(-.78,.78):
        for y in(-.58,.58): p.append(P(ball(.06,(x,y,.02),nu=14,nv=10),BR,.25,1))
    # raised lid with starry velvet
    lid=[P(box(1.72,.07,1.16,(0,0,.58),.03,cuts=5),W,.35),P(box(1.52,.03,.98,(0,-.045,.58),.01),'#3b2a78',.8)]
    for i in range(26): lid.append(P(ball(random.uniform(.010,.022),(random.uniform(-.7,.7),-.062,random.uniform(.16,1.0)),nu=8,nv=6),'#ffe9a0',.3,0,1.2))
    sh=scallop(.42,'#ffd9c0','#fff4e6',11,.35); lid.append(xf(sh,(0,-.07,.12)))
    for l in lid: xf(l,(0,.66,.50),(-.16,0,0))
    p+=lid
    # curtains
    for s in(-1,1): p.append(P(grid(lambda u,v:(s*(.76-.22*u*(1-.55*np.sin(v*pi*.9))),.36+.028*np.sin(u*30),.27+.98*v),40,14),'#e0406a',.8)); p.append(P(tube([(s*.77,.36,.24),(s*.77,.36,1.27)],.020,10,6),BR,.25,1))
    p.append(P(tube([(-.80,.36,1.26),(.80,.36,1.26)],.022,10,6),BR,.25,1))
    p.append(P(lathe([(0,.27),(.34,.27),(.34,.31),(.30,.33),(0,.33)],48,8,False),BR,.3,1))
    # comb + crank
    for k in range(9): p.append(P(box(.045,.24-.016*k,.014,(-.62+.055*k*0+.05*k-.0,-.40,.285),.004),'#dfe4e8',.25,1))
    p+=[P(tube([(.84,-.1,.26),(1.0,-.1,.26),(1.02,-.1,.30),(1.02,-.1,.48),(1.05,-.1,.50),(1.13,-.1,.50)],.018,10,40),BR,.25,1),P(ball(.05,(1.13,-.1,.50),nu=16,nv=12),'#ff5c4d',.35)]
    for x in(-.5,0,.5): p.append(P(ball(.034,(x,-.60,.36),nu=14,nv=10),GLOW,.3,0,1.3))
    return p
add('music_box',music(),dist=.9)
def star(R,th,col):
    def g(u,v):
        a=u*tau; b=v*pi; r=R*(.62+.38*np.cos(a*5))*np.sin(b)**.9; return r*np.sin(a),th*np.cos(b)*(1-.4*np.sin(b)),r*np.cos(a)
    return P(grid(g,80,16,cu=True),col,.6)
sp=[star(.24,.07,'#ffb03a'),]; 
for s in(-1,1): sp.append(P(ball(.022,(s*.05,-.062,.05),nu=10,nv=8),'#2a1512',.1))
sp.append(P(tube([(-.035,-.066,-.0),(0,-.070,-.018),(.035,-.066,0)],.007,6,10),'#2a1512',.4)); sp.append(P(lathe([(.05,-.02),(.10,-.09),(.23,-.13),(.21,-.12),(.09,-.07)],40,20,ripple=lambda a,v:1+.10*np.cos(a*10)*v),'#ff8fb0',.6))
add('music_box_spin',sp,ao=0,origin=(0,0,0)).location=(0,.02,.62)
# ---- 10 Pocket-watch clock tower (2x2)
def clock():
    p=[]
    for z,r,c in((0,.72,'#d9a566'),(.70,.60,'#d9a566')):
        p.append(P(xf(lathe([(0,0),(r,0),(r+.02,.03),(r,.09),(r*.72,.12),(r*.72,.58),(r,.61),(r+.02,.67),(r,.70),(0,.70)],56,9,False),(0,0,z)),grad('#c98f52','#f0c48a',z,z+.7),.65))
        o=lathe([(r*.70,.11),(r*.90,.14),(r*.95,.35),(r*.90,.56),(r*.70,.59)],72,90); cc=cos(o); f=.012*np.sin(cc[:,2]*150+np.arctan2(cc[:,1],cc[:,0])); rr=np.hypot(cc[:,0],cc[:,1])[:,None]; cc[:,:2]*=1+f[:,None]/rr; setcos(o,cc); xf(o,(0,0,z)); p.append(P(o,'#2f9aa3' if z==0 else '#ffb23e',.85))
    p+=door(0,-.70,.09,.28,.44,0,'#ff7f6b'); 
    for a in(-.65,.65): p+=window(.58*math.sin(a),-.58*math.cos(a),1.05,.085,a)
    p+=window(0,-.585,1.05,.085)
    # watch
    w=[]; disc=lambda pr,seg=72,n=8,sm=False:xf(lathe(pr,seg,n,sm),(0,0,0),(pi/2,0,0))
    w.append(P(disc([(0,-.14),(.50,-.14),(.62,-.09),(.66,0),(.62,.09),(.58,.13),(.545,.12),(.54,.085),(0,.085)],80,8),BR,.22,1)); w.append(P(disc([(0,.088),(.54,.088)],64,8),lambda co:mixc(C('#fff3d6'),C('#ffe0a0'),smooth(.2,.54,np.hypot(co[:,0],co[:,2]))),.35,0,.42))
    for i in range(12): a=i/12*tau; L=.09 if i%3==0 else .05; w.append(P(box(.026 if i%3==0 else .016,.012,L,(.45*math.sin(a),-.094,.45*math.cos(a)),.003,(0,a,0)),'#3a2a3a',.5))
    w.append(P(lathe([(.0,.64),(.075,.64),(.075,.72),(.055,.73),(.09,.75),(.09,.83),(.06,.86),(0,.86)],28,8,False),BR,.22,1))
    t=grid(lambda u,v:((.13+.018*np.cos(v*tau))*np.cos(u*tau),.018*np.sin(v*tau),.93+(.13+.018*np.cos(v*tau))*np.sin(u*tau)),36,10,True,True); w.append(P(t,BR,.22,1))
    for q in w: xf(q,(0,-.05,2.02))
    p+=w
    for s in(-1,1): p.append(P(tube([(s*.44,-.05,1.40),(s*.62,-.05,1.52),(s*.60,-.05,1.72)],.04,12,20),BR,.25,1))
    pts=[(.09,-.05,2.95),(.40,.10,2.85),(.72,.25,2.1),(.80,.30,1.2),(.86,.1,.4),(.80,-.35,.05),(.55,-.80,.03)]; s=spline(pts)
    for i,t_ in enumerate(np.linspace(0,1,46)):
        q=s(t_); ln=grid(lambda u,v:((.040+.011*np.cos(v*tau))*np.cos(u*tau),.011*np.sin(v*tau),(.05+.011*np.cos(v*tau))*np.sin(u*tau)),12,6,True,True); p.append(P(xf(ln,tuple(q),(0,0,(i%2)*pi/2)),BR,.25,1))
    return p+[stone(.62,-.62,.1),stone(-.66,-.55,.14,.1,s=3)]+barnacles(10,.76,8)
add('clock_tower',clock(),dist=1.0)
def hand(L,w,a): return P(xf(box(w,.012,L,(0,0,L*.42),.004),(0,0,0),(0,a,0)),'#3a2a3a',.4)
add('clock_hour',[hand(.28,.040,0)],ao=0).location=(0,-.158,2.02)
add('clock_minute',[hand(.42,.026,0),P(ball(.035,nu=14,nv=10),'#ff5c4d',.3)],ao=0).location=(0,-.172,2.02)
# ---- 11 Sandcastle (3x3)
def castle():
    S=lambda co:mixc(C('#e8bf86'),C('#ffe6b8'),smooth(0,2.6,co[:,2])+.25*nz(co,3)); p=[]
    def tower(x,y,r,h,roof,ch=1.0):
        q=[P(xf(jitter(lathe([(r*1.12,0),(r*1.05,.08),(r,.3*h),(r*.96,h*.86),(r*1.14,h*.92),(r*1.14,h),(r*.9,h),(0,h*.98)],32,40,True),.012,9,x),(x,y,0)),S,.95)]
        for i in range(8): a=i/8*tau; q.append(P(box(r*.34,r*.26,r*.32,(x+r*1.0*math.cos(a),y+r*1.0*math.sin(a),h+r*.12),.02,(0,0,a+pi/2)),S,.95))
        def cone(u,v):
            a=u*tau; R=(r*.94)*(1-v)**.85; k=1+.07*np.cos(a*1+v*26); return x+R*k*np.cos(a),y+R*k*np.sin(a),h+.02+v*ch
        c1,c2=C(roof[0]),C(roof[1]); q.append(P(grid(cone,36,44,cu=True),lambda co:mixc(c1,c2,.5+.5*np.sin(np.arctan2(co[:,1]-y,co[:,0]-x)+(co[:,2]-h)/ch*26)),.4))
        q.append(P(tube([(x,y,h+ch*.95),(x,y,h+ch+.28)],.012,6,4),BR,.3,1)); fl=grid(lambda u,v:(x+u*.26,y+.025*np.sin(u*7),h+ch+.27-.14*v*(1-u*.0)+.02*np.sin(u*6)-(v-.5)*0-.0),12,4); q.append(P(fl,'#ff5c4d',.7,0,0,lambda co:np.clip((co[:,0]-x)*.6,0,.2)))
        return q
    coral=('#ff7f6b','#ffd0b0'); teal=('#2f9aa3','#a8ecdc'); vio=('#8a6fe0','#dcccff')
    p+=tower(0,.35,.55,2.05,coral,1.25)+tower(-.98,-.62,.34,1.15,teal,.85)+tower(.98,-.62,.34,1.15,teal,.85)+tower(-.95,.85,.30,1.5,vio,.8)+tower(.95,.85,.30,1.5,vio,.8)
    for x,y,sx,sy in((0,-.68,1.6,.24),(-.98,.12,.24,1.3),(.98,.12,.24,1.3),(0,.92,1.6,.24)):
        p.append(P(jitter(box(sx,sy,.78,(x,y,.39),.03,cuts=6),.012,8),S,.95)); L=max(sx,sy)
        for i in range(int(L/.24)):
            t=-L/2+.12+i*.24; p.append(P(box(.12,.12,.12,(x+(t if sx>sy else 0),y+(t if sy>sx else 0),.83),.018),S,.95))
    p.append(P(jitter(lathe([(.86,0),(.80,.28),(.70,.62),(.62,1.1),(0,1.15)],40,20),.02,5,2),S,.95)); xf(p[-1],(0,.35,0))
    gate=scallop(.46,'#ff9db0','#fff0e6',11,.26); p.append(xf(gate,(0,-.80,.48))); p+=door(0,-.815,0,.40,.56,0,'#7a4a2e')
    for a,z in((-.5,1.45),(.5,1.45),(0,1.62)): p+=window(.565*math.sin(a),.35-.565*math.cos(a),z,.085,a)
    for x in(-.98,.98): p+=window(x,-.965,.72,.07)
    for x in(-.50,.50): p+=window(x,-.80,.42,.07)
    for i in range(12): a=i*.9; x=random.uniform(-1.3,1.3); y=-1.12+random.uniform(-.12,.1); p.append(stone(x,y,random.uniform(.05,.10),s=i,c=('#cfc4ae','#ffb0a0','#a8d8d0')[i%3]))
    p+=[star(.13,.035,'#ff7f6b')]; xf(p[-1],(.62,-.82,.66)); p+=[ctube(-1.32,-.9,.34,.055,'#ff7f8e','#ffd6d0'),ctube(-1.40,-.78,.24,.045,'#ff7f8e','#ffd6d0'),ctube(1.36,-.85,.30,.055,'#ffb03a','#ffe9a8')]
    return p
add('castle',castle(),dist=1.1)
# ---- Decor
def cfan(col,tip,seed):
    rn=random.Random(seed); p=[P(jitter(ball(1,(0,0,.02),(.16,.12,.07),18,10),.03,5),'#a89a96',.9)]
    def br(x,z,a,L,r,d):
        x2=x+math.sin(a)*L; z2=z+math.cos(a)*L; y=.03*math.sin(z*9+seed); y2=.03*math.sin(z2*9+seed)
        p.append(P(tube([(x,y,z),((x+x2)/2+.01,(y+y2)/2,(z+z2)/2),(x2,y2,z2)],lambda t:r*(1-.28*t),7,5),grad(col,tip,.1,.85),.6,0,0,lambda co:np.clip(co[:,2]*.28,0,.3)))
        if d: 
            for s in((-1,1) if d<5 else(-1,0,1)): br(x2,z2,a+s*rn.uniform(.26,.46),L*rn.uniform(.74,.88),r*.74,d-1)
        else: p.append(P(ball(r*1.1,(x2,y2,z2),nu=8,nv=6),tip,.6,0,.05,.2))
    br(0,.02,0,.20,.034,5); return p
add('coral_fan',cfan('#e0386c','#ffb3c4',2))
def ctubes():
    p=[P(jitter(ball(1,(0,0,.03),(.30,.26,.10),22,12),.05,4),'#9a8f98',.9)]
    for i in range(9): a=i*2.4; r=.21*math.sqrt(i/9); p.append(ctube(r*math.cos(a),r*math.sin(a),random.uniform(.25,.70)*(1.25-r*2.2),random.uniform(.05,.075),'#ff8a1f','#ffe27a'))
    return p
add('coral_tube',ctubes())
def brain():
    o=ball(.30,(0,0,.14),(1,1,.86),110,70); c=cos(o); n=c-np.array([0,0,.14]); n/=np.linalg.norm(n,axis=1)[:,None]+1e-9
    w=np.sin(9*nz(c,3.4)+11*nz(c,2.2,5)); setcos(o,c+n*(w*.014)[:,None]); return [P(o,mixc(C('#5b46b8'),C('#c9b0ff'),smooth(-.6,.6,w)),.6)]+[P(jitter(ball(1,(.24,-.16,.05),(.12,.11,.085),18,12),.02,5),'#6fd0c0',.7)]
add('coral_brain',brain())
add('seagrass',[blade(random.uniform(-.26,.26),random.uniform(-.24,.24),random.uniform(.3,.72),random.uniform(.018,.03),'#1d7f63','#9fe676',random.uniform(0,3),i) for i in range(26)])
def anem():
    p=[P(lathe([(.17,0),(.14,.10),(.19,.20),(.15,.215),(0,.19)],24,16),'#8a4fd0',.5)]
    for i in range(42):
        a=i*2.4; r=.16*math.sqrt(i/42); k=1+r*3; p.append(P(tube([(r*math.cos(a),r*math.sin(a),.18),(r*k*1.3*math.cos(a),r*k*1.3*math.sin(a),.30),(r*k*1.9*math.cos(a+.2),r*k*1.9*math.sin(a+.2),.42-r*.4)],lambda t:.017*(1-.3*t)+.008*smooth(.85,1,t),7,9),grad('#ff7fc0','#fff0b8',.25,.42),.4,0,lambda co:.15*smooth(.33,.42,co[:,2]),lambda co:np.clip((co[:,2]-.15)*.9,0,1)))
    return p
add('anemone',anem())
def marbles():
    p=[]
    for (x,y,r,a,b) in((-.13,.06,.20,'#2f7fff','#dff6ff'),(.17,-.02,.15,'#ff9a1f','#fff3c0'),(-.02,-.24,.11,'#35c98a','#eafff0')): p.append(P(ball(r,(x,y,r*.93),nu=40,nv=28),lambda co,x=x,y=y,r=r,a=a,b=b:mixc(C(a),C(b),smooth(-.1,.5,np.sin((co[:,0]-x)/r*3+np.sin((co[:,2]-r)/r*4)*1.6+(co[:,1]-y)/r*2))),.04))
    return p
add('marbles',marbles())
def button():
    o=lathe([(0,.035),(.26,.035),(.30,.06),(.36,.065),(.385,.04),(.37,.01),(.32,0),(0,0)],48,40); p=[P(o,'#ffb9c4',.35)]
    for x in(-1,1):
        for y in(-1,1): p.append(P(ball(1,(x*.08,y*.08,.036),(.034,.034,.007),12,8),'#7a3f52',.7))
    p.append(P(tube([(-.08,-.08,.045),(0,0,.056),(.08,.08,.045)],.012,6,8),'#ff5c4d',.8)); p.append(P(tube([(-.08,.08,.045),(0,0,.064),(.08,-.08,.045)],.012,6,8),'#ff5c4d',.8)); return p
add('button_path',button())
def rock(s,sc,c1='#6f7f8c',c2='#b9c6c4'):
    o=ball(1,(0,0,.3),sc,44,30); jitter(o,.30,1.3,s); jitter(o,.07,5,s); return o
def rk(n,s,sc):
    o=rock(s,sc); p=[P(o,lambda co:mixc(mixc(C('#5f6f80'),C('#a9b4b4'),.5+nz(co,2.2,s)),C('#6fb59a'),smooth(.45,1.0,co[:,2]+.4*nz(co,3,s))*.7),.92)]
    return p
add('rock_a',rk('a',3,(.62,.5,.55))); add('rock_b',rk('b',11,(.42,.40,.85))); add('rock_c',rk('c',23,(.8,.55,.35)))
add('starfish',[xf(star(.20,.045,'#ff8a5c'),(0,0,.03),(pi/2,0,.3))])
add('spiral_shell',[P(xf(grid(lambda u,v:(((.13*(1-u))+ (.10*(1-u)+.004)*np.cos(v*tau))*np.cos(u*5*tau),((.13*(1-u))+(.10*(1-u)+.004)*np.cos(v*tau))*np.sin(u*5*tau),.42*u+(.10*(1-u)+.004)*np.sin(v*tau)),150,12,cv=True),(0,0,.12),(1.25,0,.5)),lambda co:mixc(C('#ffcfa8'),C('#fff6ea'),.5+.5*np.sin(co[:,0]*40)),.3)])
# ---- The Citrus tree, four ages on a coral-stone isle
def isle():
    p=[P(jitter(lathe([(0,.42),(.45,.42),(.72,.36),(.92,.18),(1.02,0)],56,28),.12,2.2),lambda co:mixc(C('#7f8f94'),C('#c4d0c4'),smooth(0,.45,co[:,2]+.12*nz(co,3))),.9),P(jitter(ball(1,(0,0,.40),(.50,.50,.10),32,10),.03,5),'#5f3f2c',.95)]
    for i in range(16): a=i/16*tau; p.append(P(jitter(ball(1,(.55*math.cos(a),.55*math.sin(a),.43),(.10,.085,.07),14,9),.02,6,i),('#ffd9c0','#ffc0b0','#f4ead8')[i%3],.7))
    for i in range(12): a=i*2.1; p.append(xf(blade(0,0,random.uniform(.2,.4),.022,'#1d7f63','#9fe676',i,i),(.85*math.cos(a),.85*math.sin(a),.12)))
    return p
add('tree_isle',isle())
def leaf(loc,yaw,pitch,L,W,ca,cb,sway):
    o=grid(lambda u,v:(u*L,(v-.5)*2*W*np.sin(pi*np.clip(u,.04,.97)**.8),.15*L*np.sin(u*pi)+np.abs(v-.5)*W*.7),5,2); xf(o,(0,0,0),(0,-pitch,yaw)); xf(o,loc); return P(o,mixc(C(ca),C(cb),random.random()),.38,0,.03,sway)
def tree(H,nb,nl,spread,L,blossom=0,seed=1):
    rn=random.Random(seed); random.seed(seed); z0=.42; tr=[(0,0,z0-.08),(.10*H*.3,.03,z0+H*.22),(-.09*H*.4,-.02,z0+H*.48),(.02,.0,z0+H*.72)]; r0=.045+.055*H*.55
    def bark(co): return mixc(C('#5e3b28'),C('#b07f55'),.5+.5*np.sin(np.arctan2(co[:,1],co[:,0])*7+co[:,2]*9)*.8)
    o=tube(tr,lambda t:r0*(1.35*(1-t)**2.5+.75-.25*t),16,40); p=[P(o,bark,.85)]; tips=[]
    if H>1:
        for i in range(6): a=i/6*tau+.3; p.append(P(tube([(0,0,z0+.12),(.16*math.cos(a),.16*math.sin(a),z0+.05),(.34*math.cos(a+.3),.34*math.sin(a+.3),z0-.06)],lambda t:r0*.6*(1-.7*t),8,10),bark,.85))
    for i in range(nb):
        a=i*2.399; e=rn.uniform(.25,1.1); b=np.array([.02,0,z0+H*rn.uniform(.45,.72)]); d=np.array([math.cos(a)*math.cos(e),math.sin(a)*math.cos(e),math.sin(e)])*spread*rn.uniform(.65,1)
        m=b+d*.5+np.array([0,0,.10*spread]); t=b+d+np.array([0,0,.12*spread]); p.append(P(tube([b,m,t],lambda t:r0*.42*(1-.75*t),8,12),bark,.85)); tips.append(t); tips.append(m)
    tips.append(np.array([.02,0,z0+H*.86])); 
    for i in range(nl):
        c=tips[i%len(tips)]; v=np.array([rn.gauss(0,1),rn.gauss(0,1),rn.gauss(0,.8)]); v/=np.linalg.norm(v); R=spread*rn.uniform(.18,.42); q=c+v*R; top=(q[2]-z0)/H
        ca,cb=('#1f7a48','#4fae4a') if top<.8 else('#4fae4a','#b4e05a')
        p.append(leaf(tuple(q),math.atan2(v[1],v[0])+rn.uniform(-.6,.6),rn.uniform(-.5,.7),L*rn.uniform(.75,1.25),L*.36,ca,cb,.10+.25*rn.random()))
    for i in range(blossom):
        c=tips[i%len(tips)]; v=np.array([rn.gauss(0,1),rn.gauss(0,1),rn.gauss(.2,.8)]); v/=np.linalg.norm(v); q=c+v*spread*.46
        for k in range(5): b=k/5*tau; p.append(P(ball(1,(q[0]+.036*math.cos(b),q[1]+.036*math.sin(b),q[2]),(.030,.030,.013),8,6),'#fffaf2',.5,0,.16,.2))
        p.append(P(ball(.018,tuple(q+np.array([0,0,.012])),nu=8,nv=6),'#ffc83a',.5,0,.4,.2))
    return p
sd=[P(ball(1,(0,0,.52),(.09,.09,.13),20,14),'#ffd9a0',.4,0,.35)]; add('tree_0',sd)
sp=[P(tube([(0,0,.42),(.02,0,.58),(0,.01,.74)],lambda t:.022-.008*t,8,12),'#6fae4a',.6)]+[leaf((0,.01,.72),a,.55,.24,.075,'#4fae4a','#b4e05a',.2) for a in(.4,3.4)]+[leaf((.01,0,.60),a,.35,.15,.05,'#4fae4a','#b4e05a',.2) for a in(1.9,5.0)]; add('tree_1',sp)
add('tree_2',tree(1.15,5,150,.42,.17,seed=3),dist=.5,angle=60); add('tree_3',tree(2.1,8,560,.88,.22,seed=5),dist=.7,angle=60); add('tree_4',tree(2.5,9,640,1.05,.23,60,seed=8),dist=.8,angle=60)
export('city.glb',OBS)
# ------------------------------------------------------------------ TABLE PROPS
reset(); OBS=[]
def book(w,d,h,z,col,rot,x=0,y=0):
    q=[P(box(w,d,h*.14,(0,0,h*.07),.03),col,.6),P(box(w,d,h*.14,(0,0,h*.93),.03),col,.6),P(box(.09,d,h,(-w/2+.04,0,h/2),.03),col,.6),P(box(w*.96,d*.95,h*.74,(.02,0,h/2),.01,cuts=4),lambda co:mixc(C('#f2e2c4'),C('#d8c09a'),.5+.5*np.sin(co[:,2]*160)),.9),P(box(.10,d*.08,h*1.005,(-w/2+.038,d*.3,h/2),.03),BR,.4,.8),P(box(.10,d*.08,h*1.005,(-w/2+.038,-d*.3,h/2),.03),BR,.4,.8)]
    for o in q: xf(o,(x,y,z),(0,0,rot))
    return q
add('books',book(3.4,4.6,.62,0,'#8f3b34',.10)+book(3.1,4.2,.50,.62,'#2f6f78',-.12)+book(2.8,3.9,.44,1.12,'#d99a3a',.22),dist=1.5)
mg=[P(lathe([(0,.0),(.80,.0),(.86,.06),(.88,.5),(.90,1.9),(.92,1.98),(.84,1.98),(.80,1.7),(0,1.62)],64,60),lambda co:mixc(C('#3d7f8a'),C('#f3e6cf'),smooth(1.25,1.35,co[:,2]+.06*np.sin(np.arctan2(co[:,1],co[:,0])*5)+.03*np.sin(np.arctan2(co[:,1],co[:,0])*11))),.25),P(tube([(.84,0,1.6),(1.35,0,1.6),(1.45,0,1.0),(1.25,0,.5),(.84,0,.45)],.12,16,40),'#3d7f8a',.25),P(ball(1,(0,0,1.66),(.83,.83,.03),40,8),'#5a3420',.15)]; add('mug',mg,dist=1.5)
tin=[P(lathe([(0,0),(.78,0),(.80,.03),(.80,2.0),(.78,2.03),(0,2.03)],64,5,False),lambda co:C('#ff9a3a'),.4,.2)]
tin=[P(grid(lambda u,v:(.80*np.cos(u*tau),.80*np.sin(u*tau),.02+2.0*v),96,80,cu=True),lambda co:mixc(mixc(C('#ffb52e'),C('#e8472b'),smooth(.62,.64,co[:,2])*smooth(1.50,1.48,co[:,2])),C('#fff3d8'),smooth(.33,.31,np.hypot(np.arctan2(co[:,0],-co[:,1])*.8,co[:,2]-1.06))),.4),P(lathe([(0,2.02),(.80,2.02),(.84,2.03),(.84,2.30),(.80,2.34),(0,2.34)],64,5,False),'#2f7f86',.35),P(lathe([(.80,.0),(.83,.02),(.80,.05)],64,8),'#dfe4e8',.25,1)]
fsh=P(xf(ball(1,sc=(.17,.02,.11),nu=24,nv=14),(-.02,-.805,1.06)),'#ff7a1a',.4); tl=P(make([(.12,-.81,1.06),(.27,-.79,1.17),(.23,-.80,1.06),(.27,-.79,.95)],[(0,1,2),(0,2,3)]),'#ff7a1a',.4); tin+=[fsh,tl,P(ball(.018,(-.11,-.826,1.09),nu=8,nv=6),'#2a1512',.2)]; add('food_tin',tin,dist=1.5)
def plant():
    p=[P(lathe([(0,0),(.62,0),(.70,.1),(.86,1.1),(.94,1.12),(.94,1.32),(.86,1.34),(.80,1.2),(0,1.15)],48,60),'#d9764f',.8),P(ball(1,(0,0,1.18),(.80,.80,.06),30,8),'#4a3022',.95)]
    for i in range(22):
        a=i*2.4; e=.5+.75*(i/22); L=random.uniform(1.4,2.2); tip=np.array([math.cos(a)*math.cos(e)*L,math.sin(a)*math.cos(e)*L,1.2+math.sin(e)*L]); p.append(P(tube([(0,0,1.15),tuple(tip*[.4,.4,.62]+[0,0,.35]),tuple(tip)],.028,6,12),'#5f9a4a',.6))
        o=grid(lambda u,v:(u*.85,(v-.5)*2*.34*np.sin(pi*np.clip(u,.03,.97)**.65),-.35*u*u+np.abs(v-.5)*.12),12,6); xf(o,(0,0,0),(0,-.1,a)); xf(o,tuple(tip)); p.append(P(o,grad('#2c7a45','#7cc05a',tip[2]-.4,tip[2]+.1),.4,0,0,.04))
    return p
add('plant',plant(),dist=1.5)
export('props.glb',OBS)
