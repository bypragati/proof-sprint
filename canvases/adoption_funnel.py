"""Adoption Funnel. Stages come from the older Funnel canvas. Drop-off cues come from it and the 04 Adoption Gaps Tool source."""
from design import *
W,H=2116,1240
stages=[('Aware','They know it exists.'),('Trained','They were shown how.'),('Tried','They actually used it.'),('Used','They use it weekly.'),('Sustained','They keep using it after rollout.')]
drops=[('Heard about it, never shown how','Do they know why it exists and what it replaces?'),
 ('Shown how, never opened it','Is there a point in the work where they need it?'),
 ('Tried it, then drifted back','What do they do when it doesn’t do what they need?'),
 ('Used it, then stopped','What were they using it for, and what do they use now?')]
count=[120,108,96,36,24]
source=['Launch email and team meetings','Attendance list','First logins','Usage report, month 3, without the rush before the Monday review','Same report, month 12']
found=['Most were new hires who joined after the launch session.','Mostly people whose projects were about to end.','Many went back to their own handoff spreadsheets.','Not clear yet. It only came up at license renewal.']
def shape(b,pts,fill,edge,t=1.6):
    c=b.c;p=c.beginPath();p.moveTo(pts[0][0],b.h-pts[0][1])
    for x,y in pts[1:]:p.lineTo(x,b.h-y)
    p.close();c.drawPath(p,**b.style(fill,edge,t))
def draw(b,i,title,question):
    b.cap(48,48,'Proof Sprint')
    if i:b.line(202,48,202,61,border,1.3);b.cap(217,48,'Worked example',muted,size=12.6)
    y=b.para(46,86,title.replace(' ','\n',1),366,44,49,'B')
    y=b.para(48,y+15,question.replace('people after','people\nafter'),345,21,29)
    if i:
        y=b.box(48,y+32,345,'A project tracker','It’s been live for a year. Teams were supposed to run their projects in it. Most don’t, and there’s a plan to train everyone again.')
        steps=[('Say who it’s for','The tracker was meant for 120 people. That’s the 100%.'),
               ('Mark each stage','Each number comes from something the team could check, not from a guess about how it’s going.'),
               ('Find the drop','Sixty people tried it and didn’t keep using it. That’s where to look first.')]
    else:
        y=b.box(48,y+32,345,'What it is','One page for seeing how far people get with a new tool, and where they leave.')
        steps=[('Say who it’s for','Count the people the tool was meant for. That’s your 100%.'),
               ('Mark each stage','Count people at each stage. Record how you know. Label estimates.'),
               ('Find the drop','Find the biggest drop, then ask the people who stopped what got in their way.')]
    for n,(t,body) in enumerate(steps,1):y=b.step(95,y+46,n,t,body,298)
    if not i:
        b.line(48,y+42,393,y+42,faint);b.cap(48,y+72,'Using this board')
        y=b.para(48,y+104,'Adapt stages to the tool. Compare the same group over time. Check whether anyone skipped a stage before assuming they stopped.',343,17,25)
    assert y<H-80,y
    L,R=434,W-434;fx,fw=712,420;cx=fx+fw/2;bx=1190;top=226;bh=112;pitch=164
    b.rect(L,44,R-L,96,paper,13,sage,1.6);b.cap(L+22,61,'Who it’s for')
    if i:b.text(L+22,92,'The project tracker was meant for 120 people across eight project teams.',19,'B')
    else:b.text(L+22,93,'[Tool] was meant for [number] people: [who they are].',17.5,'R',muted)
    for x,w,s in [(L,fw+fx-L,'How many people got this far?'),(bx,R-bx,'What happened to the rest?')]:
        b.text(x,164,s,20,'B',dark);b.line(x,199,x+w,199,sage,2)
    fills=[soft,'#DCE7DE',mid,'#AFC5B4','#95B09C'];full=4*pitch+bh
    half=lambda y:(fw-250*(y-top)/full)/2
    for n,(name,sub) in enumerate(stages):
        yy=top+n*pitch
        b.text(L,yy+10,name,21,'B',ink);b.text(L,yy+40,sub,16.5,'R',muted)
        if i:
            b.para(L,yy+66,source[n],250,14.5,18.5,'I',rustink)
            w=fw*count[n]/count[0];b.rect(cx-w/2,yy,w,bh,fills[n],8,sage,1.4)
            b.text(cx,yy+26,str(count[n]),30,'B',ink,'center');b.text(cx,yy+66,str(round(100*count[n]/count[0]))+'%',17,'R',ink,'center')
        else:
            b.text(L,yy+70,'How you know:',14.5,'I',rustink)
            a,z=half(yy),half(yy+bh);shape(b,[(cx-a,yy),(cx+a,yy),(cx+z,yy+bh),(cx-z,yy+bh)],fills[n],sage)
            b.line(cx-54,yy+58,cx+16,yy+58,dark,1.3);b.text(cx+24,yy+42,'people',15,'R',ink)
            b.line(cx-54,yy+92,cx+16,yy+92,dark,1.3);b.text(cx+24,yy+76,'%',15,'R',ink)
    for n,(name,q) in enumerate(drops):
        yc=top+n*pitch+(bh+pitch)/2;h=144;yy=yc-h/2;big=i and n==2
        edge=rust if big else border
        b.line(cx,yc,bx-12,yc,edge,1.6);b.line(bx-19,yc-6,bx-12,yc,edge,1.6);b.line(bx-19,yc+6,bx-12,yc,edge,1.6);b.dot(cx,yc,4,edge)
        b.rect(bx,yy,R-bx,h,paper,12,edge,2 if big else 1.4)
        b.text(bx+18,yy+16,name,18,'B',rustink if big else ink)
        b.para(bx+18,yy+44,q,R-bx-36,16,21,'R',muted)
        if not i:b.line(bx+18,yy+118,bx+80,yy+118,dark,1.3);b.text(bx+88,yy+102,'people',15,'R',ink)
        if i:
            lost=str(count[n]-count[n+1]);b.text(bx+18,yy+96,lost,24,'B',rustink if big else ink)
            end=b.para(bx+66,yy+92 if length(found[n],16)>R-bx-84 else yy+101,found[n],R-bx-84,16,20.5);assert end<=yy+h-2
    ys=top+full+30;gap=12;bw=(R-L-gap)/2
    for n,(name,hint,answer) in enumerate([
      ('The drop to look into','Which one would you want to understand first?','After people try it. Training reached 108 of 120. Ask the 60 who stopped why the tracker didn’t fit their work.'),
      ('Who to ask','Who was there when it happened?','Some of the 60 who drifted back, and a few of the 24 who stayed. What’s different about their work?')]):
        x=L+n*(bw+gap);b.rect(x,ys,bw,118,soft,12);b.text(x+18,ys+15,name,18.5,'B')
        end=b.para(x+18,ys+44,answer if i else hint,bw-36,16.5,22,'R',ink if i else muted);assert end<=ys+116,answer
    assert ys+118<H-62,ys
    x=W-393;b.reading_key(x,'What to look for');y=100
    guide=[('Seats aren’t people','Compare the licenses you pay for with the people who are active. They’re rarely the same number.'),
     ('One visit','People who opened it once and never came back may have hit friction. A login count won’t show that.'),
     ('A spike before the review','A pre-review spike may show people updating for the review, not using the tool day to day.'),
     ('Who is missing?','A total can hide a whole team. Look at the numbers by role if you can.')]
    if i:guide=[('Seats aren’t people','All 120 licenses are paid for. After a year, 24 people use them every week.'),
     ('One visit','96 people logged in at least once. On its own, that number looks like a success.'),
     ('A spike before the review','With the Monday rush counted, Used would look healthier than it is.'),
     ('Who is missing?','Twelve were never trained. Most joined after launch. Check how new hires learn to use the tracker.')]
    for n,t in guide:
        b.line(x,y+9,x+18,y+9,sage,3);b.text(x+31,y,n,19,'B');y=b.para(x+31,y+33,t,314,17,24)+40
    end=b.box(x,y+6,345,'Trained isn’t adopted','An attendance list tells you who was in the room.',True);assert end<H-80,end
