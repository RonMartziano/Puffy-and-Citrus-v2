"""Path-traced 360 of Nan's garden, seen from the potting bench. python garden_room.py day|night"""
import sys,os; sys.path.insert(0,os.path.dirname(__file__))
from outdoors import *
night=start(sys.argv[1],31)
ground('#6fa34a',lambda x,y:0.25*np.sin(x*.5)*np.cos(y*.4))
# flagstone path, borders, hedge, old brick wall with a gate
for i in range(16): A(xf(jitter(ball(1,(0,0,0),(.42,.34,.05),14,8),.05,2,i),(.9+.5*math.sin(i*.6),1.4+i*.62,-.98)),M('#b9ac98',.9))
for x in np.arange(-9,9,1.0): bx(.98,.35,2.3,(x,11.2,.1),M(random.choice(['#b5674a','#a85b42','#bf7355']),.9))
for i in range(60): leafball(random.uniform(-9,9),random.uniform(9.2,10.6),random.uniform(-.8,.6),random.uniform(.5,.95),['#3f7a35','#5b9a44','#2f6a34','#7fb24e'])
tree(-4.6,8,4.2,['#4f8f3a','#6fae48','#89c05a'],fruit='#ff8a1e'); tree(6.4,8.6,4.8,['#3f7f3a','#5c9c46'],None); tree(-9,2,4.6,['#5a9a44','#7fb850'],None); tree(9,-1,5,['#4c8c40','#6aa84c'],None); tree(-6,-7,4.6,['#4f8f3a','#6fae48'],None); tree(5,-8,5,['#4c8c40','#7ab24e'],None)
for i in range(90):
    a=i/90*tau; R=random.uniform(12.5,15); 
    if math.sin(a)*R>9.5: R+=4
    leafball(R*math.cos(a),R*math.sin(a),random.uniform(-.6,1.2),random.uniform(1.0,1.9),['#3f7a35','#5b9a44','#4c8c40','#7fb24e'])
for i in range(16):
    a=i/16*tau+.1; tree(19*math.cos(a),19*math.sin(a),random.uniform(6,8),['#4f8f3a','#6fae48','#3f7a35'],None)
beds=[(-3.4,4.6),(-2.2,5.6),(3.0,4.4),(4.0,5.4),(-5.2,3.4),(5.4,3.0),(2.4,7.2),(-1.2,7.6),(-6.6,-1.5),(6.4,-2.5),(-3,-5),(2.5,-5.5)]
for i,(x,y) in enumerate(beds): bed(x,y,1.3,['#ff6f91','#ffd45a','#fff6ee','#b48cff','#ff8a3a','#e8432b'][i%6],i)
# greenhouse on the right, shed on the left
gl=M('#d8f0e6',.05); gl.node_tree.nodes['Principled BSDF'].inputs['Transmission Weight'].default_value=.75; fr=M('#fbfdf6',.5)
bx(2.4,2.0,1.5,(4.3,6.6,-.25),gl,0)
for x in np.linspace(3.1,5.5,5): bx(.05,.05,1.5,(x,5.58,-.25),fr); A(tube([(x,5.58,.5),(x,6.6,1.25)],.028,6,4),fr)
bx(2.5,.05,.05,(4.3,5.58,.5),fr); bx(2.5,.05,.05,(4.3,5.58,-.3),fr); bx(2.5,.06,.06,(4.3,6.6,1.26),fr)
bx(1.7,1.4,1.7,(-6.2,6.6,-.15),M('#5f8f96',.8)); A(make([(-7.2,5.8,.7),(-5.2,5.8,.7),(-5.2,7.4,.7),(-7.2,7.4,.7),(-7.2,6.6,1.5),(-5.2,6.6,1.5)],[(0,1,5,4),(2,3,4,5),(0,4,3),(1,2,5)]),M('#8a4a3a',.8)); bx(.55,.05,1.1,(-6.1,5.88,-.45),M('#e9dcc0',.7))
# bench the tank stands on, with pots
bench('#a08466')
for x,y,s in((-2.6,2.4,2.2),(2.9,2.2,2.6),(-3.4,-1.0,2),(3.2,-2.2,2.3)): pot(x,y,-1.0,s)
lights(26,(-3.2,2.6,1.55),(3.2,2.6,1.75),night)
finish('garden',night,sun=(-.80,0,-.7),fog='#cfe8d8')
