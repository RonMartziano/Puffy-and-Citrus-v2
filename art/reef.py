"""The open water round the town: big soft shapes for the middle and far distance. Built to read as silhouettes, so few parts and clear colour."""
import sys,os; sys.path.insert(0,os.path.dirname(__file__))
from kit import *
reset(); random.seed(21); np.random.seed(21); OBS=[]
def add(n,p,**k): k.setdefault('dist',1.2); OBS.append(done('reef_'+n,p,**k)); return OBS[-1]
def boulder(loc,sc,seed,lo,hi,crust=None,h=1.6):
    b=ball(1,(0,0,0),sc,44,30); c=cos(b); n=c/np.maximum(np.linalg.norm(c,axis=1),1e-6)[:,None]; c+=n*(.16*min(sc)*nz(c,1.5/max(sc),seed))[:,None]; setcos(b,c); xf(b,loc)
    def col(q):
        k=mixc(C(lo),C(hi),smooth(0,h,q[:,2]+.12*nz(q,2,seed)))
        return mixc(k,C(crust),smooth(.02,.10,nz(q,2.6,seed+4))*smooth(h*.35,h*.7,q[:,2])*.9) if crust else k
    return P(b,col,.85)
def pile(rows,lo,hi,crust,seed,h): return [boulder((x,y,z),(a,b,c),seed+i*3,lo,hi,crust,h) for i,(x,y,z,a,b,c) in enumerate(rows)]
TALL=[(0,0,.7,1.15,1.0,1.0),(.25,.05,2.0,.92,.85,.95),(-.05,0,3.1,.72,.68,.80),(.12,0,4.0,.46,.44,.55),(-1.25,.1,.45,.75,.7,.75)]
WIDE=[(0,0,.55,1.7,1.1,.95),(1.5,.1,.35,1.0,.8,.65),(-1.55,.05,.45,1.0,.8,.8),(-.3,.1,1.35,1.0,.8,.6)]
def arch(lo,hi,crust,seed):
    pts=[(-2.0,0,-.2),(-1.9,0,1.4),(-1.2,0,2.7),(.1,0,3.15),(1.3,0,2.6),(1.85,0,1.3),(1.9,0,-.2)]
    t=tube(pts,lambda t:.62+.16*math.sin(t*9+seed)+.25*abs(t-.5),26,60); c=cos(t); setcos(t,c+.16*np.array([noise.noise_vector(Vector(p)*1.1+Vector((seed,0,0))) for p in c]))
    return [P(t,lambda q:mixc(mixc(C(lo),C(hi),smooth(0,3.2,q[:,2])),C(crust),smooth(.05,.14,nz(q,2.2,seed))*smooth(1.6,2.6,q[:,2])*.9),.85),boulder((-2.5,.1,.3),(.8,.7,.6),seed+2,lo,hi,None,3.2),boulder((2.5,0,.3),(.7,.6,.55),seed+5,lo,hi,None,3.2)]
for n,(lo,hi,cr) in {'reef':('#5b5a9a','#b7a2dc','#ff9fb4'),'moss':('#4d6f6a','#a9c9a0','#8fcf5f'),'sun':('#a8705c','#f2c39a','#ffe2b0')}.items():
    add('tall_'+n,pile(TALL,lo,hi,cr,3,4.2),ao=.5); add('wide_'+n,pile(WIDE,lo,hi,cr,9,1.9),ao=.5); add('arch_'+n,arch(lo,hi,cr,4),ao=.5)
# ribbons that reach for the light
def ribbon(x,y,L,w,a,seed,c0,c1):
    rn=random.Random(seed); ph=rn.random()*6; q=.35*rn.uniform(.6,1.2)
    o=grid(lambda u,v:(x+math.cos(a)*(v-.5)*w*np.sin(np.clip(u*.93+.07,0,1)*pi)**.5*(1+.18*np.sin(u*26+(v>.5)*2))+q*u*np.sin(u*3.2+ph),y+math.sin(a)*(v-.5)*w*np.sin(np.clip(u*.93+.07,0,1)*pi)**.5+q*.6*u*np.cos(u*2.6+ph),u*L),40,4)
    return P(o,grad(c0,c1,0,L),.55,0,0,lambda q_:np.clip(q_[:,2]/L,0,1)**1.4)
for n,c0,c1 in(('kelp','#2c7f63','#b6d94c'),('kelp_pink','#8a3f8f','#ff9ec0')):
    rn=random.Random(5); add(n,[ribbon(rn.uniform(-.7,.7),rn.uniform(-.4,.4),rn.uniform(2.6,4.6),rn.uniform(.30,.44),rn.uniform(-.6,.6),i+7,c0,c1) for i in range(7)],ao=0,angle=180)
# a family of tubes
t=[]
for i,(x,y,h,r) in enumerate([(0,0,2.6,.42),(.75,.1,1.9,.36),(-.72,.15,1.6,.34),(.35,-.5,1.2,.30),(-.4,-.45,.9,.26)]):
    o=lathe([(r*.8,0),(r*.86,h*.4),(r*1.05,h*.9),(r*1.10,h),(r*.92,h+.06),(r*.72,h-.05),(r*.6,h*.6),(0,h*.55)],36,34,ripple=lambda a,v:1+.05*np.cos(a*9)*(v<.6)); xf(o,(x,y,-.05),(.08*(i%3-1),.10*x,0))
    t.append(P(o,grad(*[('#c2447f','#ffa9c4'),('#e2703a','#ffd08a'),('#7a4fc0','#d4b0ff')][i%3],0,h),.7))
add('tubes',t,ao=.55)
# plates of table coral on one stalk
t=[]
for i,(x,z,r) in enumerate([(0,1.7,1.35),(.55,1.05,.9),(-.65,.75,.8)]):
    t+=[P(xf(lathe([(0,.02),(r*.6,.05),(r,.16),(r*1.02,.20),(r*.95,.21),(r*.5,.13),(0,.12)],48,26,ripple=lambda a,v:1+.05*np.sin(a*7+i)+.02*np.sin(a*17)),(x,0,z)),grad('#d9603f','#ffc48a',z,z+.2),.75),P(tube([(x*.2,0,-.1),(x*.5,0,z*.6),(x,0,z+.08)],lambda q:.22-.05*q,16,16),'#b8503f',.8)]
add('plates',t,ao=.5)
# Nan's jetty, side on: a long walkway on slim legs, with a ladder, a life ring and a lantern somebody still lights
wood=lambda q:mixc(mixc(C('#8a5f40'),C('#cf9f6c'),.5+.5*np.sin(np.arctan2(q[:,1],q[:,0])*8+nz(q,2)*3)),C('#58a874'),smooth(1.6,.1,q[:,2]+.5*nz(q,2.5)))
H=6.6
def post(x,y,h=H,r=.17,tilt=0): return [xf(P(lathe([(0,-.4),(r*1.15,-.4),(r,h*.5),(r*.92,h),(0,h)],16,50,False),wood,.85),(x,y,0),(0,tilt,0))]
def rail(a,b,r=.075): return P(tube([a,tuple((np.array(a)+np.array(b))/2),b],r,8,10),'#a87850',.85)
j=[]
for k,x in enumerate((3.6,.4,-2.8,-6.0,-9.2)):
    j+=post(x,0,H+(.95 if k%2==0 else 0),tilt=.02*(-1)**k)+post(x,1.7,H,tilt=-.015)
    if k%2==0: j.append(P(ball(1,(x+.02*H*(-1)**k,0,H+.98),(.23,.23,.13),18,12),'#fff3dc',.6))
for a,b in((.4,3.6),(-6.0,-2.8)): j+=[rail((a,-.02,1.9),(b,-.02,H-.9)),rail((b,-.02,1.9),(a,-.02,H-.9))]
for i in range(29): j.append(xf(P(box(.42,2.5,.13,(0,0,0),.04),lambda q,i=i:mixc(C('#a87850'),C('#e0b27c'),.5+.45*math.sin(i*2.7)),.85),(4.0-i*.49,.85,H+.06+.03*math.sin(i*1.9)),(0,.03*math.sin(i*3.1),.04*math.sin(i*2.3))))
j.append(P(box(14,.13,.24,(-2.8,-.05,H-.16),.04),'#96694a',.85))
for s_ in(-.36,.36): j.append(P(tube([(2.0+s_,-.42,.9),(2.0+s_,-.42,3.6),(2.0+s_,-.36,H+.5)],.055,8,20),'#e0b27c',.85))
for k in range(9): j.append(P(box(.78,.09,.09,(2.0,-.42,1.2+k*.62),.03),'#e0b27c',.85))
R_=[(-1.2+.50*math.cos(a),-.30,H-1.25+.50*math.sin(a)) for a in np.linspace(0,tau,49)]
j+=[P(tube(R_,.15,12,48),lambda q:np.where((np.floor((np.arctan2(q[:,2]-(H-1.25),q[:,0]+1.2)/tau+.0625)*8)%2==0)[:,None],C('#ff6b5e'),C('#fff6e6')),.5),P(tube([(-1.2,-.2,H-.7),(-1.2,-.12,H-.3),(-1.2,0,H)],.035,6,8),'#f3e2b4',.9)]
j+=[P(tube([(3.72,0,H+.7),(4.25,0,H+.95),(4.62,0,H+.55)],.045,8,16),'#5a4a5c',.5),P(lathe([(0,0),(.17,0),(.22,.12),(.22,.40),(.15,.52),(0,.56)],20,10),'#ffe08a',.3)]
xf(j[-1],(4.62,0,H-.02)) if not isinstance(j[-1],tuple) else None
add('jetty',j,ao=.35)
# one of the eleven boxes
def crate(x,y,z,s,a,lid=True):
    q=[P(box(s,s*.8,s*.72,(0,0,s*.36),.03),lambda q_:mixc(C('#c98f5c'),C('#edc48c'),.5+.35*nz(q_,3,x)),.9),P(box(s*1.01,s*.12,s*.735,(0,0,s*.36),.01),'#f6e2b4',.7)]
    if lid: q+=[P(box(s*.5,s*.3,.03,(-s*.27,-s*.42,s*.70),.01,(-.7,0,0)),'#e2b27a',.9),P(box(s*.5,s*.3,.03,(s*.27,-s*.42,s*.70),.01,(-.7,0,0)),'#e2b27a',.9)]
    h=[P(ball(s*.07,(sx*s*.05,-s*.405,s*.40),(1,.3,1),16,12),RED,.6) for sx in(-1,1)]+[P(xf(lathe([(0,0),(s*.115,s*.12),(0,s*.13)],20,6,False),(0,-s*.405,s*.27),(0,0,0),(1,.2,1)),RED,.6)]
    return move(q+h,(x,y,z),(.05,.06*a,a))
add('boxes',crate(0,0,-.08,1.3,.25)+crate(1.45,.25,-.15,1.05,-.5)+crate(.35,.1,.85,.9,-.15),ao=.55)
# pond: leaves on the surface, far overhead, and their stems
def pad(x,y,z,r,a,col=('#2f8a4a','#8fd05a'),fl=False):
    o=[P(grid(lambda u,v:(x+r*v*np.cos(a+.2+u*5.88),y+r*v*np.sin(a+.2+u*5.88),z+.05*r*v*v+.03*r*np.sin(u*40)*v**3),48,8),lambda q:mixc(C(col[1]),C(col[0]),smooth(0,r,np.hypot(q[:,0]-x,q[:,1]-y))),.6),
       P(tube([(x,y,z),(x+.25,y,z*.66),(x-.2,y+.1,z*.33),(x*.8,y,-.1)],.055,8,40),grad('#5f8f3f','#a9cf6a',0,z),.7,0,0,lambda q:.25*np.sin(np.clip(q[:,2]/z,0,1)*pi))]
    return o+(flower(x+r*.2,y,z+.12,.8,'#ffd3e4','#ff7fb0',n=9,layers=2) if fl else [])
add('lilies',pad(0,0,10,2.2,.4)+pad(2.6,.9,10.3,1.5,2)+pad(-2.3,1.2,9.6,1.7,4.1)+pad(.6,2.6,10.6,1.3,5),ao=0,angle=180)
r=[]; rn=random.Random(3)
for i in range(11):
    x,y,h=rn.uniform(-1.3,1.3),rn.uniform(-.6,.6),rn.uniform(5,9); lx=rn.uniform(-.5,.5); r.append(P(tube([(x,y,-.1),(x+lx*.4,y,h*.5),(x+lx,y,h)],lambda t:.085-.03*t,10,30),grad('#4c7a3c','#b4cf6a',0,h),.7,0,0,lambda q,h=h:.25*np.clip(q[:,2]/h,0,1)**2))
    if i%3==0: r.append(P(ball(1,(x+lx,y,h),(.17,.17,.6),16,14),'#7a4a2c',.95,0,0,.25))
add('reeds',r,ao=0)
# bay: somebody's rowing boat, retired
def hull(u,v):
    x=(u-.5)*4.2; w=.80*np.sin(np.clip(u*.94+.06,0,1)*pi)**.6; a=(v-.5)*pi*1.02; return x,w*np.sin(a),.95-.86*np.cos(a)*np.sin(np.clip(u*.9+.09,0,1)*pi)**.35+.22*(2*u-1)**2
h=mod(grid(hull,48,24),'SOLIDIFY',thickness=.09); bt=[P(h,lambda q:mixc(C('#f7efe0'),C('#3f8fc4'),(np.floor(q[:,2]*5.2)%2==0)*1.),.7)]
bt+=[P(box(.34,1.36,.07,(x,0,.70),.02),'#c79a68',.8) for x in(-.9,.35)]+[P(tube([(-1.9,-.55,1.2),(.9,-1.35,.05)],.045,10,10),'#c79a68',.8),P(box(.55,.2,.05,(1.1,-1.42,.04),.03,(0,0,-.3)),'#e8432b',.7)]
move(bt,(0,0,-.12),(.32,.10,.2)); add('rowboat',bt,ao=.5)
export('reef.glb',OBS)
