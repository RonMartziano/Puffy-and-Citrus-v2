"""Shared pieces for the campaign packs (garden.py, shore.py, friends.py)."""
from lib import *
BR='#e2a53c'; CR='#fff3dc'; RED='#e8432b'; BLU='#2456b8'; LEAF='#4fae4a'
def flat(prof,seg=48,n=8,sm=False,loc=(0,0,0)): return xf(lathe(prof,seg,n,sm),loc,(pi/2,0,0))
def move(parts,loc=(0,0,0),rot=(0,0,0),sc=1):
    for o in parts: xf(o,loc,rot,sc)
    return parts
def door(x,y,w,h,col,z=0,frame='#ffe3b0'):
    d=[P(xf(box(w+.08,.05,h,(0,0,h/2),.02),(x,y,z)),frame,.5),P(flat([(0,-.025),(w/2+.04,-.025),(w/2+.04,.025),(0,.025)],32,6,False,(x,y,z+h)),frame,.5)]
    return d+[P(box(w,.05,h,(x,y-.02,z+h/2),.015),col,.45),P(flat([(0,-.025),(w/2,-.025),(w/2,.025),(0,.025)],32,6,False,(x,y-.026,z+h)),col,.45),P(ball(.018,(x+w*.32,y-.055,z+h*.52),nu=10,nv=8),BR,.25,1)]
def pane(x,y,z,r,ang=0,tilt=0):
    q=[P(flat([(r*.98,-.03),(r*1.25,-.03),(r*1.25,.03),(r*.98,.03)],32,6),BR,.3,1),P(flat([(0,-.008),(r,-.008),(r,.008),(0,.008)],32,6),'#ffdf8a',.3,0,.55),P(box(.016,.022,r*2,(0,-.012,0),.003),BR,.3,1),P(box(r*2,.022,.016,(0,-.012,0),.003),BR,.3,1)]
    return [xf(xf(o,(0,0,0),(tilt,0,0)),(x,y,z),(0,0,ang)) for o in q]
def ringpane(R,z,r,ang,tilt=0): return pane(R*math.sin(ang),-R*math.cos(ang),z,r,ang,tilt)
def stone(x,y,s,seed): return P(jitter(ball(s,(x,y,s*.4),(1,.9,.65),16,10),s*.28,3/s*.3,seed),grad('#6d8288','#b3c8c0',0,s),.8)
def tuft(x,y,h=.3,n=7,seed=0,a='#2f7a3c',b='#9bd65a'):
    o=[]; rn=random.Random(seed)
    for i in range(n):
        t=rn.random()*tau; L=h*rn.uniform(.6,1.1); e=rn.uniform(.15,.5)
        o.append(P(grid(lambda u,v:(x+math.cos(t)*(.03+e*L*u*u)-math.sin(t)*(v-.5)*.05*(1-u*.9),y+math.sin(t)*(.03+e*L*u*u)+math.cos(t)*(v-.5)*.05*(1-u*.9),L*u*(1-.15*u)),7,2),grad(a,b,0,h),.5,0,0,lambda c:np.clip(c[:,2],0,1)*.5))
    return o
def leaf(L,W,ca,cb,loc=(0,0,0),yaw=0,pitch=.3,cup=.18,sway=0):
    l=mod(grid(lambda u,v:(u*L,(v-.5)*2*W*np.sin(pi*np.clip(u,.03,.98)**.8)*(1-.2*u),cup*L*np.sin(u*pi)+np.abs(v-.5)*W*.6),14,6),'SOLIDIFY',thickness=.008)
    xf(l,(0,0,0),(0,-pitch,0)); xf(l,loc,(0,0,yaw)); l0=np.array(loc); a,b=C(ca),C(cb)
    return P(l,lambda co:mixc(a,b,np.linalg.norm(co-l0,axis=1)/L),.5,0,0,sway)
def flower(x,y,z,s,c1,c2,yaw=0,tilt=0,n=5,core='#ffd45a',wide=1.05,layers=1):
    o=[]
    for k in range(layers):
        for i in range(n):
            pt=mod(grid(lambda u,v:(.08*s+.92*s*u,(v-.5)*wide*s*np.sin(pi*np.clip(u*.85+.12,0,1))**.7,(.25+.35*k)*s*u**2+.08*s*np.cos((v-.5)*pi)),9,6),'SOLIDIFY',thickness=.04*s)
            P(pt,lambda q:mixc(C(c2),C(c1),smooth(.12*s,.62*s,np.hypot(q[:,0],q[:,1]))),.55); xf(pt,(0,0,.05*s*k),(0,0,(i+.5*k)/n*tau),1-.22*k); o.append(pt)
    o.append(P(ball(.26*s,(0,0,.08*s),(1,1,.6),16,10),core,.6)); return move(move(o,(0,0,0),(0,tilt,0)),(x,y,z),(0,0,yaw))
def bunting(pts,cols,n=12,size=.09):
    s=spline(pts); o=[P(tube(pts,.008,6,40),CR,.8)]
    for i in range(n):
        t=(i+.5)/n; p=s(t); d=s(t+.01)-s(t-.01); a=math.atan2(d[1],d[0]); f=make([(-size/2,0,0),(size/2,0,0),(0,0,-size*1.25),(-size/2,.006,0),(size/2,.006,0),(0,.006,-size*1.25)],[(0,2,1),(3,4,5),(0,1,4,3),(1,2,5,4),(2,0,3,5)]); o.append(P(xf(f,tuple(p),(0,0,a)),cols[i%len(cols)],.7))
    return o
def terracotta(q): return mixc(C('#b9532f'),C('#e88a5c'),.5+.35*nz(q,6)+.25*np.sin(q[:,2]*60)*.2)
def stripes(a,b,n,ax=0,off=0):
    A,B=C(a),C(b); return lambda q:mixc(A,B,(np.floor(q[:,ax]*n+off)%2==0)*1.)
def boards(w,d,h,n,a,b,loc=(0,0,0),rough=.65):
    return [P(xf(box(w/n+.001,d,h,((i+.5)*w/n-w/2,0,h/2),.004),loc),a if i%2 else b,rough) for i in range(n)]
def pie(a,b,n):
    A,B=C(a),C(b); return lambda q:mixc(A,B,(np.floor(np.arctan2(q[:,1],q[:,0])/tau*n+.5)%2==0)*1.)
