"""Path-traced 360 of the bay, seen from the porch of hut eleven. python shore_room.py day|night"""
import sys,os; sys.path.insert(0,os.path.dirname(__file__))
from outdoors import *
night=start(sys.argv[1],52)
ground('#e6c690',lambda x,y:np.where(y>7,-6.0*smooth(7,14,y),.22*np.sin(x*.5+y*.2)))
sea=A(grid(lambda u,v:((u-.5)*180,6.6+v*90,-1.12+.035*np.sin(u*260+v*60)+.03*np.sin(v*330)),160,120),M('#1f93b0' if not night else '#123a6a',.12))
A(tube([(x,6.9+.35*math.sin(x*.8),-1.10) for x in np.linspace(-40,40,60)],.16,6,200,.3),M('#ffffff',.8))
# headland with a lighthouse, far cliffs, boats
for i in range(16): A(jitter(ball(random.uniform(2.2,4),(-26+i*1.4,38+random.uniform(-2,2),-1.2+max(0,2.4-.20*i)),(1.4,1,.8),16,10),.9,.5,i),M(random.choice(['#7fa86a','#93b878','#c9b48a']),.95))
A(xf(lathe([(.9,0),(.62,6.4),(.9,6.5),(.9,6.8),(.5,6.9),(.5,8.0),(.8,8.1),(0,9.0)],24,20,False),(-22,36,1.6)),M('#fff6ea',.6)); A(ball(.62,(-22,36,9.1),nu=12,nv=8),M('#ffe9a8',.4,60 if night else 3))
for z in(3.2,5.6): A(xf(lathe([(.84,0),(.78,1.1)],24,2,False),(-22,36,z),(0,0,0),1.03),M('#e0402c',.6))
for x,y,c in((8,24,'#e8432b'),(-6,30,'#2456b8'),(17,33,'#f3b53a')):
    A(xf(ball(1,(0,0,0),(1.6,.5,.42),16,8),(x,y,-1.0)),M(c,.5)); A(tube([(x,y,-.8),(x,y,2.4)],.05,6,3),M('#6a4a34',.8)); A(make([(x+.1,y,2.3),(x+.1,y,-.4),(x+1.5,y,-.4)],[(0,1,2)]),M('#fffaf0',.8)); A(make([(x-.1,y,2.0),(x-.1,y,-.4),(x-1.0,y,-.4)],[(0,1,2)]),M(c,.8))
# pier on the right
wd=M('#b08a62',.8)
for i in range(15): bx(.96,1.7,.10,(6.8+i*.02,5+i*1.0,-.15),wd,0,(0,0,pi/2)) if 0 else bx(1.8,.96,.10,(7.4,4+i*1.0,-.10),wd); [A(tube([(7.4+s*.8,4+i,-2.4),(7.4+s*.8,4+i,-.1)],.07,6,2),wd) for s in(-1,1) if i%2==0]
A(xf(lathe([(1.3,0),(1.3,1.3),(1.6,1.35),(1.0,2.2),(0,2.9)],12,16,False),(7.4,18.6,-.1)),M('#ff9fb0',.6)); A(xf(lathe([(1.32,.3),(1.32,1.0)],12,2,False),(7.4,18.6,-.1)),M('#ffe0a0',.4,5 if night else .4))
# row of beach huts behind and to the left
cols=['#ff8fa3','#3fb6c4','#ffcf3a','#8fd08a','#e8432b','#8a7be0','#ffa04a','#4f8fe0']
for i in range(12):
    a=-2.75+i*.215; R=8.6; x,y=R*math.sin(a),-abs(R*math.cos(a))*.8-0.5
    if a<-1.2 or a>-.0: pass
    x=-9+i*1.72; y=-7.2+.05*(x)**2*.6; z=-1.0; c=M(cols[i%8],.7); wh=M('#fffaf0',.6); bx(1.2,1.2,1.35,(x,y,z+.75),c); A(make([(x-.75,y-.7,z+1.4),(x+.75,y-.7,z+1.4),(x+.75,y+.75,z+1.4),(x-.75,y+.75,z+1.4),(x,y-.7,z+2.1),(x,y+.75,z+2.1)],[(0,1,4),(3,5,2),(0,4,5,3),(1,2,5,4)]),wh); bx(.42,.06,.85,(x,y+.60,z+.52),wh)
# parasols, deckchairs, grass
for x,y,c in((-3.4,4.2,'#e8432b'),(3.2,5.0,'#2456b8'),(-6.2,5.2,'#ffcf3a')):
    A(tube([(x,y,-1),(x+.1,y,1.0)],.03,6,3),M('#fffaf0',.6)); u=lathe([(.95,.72),(.7,.95),(.3,1.10),(0,1.14)],16,10); A(xf(u,(x+.1,y,-.1)),M(c,.7)); bx(.5,.9,.05,(x+.7,y-.3,-.75),M(c,.8),.01,(.5,0,.3))
for i in range(60):
    a=random.uniform(pi*.9,tau+.35); R=random.uniform(4.5,12); x,y=R*math.cos(a),R*math.sin(a)*.7
    for j in range(4): t=random.uniform(0,tau); A(tube([(x,y,-1.05),(x+.12*math.cos(t),y+.12*math.sin(t),-.75),(x+.34*math.cos(t),y+.34*math.sin(t),-.55)],lambda t:.022*(1-t*.8),4,5),M(random.choice(['#8fae5a','#b5c46a']),.8))
bench('#cbb798'); 
for x,y,s in((-2.8,2.2,1.6),(3.0,-1.8,1.8)): pot(x,y,-1.0,s)
lights(26,(-3.2,2.6,1.6),(3.2,2.6,1.5),night)
finish('shore',night,sun=(-.75,0,.55),fog='#d8eef4',sky=('#3fa6e4','#e2f4f4'))
