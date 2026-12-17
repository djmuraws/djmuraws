"""Apply a small, reversible living-street upgrade to the original HTML prototype."""
import argparse
from pathlib import Path

def upgrade(s):
    def replace(old,new):
        nonlocal s
        if s.count(old)!=1: raise ValueError('Unexpected original source: '+old[:80])
        s=s.replace(old,new,1)
    replace('function street(){', '''// Living-street prototype: synthetic traffic and pedestrians, not historical records.
const traffic=Array.from({length:10},(_,i)=>({x:-280+i*183,y:i%2?118:205,dir:i%2?-1:1,speed:58+(i%4)*9,color:['#99513f','#c7a04d','#607d66','#e0d4b5','#6a8392'][i%5]}));
const walkers=Array.from({length:12},(_,i)=>({x:-125+(i%6)*225,y:i<6?34:285,dir:i%2?1:-1,speed:16+i%4*3,color:['#c4a179','#59686c','#8a594b','#c8b8a2'][i%4]}));
function animateStreet(dt){
 for(const t of traffic){let next=t.x+t.dir*t.speed*dt;
  if(Math.abs(auto.y-t.y)<45 && (auto.x-t.x)*t.dir>0 && Math.abs(auto.x-t.x)<115)continue;
  t.x=next>1560?-350:next< -350?1560:next;
 }
 for(const p of walkers){p.x+=p.dir*p.speed*dt;if(p.x>1450||p.x< -140){p.x=clamp(p.x,-140,1450);p.dir*=-1;}}
}
function street(){''')
    replace("car(auto.x,auto.y,a)","""for(const t of traffic)car(t.x,t.y,t.dir>0?0:pi,t.color)
for(const p of walkers){dot(p.x+3,p.y+3,8,'#151c1b44');box(p.x-5,p.y-5,4,9,ink);box(p.x+1,p.y-5,4,9,ink);box(p.x-7,p.y-17,14,13,p.color);dot(p.x,p.y-22,5,'#d6a077');box(p.x-6,p.y-27,12,4,ink)}
car(auto.x,auto.y,a)""")
    replace("const south=", "const isDelivery=()=>save.id%3===0;\nconst south=")
    replace("target=()=>save.id%2?shops[5]:south,spot=()=>new V(target()[0],save.id%2?100:213)","target=()=>isDelivery()?shops[2]:save.id%2?shops[5]:south,spot=()=>new V(target()[0],isDelivery()||save.id%2?100:213)")
    replace("if(phase==='hunt'&&dist(spot())<160&&!alt){phase='photo';", "if(phase==='hunt'&&dist(spot())<160&&!alt){if(isDelivery()){shot=4;phase='return';say('Bundle delivered • Return to the press');return}phase='photo';")
    replace("(save.id%2?'507 • Palace':'506 • Guntermann')", "(isDelivery()?'Deliver papers • Lunch Room':save.id%2?'507 • Palace':'506 • Guntermann')")
    replace("ready?'Open camera':'Enter car'", "ready?(isDelivery()?'Deliver papers':'Open camera'):'Enter car'")
    replace("label('Edition filed!',", "label((save.id-1)%3===0?'Delivery complete!':'Edition filed!',")
    replace("now=t/1000;move(Math.min(.05,now-last));last=now;", "now=t/1000;let dt=Math.min(.05,now-last);if(!info.open)animateStreet(dt);move(dt);last=now;")
    replace("Reset rescues you without losing the job.","Reset rescues you without losing the job. Every third assignment is a newspaper delivery: take the bundle to the lunch room, then return to collect $4. Traffic and pedestrians are illustrative; avoid traffic while driving.")
    replace("if(legal(pos.x+d.x,pos.y,r))pos.x+=d.x;else v*=.7", "if(drive&&traffic.some(t=>Math.abs(pos.y+d.y-t.y)<37&&Math.abs(pos.x+d.x-t.x)<88&&Math.abs(pos.x+d.x-t.x)<Math.abs(pos.x-t.x))){v*=.2;d.set(0,0);say('Traffic • Wait or steer around')}\nif(legal(pos.x+d.x,pos.y,r))pos.x+=d.x;else v*=.7")
    return s

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('source',type=Path);p.add_argument('output',type=Path);a=p.parse_args()
    if a.source.resolve()==a.output.resolve(): p.error('Keep the original file unchanged')
    a.output.write_text(upgrade(a.source.read_text()),encoding='utf-8')
