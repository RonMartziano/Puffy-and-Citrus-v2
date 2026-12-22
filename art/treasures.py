"""Lost human things that drift into the tank. Small enough to sit inside a bubble."""
import sys,os; sys.path.insert(0,os.path.dirname(__file__))
from lib import *
reset(); OBS=[]; BR='#e2a53c'
def add(n,p,**k): OBS.append(done(n,p,ground=False,dist=.4,**k))
def flat(prof,seg=64,n=8,sm=False,loc=(0,0,0)): return xf(lathe(prof,seg,n,sm),loc,(pi/2,0,0))
# old brass key: clover bow, collar, bit
key=[]
for a in (0,2.1,4.2): key.append(P(tube([(.115*math.cos(t)+.11*math.cos(a+pi/2),.0,.115*math.sin(t)+.11*math.sin(a+pi/2)+.34) for t in np.linspace(0,tau,17)],.036,12,48),BR,.28,1))
key+=[P(tube([(0,0,.20),(0,0,-.10),(0,0,-.46)],.037,14,12),BR,.28,1),P(xf(lathe([(.035,-.05),(.075,-.03),(.06,0),(.075,.03),(.035,.05)],24,16),(0,0,.15)),BR,.25,1),P(ball(.05,(0,0,-.47),nu=16,nv=12),BR,.28,1)]
for x,z,h in((.10,-.40,.07),(.13,-.29,.06),(.09,-.21,.035)): key.append(P(box(x*1.5,.045,h,(x*.75,0,z),.01),BR,.3,1))
add('tr_key',key)
# ring with a sea-glass stone
r=[P(flat([(.27,-.05),(.315,-.045),(.33,0),(.315,.045),(.27,.05),(.258,0),(.27,-.05)],72,30,True,(0,0,-.08)),'#f0c25a',.2,1)]
gem=lathe([(0,-.13),(.17,.02),(.17,.05),(.11,.11),(0,.11)],8,4,False); r.append(P(xf(gem,(0,0,.33)),grad('#1fb5a8','#c9fff0',.2,.45),.08,0,.35))
for i in range(4): a=i*pi/2+pi/4; r.append(P(tube([(.07*math.cos(a),.07*math.sin(a),.22),(.16*math.cos(a),.16*math.sin(a),.32),(.145*math.cos(a),.145*math.sin(a),.40)],.017,8,10),'#f0c25a',.2,1))
add('tr_ring',r,angle=25)
# worn coin with a fish on it
co=[P(flat([(0,-.045),(.36,-.045),(.40,-.06),(.42,-.035),(.42,.035),(.40,.06),(.36,.045),(0,.045)],72,7),'#d9924a',.35,1)]
for s in(-1,1): co+=[P(ball(1,(-.03,s*.045,.0),(.17,.028,.105),24,12),'#ecb06a',.3,1),P(xf(make([(.12,0,0),(.27,0,.12),(.23,0,0),(.27,0,-.12)],[(0,1,2),(0,2,3)]),(0,s*.056,0)),'#ecb06a',.3,1)]
for i in range(28): a=i/28*tau; co.append(P(ball(.015,(.345*math.cos(a),-.05,.345*math.sin(a)),nu=8,nv=6),'#ecb06a',.3,1))
add('tr_coin',co)
# teaspoon with a shell handle
bowl=grid(lambda u,v:(.145*np.sin(v*pi/2)*np.cos(u*tau),.02-.075*np.cos(v*pi/2),-.26+.20*np.sin(v*pi/2)*np.sin(u*tau)),40,14,cu=True); mod(bowl,'SOLIDIFY',thickness=.018)
sp=[P(bowl,'#dfe6ea',.18,1),P(tube([(0,-.0,-.07),(0,-.035,.10),(0,.0,.30),(0,.02,.40)],lambda t:.026+.018*t,12,28,.6),'#dfe6ea',.18,1),P(xf(ball(1,(0,0,0),(.085,.035,.10),24,14),(0,.02,.45)),'#ffc9bd',.3)]
add('tr_spoon',sp)
# die
di=[P(box(.50,.50,.50,(0,0,0),.075,cuts=2),'#fff3dc',.3)]
def pip(n,ax,sg):
    q={1:[(0,0)],2:[(-1,-1),(1,1)],3:[(-1,-1),(0,0),(1,1)],4:[(-1,-1),(1,1),(-1,1),(1,-1)],5:[(-1,-1),(1,1),(-1,1),(1,-1),(0,0)],6:[(-1,-1),(-1,0),(-1,1),(1,-1),(1,0),(1,1)]}[n]
    for a,b in q:
        p=[0,0,0]; s=[.052]*3; p[ax]=sg*.246; s[ax]=.014; o=[i for i in range(3) if i!=ax]; p[o[0]]=a*.125; p[o[1]]=b*.125; di.append(P(ball(1,p,s,16,10),'#ff5f4a' if n==1 else '#0f5563',.35))
for n,ax,sg in((5,1,-1),(2,1,1),(3,0,1),(4,0,-1),(1,2,1),(6,2,-1)): pip(n,ax,sg)
for o in di: xf(o,(0,0,0),(.35,.25,.5))
add('tr_dice',di)
# toy boat
def hull(u,v):
    x=-.44+.88*u; w=.19*np.sin(pi*np.clip(u*.86+.12,0,1))**.7; a=pi*v; return x,-w*np.cos(a),-.20-.17*np.sin(a)*np.sin(pi*np.clip(u*.8+.12,0,1))**.5+.05*(2*u-1)**2
h=grid(hull,40,20); bo=[P(h,lambda c:mixc(C('#e8472b'),C('#fff3dc'),smooth(-.265,-.255,c[:,2])),.4),P(grid(lambda u,v:(-.44+.88*u,(v-.5)*2*.19*np.sin(pi*np.clip(u*.86+.12,0,1))**.7,-.215+.05*(2*u-1)**2),40,8),'#c98f52',.6)]
bo.append(P(tube([(.02,0,-.22),(.02,0,.46)],.018,10,8),'#8a5a34',.6))
def sail(sx,w,h0,h1):
    return lambda u,v:(.02+sx*(.03+u*w*(1-v)),.10*np.sin(pi*u)*np.sin(pi*np.clip(v*.8+.1,0,1)),h0+(h1-h0)*v)
s1=grid(sail(1,.36,-.13,.42),14,16); mod(s1,'SOLIDIFY',thickness=.010); s2=grid(sail(-1,.28,-.13,.33),14,16); mod(s2,'SOLIDIFY',thickness=.010)
bo+=[P(s1,lambda c:mixc(C('#fff6e6'),C('#2f9aa3'),(np.sin(c[:,2]*34)>.2)*1.),.8,0,.12),P(s2,'#fff6e6',.8,0,.12),P(xf(make([(0,0,.0),(0,0,.09),(-.15,0,.045)],[(0,1,2)]),(.02,0,.38)),'#ff7a14',.6)]
add('tr_boat',bo,angle=50)
export('treasures.glb',OBS)
