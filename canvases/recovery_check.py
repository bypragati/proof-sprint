"""Recovery Check. The ten areas, aims, fifty questions, layout, and arrows come from the original Recovery Canvas."""
from rails import *
import scope_check as s
W,H=2280,1240
L,R,gap,col,end=s.L,s.R,s.gap,s.col,s.end
# Area, lean prompt (one of the original five), aim, and the five original questions.
areas={1:('Lost Opportunity','What steals time from our users each day?','Identify what’s not working well today.',
 ['What steals time from our users each day?','Where do people get stuck or delayed?','What tasks take longer than they should?','Which processes cause the most frustration?','Where are we losing valuable opportunities?']),
2:('Domino Effect','How do these inefficiencies impact other work?','Map how problems impact the wider business.',
 ['How do these inefficiencies impact other work?','What domino effects do they create?','Where does quality suffer as a result?','What opportunities are we missing?','How does this affect team morale?']),
3:('Real Costs','What hidden costs are we carrying?','Understand what these problems cost us daily.',
 ['How do these ripples hit our bottom line?','What revenue are we leaving on the table?','Where are we wasting resources?','What hidden costs are we carrying?','How does this affect our competitive position?']),
4:('Coping Tactics','What clever workarounds have they created?','Learn how teams manage these challenges now.',
 ['How are people coping with these challenges?','What clever workarounds have they created?','Which tools or shortcuts are they using?','What unofficial processes have emerged?','Who bears the extra burden?']),
5:('Breaking Point','When do these workarounds fail?','Find where current approaches stop working.',
 ['When do these workarounds fail?','What makes the current approach crack?','Where are the biggest risks?','What tips people over the edge?','What happens during peak stress periods?']),
6:('Change Capacity','How much disruption can we handle?','Gauge our ability to make and adopt changes.',
 ['What size of change feels manageable?','What’s our energy level for tackling this?','How much disruption can we handle?','What pace feels sustainable?','Where will we find the most support?']),
7:('Solution Ideas','Where could small changes have big impact?','Explore ways to address key issues.',
 ['What could eliminate these inefficiencies?','Which problems could we solve first?','What quick wins might exist?','Where could small changes have big impact?','How could we make improvement easier?']),
8:('New Normal','What would people do differently?','Picture how work should flow after improvements.',
 ['What would people do differently?','How would their day change?','What new habits would form?','What old habits would fade?','How would collaboration improve?']),
9:('Success Signals','What would we stop hearing complaints about?','Define what better looks like.',
 ['What would show us it’s working?','How would work feel different?','What would we stop hearing complaints about?','Where would we see smoother flow?','What metrics would improve?']),
10:('Reality Check','What could get in our way?','Spot potential problems before they happen.',
 ['What could get in our way?','Where might we need help?','What assumptions should we test?','What else should we consider?','Who do we need to convince?'])}
def area(b,n,x,y,w,h,detail):
    title,short,aim,qs=areas[n];center=n==4
    fill,dc,stroke=(peach,rustink,rust) if center else (soft,dark,border)
    b.rect(x,y,w,49,fill,11);b.rect(x,y+27,w,22,fill);b.rect(x,y,w,h,None,11,stroke,1.65 if center else 1.24)
    b.text(x+16,y+17,'%02d'%n,15,'B',dc);b.text(x+48,y+14,title,19,'B')
    if not detail:b.para(x+16,y+66,short,w-32,17,24,color=muted);return
    row=b.para(x+15,y+62,aim,w-29,14.5,18.5,'B')+8
    for q in qs:b.dot(x+17,row+7,2.25,sage);row=b.para(x+27,row,q,w-39,14.5,18.5)+6
    assert row-6<=y+h-6,(n,row)
def draw(b,i,title,question):
    b.cap(48,48,'Proof Sprint');b.line(202,48,202,61,border,1.3);b.cap(217,48,'Detailed canvas' if i else 'Lean canvas',muted,size=12.6)
    b.text(46,86,title,44,'B');y=b.para(48,151,question,345,21,29)
    y=b.box(48,y+24,345,'What it is','A closer look at a project that’s stuck, or something live that’s struggling, before you put more money into it.')
    for n,(t,body) in enumerate([('Understand the damage','Start with Lost Opportunity. Follow what’s going wrong into other people’s work, and what it costs.'),
      ('See how people cope','What are they doing to keep things running? When does that stop working, and how much change could they take?'),
      ('Size the fix','Look for a repair that fits the problem and the people. Then picture the work afterward.')],1):y=b.step(95,y+38,n,t,body,298)
    b.line(48,y+32,393,y+32,faint);b.cap(48,y+60,'Using this canvas')
    y=b.para(48,y+91,'Pick the questions that matter here. You can skip the rest. Use the lean canvas to capture answers.' if i else 'Write one idea per note. If you get stuck, try a question from the detailed canvas.',343,17,25);assert y<H-66,y
    b.field(L,44,R-L,'Mission statement')
    b.text(L+224,60,'Write what this was supposed to do.',16,color=muted)
    b.cap(L,168,'From problem to ideas');b.line(L+236,175,R,175,faint)
    top=200;high=326;low=top+high+gap;last=low+high
    for k,n in enumerate([1,2,4,5,7]):
        pair=k in (1,3);x=L+k*(col+gap)
        area(b,n,x,top,col,high if pair else 2*high+gap,i)
        if pair:area(b,n+1,x,low,col,high,i);s.arrow(b,x+col/2,low-gap+5,0,gap-10)
        if k<4:s.arrow(b,x+col+5,(low if pair else top)+high/2,gap-10,0)
    b.cap(L,last+24,'What better looks like');b.line(L+234,last+31,R-col/2-24,last+31,faint)
    s.arrow(b,R-col/2,last+7,0,48,dark)
    bottom=last+62;mid=365;out=(R-L-2*gap-mid)/2
    for n,x,w in [(10,L,out),(9,L+out+gap,mid),(8,R-out,out)]:
        area(b,n,x,bottom,w,end-bottom,i)
        if n!=10:s.arrow(b,x-5,(bottom+end)/2,10-gap,0)
    x=W-393;b.reading_key(x);y=99
    for code,t,body in [('01–03','What is this costing us?','Trace the problem past the place where it shows up. Someone else may be paying for it.'),
      ('04–06','How long can this hold?','Workarounds keep things going until they don’t. The people who need the change most may have the least room for it.'),
      ('07–10','What’s worth fixing?','Weigh each idea against what you’ve learned. Would the work be better, and how would you know?')]:
        a=code=='04–06';b.rect(x,y-4,71,29,peach if a else soft,14);b.text(x+35.5,y+3,code,14,'B',rustink if a else dark,'center')
        b.text(x+82,y,t,18,'B');y=b.para(x,y+41,body,345,17,25)+34
    b.line(x,y,x+345,y,faint);b.cap(x,y+26,'Where this could lead');y+=62
    for t,body in [('Clear path','Create a recovery plan.'),('Mixed picture','Focus on quick wins.'),('Too broken','Consider replacement.')]:
        b.text(x,y,t,18,'B',dark);b.text(x+132,y+1,body,17);y+=36
    e=b.box(x,y+18,345,'Keep it honest, not cautious','Understanding what’s really broken leads to better fixes.',True);assert e<H-68,e
