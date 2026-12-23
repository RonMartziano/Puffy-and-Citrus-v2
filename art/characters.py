import sys,os; sys.path.insert(0,os.path.dirname(__file__))
from lib import *
reset(); random.seed(4); np.random.seed(4); OBS=[]
def body(ctrl,nu=56,nv=44,n=2.0):
    """ctrl rows: x, z-centre, half-height, half-width (first/last close the surface)"""
    s=spline(ctrl)
    def g(u,v):
        q=s(v); a=u*tau; ca,sa=np.cos(a),np.sin(a); e=2/n
        return q[...,0], np.maximum(q[...,3],0)*np.sign(ca)*np.abs(ca)**e, q[...,1]+np.maximum(q[...,2],0)*np.sign(sa)*np.abs(sa)**e
    return grid(g,nu,nv,cu=True)
def fan(root,a0,a1,ln,rip=.05,side=0,nu=36,nv=22,plane='xz',curl=0,nr=7,lob=lambda u:1):
    """membrane fin: root(u)->(x,y,z), rays sweep a0..a1 (0 = backwards -x, 90 = up)"""
    def g(u,v):
        a=np.radians(a0+(a1-a0)*u); L=ln*lob(u); rx,ry,rz=root(u); w=v**.92
        return rx-np.cos(a)*L*w, ry+side*v*L+rip*np.sin(u*nr*2*pi)*v**1.5+curl*v*v, rz+np.sin(a)*L*w-.10*L*v*v
    ob=grid(g,nu,nv); 
    vv=np.tile(np.linspace(0,1,nv+1),nu+1); uu=np.repeat(np.linspace(0,1,nu+1),nv+1)
    if len(ob.data.vertices)!=len(vv):  # welded roots
        ob=None
    return ob,uu,vv
# ------------------------------------------------------------------ PUFFY
# A ball with paddles and a long soft tail. The face is not modelled: src/materials.js draws it on the skin, so it can look, blink,
# chew and turn towards the player. Colour channels are MASKS so skins are pure uniforms: R=belly blend, G=AO, B=fin-tip gradient
b=body([(.470,0,0,0),(.455,0,.125,.135),(.37,0,.300,.325),(.19,0,.418,.445),(-.02,0,.448,.472),(-.22,0,.385,.400),(-.38,.005,.245,.240),(-.50,.012,.120,.100),(-.57,.02,.075,.050),(-.60,.02,0,0)],80,72)
P(b,lambda co:np.c_[smooth(-.06,-.30,co[:,2]+.05*np.sin(co[:,0]*6)),np.ones(len(co)),np.zeros(len(co))],.42); OBS.append(done('puffy_body',[b],ao=0))
def fin(root,a0,a1,ln,w0=0,**k):
    ob,u,v=fan(root,a0,a1,ln,**k); assert ob, 'root welded'
    ray=.5+.5*np.cos(u*k.get('nr',7)*2*pi*2)
    P(ob,np.c_[np.zeros(len(v)),.90+.10*ray,np.clip(v,0,1)],.5,0,0,np.clip(w0+(1-w0)*v,0,1)); return ob
# the tail hangs on a chain of points that the game simulates; it is modelled straight back from x=-.53
two=lambda u:.60+.42*np.abs(np.cos(u*pi))**.9
OBS.append(done('puffy_tail',[fin(lambda u:(-.53+0*u,s*.012+0*u,.02+(u-.5)*.13),-54,54,.88,rip=.035,side=s*.13,nu=64,nv=34,nr=5,lob=two) for s in(-1,1)],ao=0,angle=180))
fins=[fin(lambda u:(-.09-.34*u,0*u,.405-.02*u-.17*u*u),112,24,.30,rip=.012,nu=40,nv=16,nr=4,lob=lambda u:.55+.55*np.sin(np.clip(u*.9+.12,0,1)*pi)**.7)]
for s in(-1,1): fins.append(fin(lambda u:(-.02-.14*u,s*.15+0*u,-.40+.02*u),-78,-28,.20,rip=.008,side=s*.35,nu=22,nv=12,nr=2,lob=lambda u:.6+.45*np.sin(u*pi)))
OBS.append(done('puffy_fins',fins,ao=0,angle=180))
for s,nm in((-1,'L'),(1,'R')):   # round paddles, hinged at the shoulder
    f=ball(1,(-.03,s*.165,-.015),(.125,.195,.040),36,24); r0=np.array([0,0,0.])
    P(f,lambda co:np.c_[np.zeros(len(co)),.90+.10*np.cos(np.arctan2(co[:,0]+.02,np.abs(co[:,1]))*9),smooth(.02,.34,np.abs(co[:,1]))],.45)
    o=done('puffy_pec'+nm,[f],ao=0,angle=180); o.location=(-.02,s*.425,-.165); OBS.append(o)
# little triangles that pop out when he puffs up
sp=[]
for i in range(64):
    z=1-(i+.5)/64*2; r=math.sqrt(1-z*z); a=i*2.39996; d=np.array([r*math.cos(a),r*math.sin(a),z])
    if d[0]>.35 or d[0]<-.72 or z>.93: continue
    o=lathe([(.050,-.03),(.044,.0),(0,.125)],14,6,False); xf(o,tuple(d*np.array([.465,.470,.445])),tuple(Vector(d).to_track_quat('Z','Y').to_euler())); sp.append(P(o,'#ffb02e',.5))
OBS.append(done('puffy_spikes',sp,ao=0))
# ------------------------------------------------------------------ CITRUS
def ocol(co):
    r=np.linalg.norm(co,axis=1); return mixc(C('#ff8a12'),C('#ffb02e'),smooth(-.3,.45,co[:,2])*.8+.18*nz(co,3))
o=ball(.42,sc=(1,1,.94),nu=96,nv=72); c=cos(o); n=c/np.linalg.norm(c,axis=1)[:,None]
c-=n*(.05*np.exp(-((np.hypot(c[:,0],c[:,1]))/.09)**2)*(c[:,2]>0))[:,None]; dim=np.array([noise.voronoi(Vector(p)*22)[0][0] for p in c]); c+=n*(np.clip(dim,0,.5)*.022-.006)[:,None]; setcos(o,c); P(o,ocol,.38)
parts=[o,P(tube([(0,0,.33),(0,.0,.42),(.03,0,.50)],lambda t:.032-.008*t,10,10),'#5c7a35',.7)]
def leaf(L,W,loc,yaw,pitch,ca='#3f9b3a',cb='#8ed25a',sway=0,nu=8,nv=6):
    def g(u,v): w=W*np.sin(pi*np.clip(u,0.02,1)**.8)*(1-.25*u); y=(v-.5)*2; return u*L,y*w,.18*L*np.sin(u*pi)+np.abs(y)*w*.35
    l=grid(g,nu,nv); xf(l,(0,0,0),(0,-pitch,0)); xf(l,(0,0,0),(0,0,yaw)); xf(l,loc); a,b=C(ca),C(cb); l0=np.array(loc)
    return P(l,lambda co:mixc(a,b,np.linalg.norm(co-l0,axis=1)/L),.45,0,0,sway)
parts+=[leaf(.40,.12,(.0,0,.42),.7,.35,nu=16,nv=8),leaf(.28,.09,(0,0,.43),3.6,.5,nu=14,nv=8)]
OBS.append(done('citrus_body',parts,ao=.3,ground=False,angle=70))
# ------------------------------------------------------------------ RESIDENTS (single-mesh, painted; round enough to carry a drawn face)
def ffin(root,a0,a1,ln,ca,cb,edge=None,**k):
    ob,u,v=fan(root,a0,a1,ln,**k); c=mixc(C(ca),C(cb),v)
    if edge: c=mixc(c,C(edge),smooth(.80,.92,v))
    return P(ob,c*(.85+.15*np.cos(u*k.get('nr',7)*4*pi))[:,None],.45,0,0,.25+.75*v)
tail2=lambda u:.6+.4*np.abs(np.cos(u*pi))
# neon tetra
b=body([(.44,0,0,0),(.425,0,.09,.085),(.33,0,.20,.175),(.12,0,.255,.215),(-.12,0,.20,.16),(-.34,0,.09,.06),(-.48,0,.05,.025),(-.50,0,0,0)],64,60)
def tet(co):
    z=co[:,2]; x=co[:,0]; c=mixc(C('#e9f4ff'),C('#3e4d86'),smooth(.06,.14,z)); c=mixc(c,C('#ff2e55'),smooth(.05,-.05,x)*smooth(-.0,-.03,z)*smooth(-.2,-.1,z)); return mixc(c,C('#19e3ff'),smooth(.005,.02,z)*smooth(.105,.085,z)*smooth(.16,.08,x))
P(b,tet,.25,0,lambda co:.55*smooth(.005,.02,co[:,2])*smooth(.105,.085,co[:,2])*smooth(.16,.08,co[:,0]))
OBS.append(done('fish_tetra',[b]+[ffin(lambda u:(-.49+0*u,0*u,(u-.5)*.07),-46,46,.30,'#ff5a70','#ffd6d6',nu=24,nv=10,nr=3,rip=.01,lob=tail2),ffin(lambda u:(.02-.18*u,0*u,.235-.05*u),110,40,.18,'#5a6bb0','#dfe8ff',nu=14,nv=8,nr=2,rip=.006),ffin(lambda u:(-.05-.2*u,0*u,-.205+.09*u),-80,-30,.16,'#ff5a70','#ffd6d6',nu=14,nv=8,nr=2,rip=.006)],ao=.25,ground=False,dist=.3))
# clownfish
b=body([(.47,0,0,0),(.455,0,.11,.11),(.35,0,.25,.23),(.12,.01,.325,.285),(-.14,.01,.265,.20),(-.36,0,.135,.085),(-.50,0,.085,.035),(-.53,0,0,0)],56,64)
def clw(co):
    x=co[:,0]+.35*np.abs(co[:,2])*0+.10*co[:,2]**2*4; c=mixc(C('#ff6a12'),C('#ffa53a'),smooth(.05,-.25,co[:,2]))
    for x0,w in((.035,.05),(-.22,.045),(-.43,.03)):
        d=np.abs(x-x0); c=mixc(c,C('#1c1020'),smooth(w+.028,w+.014,d)); c=mixc(c,C('#fffaf0'),smooth(w+.005,w-.008,d))
    return c
P(b,clw,.32); OBS.append(done('fish_clown',[b]+[ffin(lambda u:(-.51+0*u,0*u,(u-.5)*.12),-48,48,.27,'#ff7a1c','#ff9a3a','#1c1020',nu=26,nv=20,nr=3,rip=.012),ffin(lambda u:(.08-.40*u,0*u,.315-.02*u-.16*u*u),108,35,.17,'#ff7a1c','#ff9a3a','#1c1020',nu=26,nv=18,nr=4,rip=.008),ffin(lambda u:(-.08-.2*u,0*u,-.275+.11*u),-80,-28,.16,'#ff7a1c','#ff9a3a','#1c1020',nu=16,nv=18,nr=2,rip=.006)]+[ffin(lambda u:(.08-.02*u,s_*.255+0*u,-.04-.08*u),-5,-60,.20,'#ff7a1c','#ff9a3a','#1c1020',side=s_*.6,nu=14,nv=16,nr=2,rip=.006,lob=lambda u:.75+.3*np.sin(u*pi)) for s_ in(-1,1)],ao=.25,ground=False,dist=.3))
# blue tang
b=body([(.45,0,0,0),(.435,0,.10,.09),(.34,0,.25,.19),(.10,0,.345,.235),(-.16,0,.27,.165),(-.38,0,.10,.06),(-.50,0,.06,.025),(-.53,0,0,0)],110,120)
def tang(co):
    x,z=co[:,0],co[:,2]; c=mixc(C('#1746ff'),C('#4f8bff'),smooth(.1,-.25,z)); d=((x+.17)/.27)**2+((z-.11)/.17)**2; i=((x+.10)/.12)**2+((z-.08)/.075)**2
    c=mixc(c,C('#0a0f38'),smooth(1.12,.96,d)*smooth(.85,1.1,i)); return mixc(c,C('#ffd21c'),smooth(-.40,-.45,x))
P(b,tang,.3); OBS.append(done('fish_tang',[b]+[ffin(lambda u:(-.51+0*u,0*u,(u-.5)*.09),-50,50,.28,'#ffd21c','#ffe46a',nu=24,nv=12,nr=3,rip=.01,lob=tail2),ffin(lambda u:(.18-.52*u,0*u,.29+.03*np.sin(u*3)-.19*u*u),100,40,.13,'#1a3be0','#2c56ff','#0a0f38',nu=28,nv=14,nr=5,rip=.006),ffin(lambda u:(.02-.34*u,0*u,-.29+.17*u*u),-85,-35,.12,'#1a3be0','#2c56ff','#0a0f38',nu=20,nv=14,nr=3,rip=.006)]+[ffin(lambda u:(.10-.02*u,s_*.215+0*u,-.02-.08*u),-5,-55,.19,'#2c56ff','#ffd21c',side=s_*.55,nu=12,nv=10,nr=2,rip=.005) for s_ in(-1,1)],ao=.25,ground=False,dist=.3))
# angelfish
b=body([(.40,0,0,0),(.385,0,.07,.07),(.29,0,.21,.15),(.06,0,.36,.185),(-.16,0,.27,.125),(-.31,0,.095,.05),(-.40,0,.065,.02),(-.42,0,0,0)],48,64)
def ang(co):
    x=co[:,0]; c=mixc(C('#fff3d6'),C('#ffd98a'),smooth(.1,.38,co[:,2]))
    for x0,w in((.06,.03),(-.10,.035),(-.27,.022)): c=mixc(c,C('#33284a'),smooth(w+.016,w,np.abs(x-x0+.12*co[:,2]**2)))
    return c
P(b,ang,.28); OBS.append(done('fish_angel',[b]+[ffin(lambda u:(-.39+0*u,0*u,(u-.5)*.10),-30,30,.30,'#ffe3a0','#fff8e8',nu=22,nv=12,nr=3,rip=.01,lob=lambda u:.7+.5*np.abs(u*2-1)**2),ffin(lambda u:(.02-.22*u,0*u,.335-.10*u),62,38,.62,'#ffd98a','#fff4dc',nu=22,nv=20,nr=3,rip=.012,lob=lambda u:1-.75*u),ffin(lambda u:(.02-.22*u,0*u,-.335+.10*u),-58,-32,.62,'#ffd98a','#fff4dc',nu=22,nv=20,nr=3,rip=.012,lob=lambda u:1-.75*u)],ao=.2,ground=False,dist=.3))
# moon jelly
bell=lathe([(0,.30),(.12,.285),(.25,.19),(.315,.03),(.30,-.03),(.26,-.02),(.22,.08),(.10,.16),(0,.18)],48,40,ripple=lambda a,v:1+.03*np.cos(a*12)*smooth(.3,.5,v)*smooth(.75,.6,v))
P(bell,lambda co:mixc(C('#ff9fd8'),C('#b9a4ff'),smooth(-.02,.28,co[:,2])),.2,0,lambda co:.30+.35*smooth(.12,-.02,co[:,2]),lambda co:.25*smooth(.25,-.03,co[:,2])); jl=[bell]
for i in range(4):
    a=i*pi/2+.4; jl.append(P(ball(.06,(.09*math.cos(a),.09*math.sin(a),.235),(1,1,.5),14,10),'#ff6fc0',.3,0,.6))
for i in range(12):
    a=i/12*tau; R=.27 if i%2 else .10; L=.75 if i%2 else .5; w=.008 if i%2 else .026
    pts=[(R*math.cos(a)*(1-.35*t)+.03*math.sin(t*9+i),R*math.sin(a)*(1-.35*t)+.03*math.cos(t*8+i),-.0-L*t) for t in np.linspace(0,1,9)]
    jl.append(P(tube(pts,lambda t,w=w:w*(1-.7*t),6,18),'#ffc4ee',.3,0,.45,lambda co:np.clip(-co[:,2]*1.5+.1,0,1)))
for s in(-1,1): jl.append(P(ball(.028,(.285,s*.075,.075),nu=12,nv=8),'#3a1f50',.1))
OBS.append(done('fish_jelly',jl,ao=0))
# ------------------------------------------------------------------ WORKERS
def spiral(cx,cz,R,turns,y=0,w=.5,ca='#ffb27a',cb='#c9573f',n=90):
    def g(u,v):
        k=np.exp(-u*turns*.62); a=u*turns*tau; rr=R*k; t=rr*w; b=v*tau
        r=rr*.62+t*np.cos(b)
        return cx+r*np.cos(a),y+t*1.12*np.sin(b)+0*u,cz+r*np.sin(a)
    o=grid(g,n,16,cv=True); vv=np.repeat(np.linspace(0,1,n+1),16)
    if len(vv)==len(o.data.vertices): return P(o,mixc(C(ca),C(cb),.5+.5*np.sin(vv*turns*tau*5))*(1-.15*vv)[:,None],.35)
    return P(o,ca,.35)
sb=[spiral(-.08,.30,.33,2.6,w=.44),P(tube([(-.42,0,.03),(-.15,0,.06),(.16,0,.07),(.32,0,.14),(.40,0,.30)],lambda t:.03+.075*math.sin(pi*min(1,t*1.02+.05))**.7,14,36,.9),'#ffe0a8',.4)]
for s in(-1,1): sb+=[P(tube([(.38,s*.03,.32),(.42,s*.06,.42),(.43,s*.08,.50)],.014,8,10),'#ffe0a8',.4),P(ball(.042,(.435,s*.085,.52),nu=16,nv=12),'#1a1016',.08),P(ball(.013,(.468,s*.10,.538),nu=8,nv=6),'#ffffff',.1,0,.8)]
sb.append(P(lathe([(0,.0),(.15,.0),(.155,.012),(.09,.02),(.085,.09),(.05,.12),(0,.125)],28,24),'#e8c25a',.8)); xf(sb[-1],(-.08,0,.615),(.12,-.1,0),1.0)
OBS.append(done('worker_snail',sb,ao=.6))
cr=[spiral(-.10,.27,.29,2.2,w=.46,ca='#8fd6cf',cb='#3f8f9b'),P(ball(1,(.16,0,.16),(.17,.17,.12),28,18),'#ff6b4a',.4)]
for s in(-1,1):
    cr+=[P(tube([(.24,s*.05,.24),(.27,s*.06,.33)],.013,8,8),'#ff8a66',.4),P(ball(.04,(.275,s*.062,.355),nu=16,nv=12),'#1a1016',.08),P(ball(.012,(.307,s*.07,.373),nu=8,nv=6),'#ffffff',.1,0,.8),
         P(tube([(.2,s*.14,.13),(.30,s*.24,.13),(.38,s*.21,.17)],lambda t:.035,10,14),'#ff6b4a',.4),P(ball(1,(.44,s*.18,.19),(.09,.06,.07),18,12),'#ff5236',.35),P(ball(1,(.50,s*.13,.21),(.055,.03,.035),14,10),'#ff7a5a',.35)]
    for k in range(3): cr.append(P(tube([(.12-.07*k,s*.13,.12),(.13-.10*k,s*.26,.17),(.15-.13*k,s*.33,.0)],lambda t:.024-.012*t,8,12),'#ff7a55',.45))
hh=P(ball(1,(.17,0,.265),(.125,.125,.075),24,14),'#ffd23c',.35); cr+=[hh,P(lathe([(.0,.255),(.165,.255),(.165,.268),(0,.27)],28,8,False),'#ffd23c',.35)]; xf(cr[-1],(.17,0,0))
OBS.append(done('worker_crab',cr,ao=.6))
def seg(co): return mixc(C('#ff5a52'),C('#fff1e6'),smooth(.35,.75,.5+.5*np.sin(co[:,0]*42)))
sh=[P(tube([(.36,0,.22),(.20,0,.27),(0,0,.26),(-.18,0,.17),(-.30,0,.06),(-.40,0,.06)],lambda t:.03+.085*math.sin(pi*(t*.85+.12))**.8,18,56,.85),seg,.3)]
for s in(-1,1):
    sh+=[P(tube([(.34,s*.03,.25),(.6,s*.12,.42),(.75,s*.28,.36)],lambda t:.007*(1.2-t),6,20),'#fff1e6',.4),P(ball(.036,(.31,s*.075,.285),nu=14,nv=10),'#1a1016',.08),P(ball(.011,(.338,s*.09,.302),nu=8,nv=6),'#ffffff',.1,0,.8),P(ball(1,(-.44,s*.05,.05),(.08,.045,.014),14,8),'#ff5a52',.35)]
    for k in range(4): sh.append(P(tube([(.18-.09*k,s*.05,.19),(.20-.09*k,s*.12,.10),(.17-.09*k,s*.13,.0)],.011,6,10),'#ffd6cc',.4))
    sh.append(P(tube([(.28,s*.06,.18),(.42,s*.13,.12),(.50,s*.10,.18)],.017,8,12),'#ff5a52',.35))
sh.append(P(box(.12,.16,.07,(.53,0,.19),.022),'#ffe04a',.9)); sh.append(P(box(.12,.16,.022,(.53,0,.235),.008),'#4bb878',.95))
OBS.append(done('worker_shrimp',sh,ao=.5))
sp=[(.0,0,.62),(-.07,0,.50),(-.06,0,.34),(.03,0,.16),(.02,0,-.04),(-.08,0,-.22),(-.06,0,-.40),(.05,0,-.44),(.08,0,-.35),(.02,0,-.31)]
hs=[P(tube(sp,lambda t:max(.012,(.055+.085*math.exp(-((t-.36)/.17)**2))*(1-smooth(.55,1.0,t)*.75)*(1+.05*math.cos(t*90))),18,110,.8),lambda co:mixc(C('#ffcf4a'),C('#ff9a5e'),.5+.5*np.sin(co[:,2]*46)),.4),
    P(ball(1,(.05,0,.64),(.12,.085,.095),26,18),'#ffd45a',.38),P(tube([(.12,0,.62),(.24,0,.58),(.31,0,.57)],lambda t:.040-.008*t+.012*smooth(.8,1,t),12,16),'#ffd45a',.38)]
for i in range(4): hs.append(P(tube([(-.02-.035*i,0,.72-.03*i),(-.04-.05*i,0,.80-.05*i)],lambda t:.022*(1-.6*t),8,6),'#ff8a4a',.4))
hs.append(ffin(lambda u:(-.09+.05*u,0*u,.34-.16*u),25,-30,.17,'#ff9a5e','#fff0c8',nu=16,nv=10,nr=3,rip=.01))
for s in(-1,1): hs+=[P(ball(.036,(.085,s*.066,.665),nu=16,nv=10),'#1a1016',.08),P(ball(.011,(.112,s*.085,.683),nu=8,nv=6),'#ffffff',.1,0,.8)]
bag=box(.12,.07,.12,(.07,-.12,.14),.02); hs+=[P(bag,'#3f7fae',.8),P(tube([(.0,-.10,.20),(-.04,.0,.46),(.09,.10,.2),(.10,-.02,.10)],.010,6,30),'#28587e',.8)]
OBS.append(done('worker_seahorse',hs,ao=.4,ground=False))
export('characters.glb',OBS)
