"""Run this file to regenerate both boards and the combined PDF."""
from design import *
labels=['Inefficiencies','Bottlenecks','Misalignment','Workarounds']
cues=['Where do people spend more time or effort than needed?',
      'Where does work slow down, pile up, or stop?',
      'What gets lost between teams, people, or systems?',
      'What do people do outside the usual process to get by?']
items=[
('Hourly checks cost reps time on every shift.',-174,-89,'Hourly checks'),
('Leads pile up before assignment.',108,-171,'Waiting leads'),
('Territory checks delay assignment by an hour.',175,-58,'Territory checks'),
('No owner. Some leads get no reply.',-53,42,'No owner'),
('Reps duplicate lead tracking in spreadsheets.',154,99,'Duplicate tracking'),
('An occasional extra click to open a lead.',-255,-145,'Extra click')]
test='Does unclear ownership at the handoff explain the delays and workarounds?'
def quadrant(b,x,y,i):
    b.dot(x,y,14,paper,sage,1.25)
    b.c.wedge(x-14,b.h-y-14,x+14,b.h-y+14,[90,0,180,270][i],90,**b.style(dark,None,1))
    b.line(x,y-14,x,y+14,sage,1);b.line(x-14,y,x+14,y,sage,1)
def left(b,example):
    b.intro('Behavior Lens','Where do people struggle, and how do they work around it?', 'Worked example' if example else '')
    if example:
        end=b.box(48,246,345,'Lead response','The sales team wants to know what happens between a new lead coming in and a rep replying.')
        b.cap(48,end+40,'What the team found')
        y=end+88
        for n,(txt,*_) in enumerate(items,1):
            b.num(63,y+10,n,15)
            y=b.para(95,y,txt,292,17,24)+26
    else:
        end=b.box(48,246,345,'Friction','Anything that makes work harder, slower, or more likely to go wrong.')
        y=end+42
        y=b.step(95,y,1,'Gather observations','Name the problem. Watch people work, talk to them, or read support tickets. Write one issue per note.',298)+33
        y=b.step(95,y,2,'Map each issue','Pick the quadrant that fits best. The greater the impact, the closer the note goes to the center.',298)+33
        y=b.step(95,y,3,'Look for patterns','What might explain several issues? Check your hunch with the people who do the work.',298)
        b.para(48,y+18,'A workaround can reveal a need the system misses.',342,17,24,'I',muted)
    assert y<890,y
def right(b,example):
    x=1268
    b.reading_key(x)
    if example:
        y=104
        for name,nums,body in [
            ('Critical',[4],'Some leads get no reply at all. Where does ownership get lost?'),
            ('Significant',[1,2,3,5],'Leads pile up before assignment. Territory checks delay assignment, and reps check and track leads by hand.'),
            ('Minor',[6],'An occasional extra click is a small nuisance, not a meaningful delay.')]:
            b.text(x,y,name+' impact',19,'B')
            for j,v in enumerate(nums): b.num(x+321-(len(nums)-1-j)*36,y+10,v,14,dark,14)
            y=b.para(x,y+40,body,344,17,24)+38
        b.line(x,y,x+344,y,faint)
        b.cap(x,y+37,'A clue to follow')
        y=b.para(x,y+73,'What do those spreadsheets let reps see that the official system doesn’t?',344,18,26)+42
        end=b.box(x,y,344,'Investigate',test,True)
        assert end<878,end
    else:
        y=95
        for i,(name,body) in enumerate(zip(labels,cues)):
            quadrant(b,x+15,y+11,i);b.text(x+47,y,name,19,'B')
            y=b.para(x+47,y+30,body,297,17,23)+19
        b.line(x,y,x+344,y,faint);b.cap(x,y+30,'How much does it matter?')
        y+=78
        for name,desc,col in [('Critical','Serious harm or a lost outcome.',dark),('Significant','Work suffers or needs rework.',mid),('Minor','A small nuisance.',soft)]:
            b.dot(x+11,y+9,9,col,sage if col!=dark else dark,1)
            b.text(x+35,y,name,18,'B');b.text(x+35,y+25,desc,16.5)
            y+=65
        end=b.box(x,y+5,344,'Weigh the impact','How much harm could one event do? What do small delays add up to?')
        assert end<878,end
def map_area(b,example):
    b.field(525,44,610,'Problem hypothesis','New sales leads wait too long for a first response.' if example else '')
    cx,cy=830,521
    for r,stroke in [(329,1.6),(230,1.6),(130,2.6)]:
        b.dot(cx,cy,r,None,sage if r==130 else border,stroke)
    b.line(cx-329,cy,cx+329,cy,sage,1.5);b.line(cx,cy-329,cx,cy+329,sage,1.5)
    for i,s in enumerate(labels):
        dx,dy=(1 if i%2 else -1),(1 if i>=2 else -1)
        x,y=cx+dx*310,cy+dy*277
        b.text(x,y-9,s,16,'B',dark,'center')
        b.line(cx+dx*251,cy+dy*251,cx+dx*233,cy+dy*233,sage,1.4)
        b.dot(cx+dx*233,cy+dy*233,3.2,sage)
    for r,title,fill,txt in [(329,'Minor',soft,dark),(230,'Significant',mid,ink),(130,'Critical',dark,paper)]:
        w=length(title,15,'B')+35
        b.rect(cx-w/2,cy-r-15,w,30,fill,15,border if r==329 else fill,1)
        b.text(cx,cy-r-7.5,title,15,'B',txt,'center')
    if example:
        for i,(_,dx,dy,label) in enumerate(items,1):
            b.num(cx+dx,cy+dy,i,17)
            w=length(label,15,'B')+12
            b.rect(cx+dx-w/2,cy+dy+21,w,23,paper,6)
            b.text(cx+dx,cy+dy+25,label,15,'B',ink,'center')
def draw(b,i):
    left(b,i);map_area(b,i);right(b,i)
if __name__=='__main__': export('Behavior Lens',['Blank','Worked Example'],draw,1660,940)
