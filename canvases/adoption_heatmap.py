"""Adoption Heatmap. Gaps, lenses, evidence levels, and signs come from the 04 Adoption Gaps Tool source."""
from design import *
W,H=2116,1240
lenses=[('Usage Reality','What the data shows'),('Resistance Patterns','Where people resist'),('Environment Factors','What the org is doing to help or hurt')]
gaps=[('Intent Gap','Is the tool pointed at the right problem?',['Only compliance fields completed','Users cannot articulate what the tool replaced','The “why” was told once at launch and never repeated']),
 ('Process Gap','Does it fit the work?',['Steps where users drop off, skip, or duplicate work','Teams built parallel spreadsheets','No workflows were retired or simplified']),
 ('Behavior Gap','Are old habits winning?',['Usage spikes before check-ins, then drops','Senior performers resist, and junior staff follow their lead','Managers do not use the tool themselves']),
 ('Capability Gap','Can people do it?',['Errors and support tickets clustered in one role','People do not ask for help publicly','Training was a single session at launch']),
 ('Accountability Gap','Does anyone own it?',['Usage data exists, but no one acts on it','Adoption dropped, and no one escalated','Everyone’s job and no one’s job'])]
levels=['None','Suspected','Confirmed','Severe']
means=['No evidence either way. That’s an absence of signal, not an absence of the problem.','One source, unconfirmed. Flag it, but don’t act on it yet.','At least two independent sources agree. This is a real failure.','Confirmed, and it’s blocking adoption.']
example=[
 [(2,'Only the status fields get filled in. The usage data and the team leads agree.'),(2,'“It’s for management to track us.” It came up in the survey and in interviews.'),(2,'Bought so leaders could see status. The request and launch email agree.')],
 [(3,'Handoff steps are skipped. The data shows it, and so did walking through two projects.'),(3,'Every team keeps its own handoff spreadsheet. People told us, and we’ve seen the files.'),(2,'The weekly status email never went away. It’s in the process guide and in people’s inboxes.')],
 [(2,'Updates spike before the Monday review, then drop. People say that’s when they catch up.'),(1,'One team lead says new hires copy the senior staff, who don’t use it.'),(2,'Managers ask for status in Slack and get it. The messages and the survey agree.')],
 [(0,'Few errors and few tickets. People may be fine, or they may not be trying.'),(1,'One person said they’d rather not ask for help in front of the team.'),(1,'One training session, at launch. Only the sponsor thinks that’s the reason.')],
 [(1,'The usage report goes to IT. They don’t think anyone reads it.'),(1,'One manager noticed the drop by accident, at license renewal.'),(1,'IT says the project team left after launch. Nobody has named a new owner.')]]
tints=[paper,soft,mid,dark]
def mark(b,x,y,level,r=11,invert=False):
    """An open ring is unmarked. A dash means None, so the two can't be confused."""
    edge=paper if invert else dark
    if level==3:b.dot(x,y,r,edge,edge,1.6);return
    b.dot(x,y,r,paper,edge,1.6)
    if level==0:b.line(x-r*.45,y,x+r*.45,y,edge,1.8)
    elif level in (1,2):
        c=b.c;c.setFillColor(HexColor(edge));c.wedge(x-r,b.h-y-r,x+r,b.h-y+r,90,-90*level,stroke=0,fill=1)
def draw(b,i,title,question):
    b.cap(48,48,'Proof Sprint')
    if i:b.line(202,48,202,61,border,1.3);b.cap(217,48,'Worked example',muted,size=12.6)
    y=b.para(46,86,title.replace(' ','\n',1),366,44,49,'B')
    y=b.para(48,y+15,question.replace('people using','people\nusing'),345,21,29)
    if i:
        y=b.box(48,y+32,345,'A project tracker','It’s been live for a year. Teams were supposed to run their projects in it. Most don’t, and there’s a plan to train everyone again.')
        steps=[('Say what you think','More training is the going theory, so that’s what goes at the top.'),
               ('Look in three places','The usage data, the people, and the setup all point to handoffs. Very little points to training.'),
               ('Find the pattern','The Process Gap is the darkest row. The Intent Gap probably came first.')]
    else:
        y=b.box(48,y+32,345,'What it is','One page for working out why people aren’t using a tool you already have, before anyone books more training.')
        steps=[('Say what you think','Write down why you believe people aren’t using it. The rest of the board tests that.'),
               ('Look in three places','Start with any gap. Check what the data shows, where people resist, and what the org is doing. Fill in the circle to show how strong the evidence is, and whether the gap is blocking adoption.'),
               ('Find the pattern','One or two gaps usually stand out. Which one could be causing the others?')]
    for n,(t,body) in enumerate(steps,1):y=b.step(95,y+46,n,t,body,298)
    if not i:
        b.line(48,y+42,393,y+42,faint);b.cap(48,y+72,'Using this board')
        y=b.para(48,y+104,'The line in each box is one sign to look for. Yours may look different. Leave a box open if you have nothing to put in it.',343,17,25)
    assert y<H-80,y
    L,R=434,W-434;x0=644;gap=12;w=(R-x0-2*gap)/3;top=232;h=146;vg=10
    b.rect(L,44,R-L,96,paper,13,sage,1.6);b.cap(L+22,61,'Adoption hypothesis')
    if i:b.text(L+22,92,'We think people aren’t using the tracker because they need more training.',19,'B')
    else:b.text(L+22,93,'We think people aren’t using [tool] because [reason].',17.5,'R',muted)
    for c,(name,sub) in enumerate(lenses):
        x=x0+c*(w+gap);b.text(x,160,name,21,'B',dark);b.text(x,189,sub,16,'R',muted);b.line(x,219,x+w,219,sage,2)
    for r,(name,q,signs) in enumerate(gaps):
        yy=top+r*(h+vg)
        b.text(L,yy+16,name,19.5,'B',ink);b.para(L,yy+46,q,190,16.5,22,'R',muted)
        for c in range(3):
            x=x0+c*(w+gap)
            if i:
                lev,note=example[r][c];inv=lev==3
                b.rect(x,yy,w,h,tints[lev],12,border if not inv else dark,1.4)
                mark(b,x+27,yy+27,lev,invert=inv)
                b.text(x+48,yy+18,levels[lev],16.5,'B',paper if inv else ink)
                end=b.para(x+16,yy+52,note,w-30,16,21.5,'R',paper if inv else ink);assert end<=yy+h-4,(note,end-yy)
            else:
                b.rect(x,yy,w,h,paper,12,border,1.4);mark(b,x+27,yy+27,None)
                b.para(x+50,yy+18,signs[c],w-64,15.5,20,'R',muted)
    ys=top+5*h+4*vg+18;bw=(R-L-gap)/2
    for n,(name,hint,answer) in enumerate([
      ('Primary failure point','Which gap could be causing the others?','Probably intent. The tracker was set up to show status, not to help with handoffs, so teams built spreadsheets. More training probably won’t help.'),
      ('Still unknown','What can’t the evidence tell you yet?','Would people use the tracker if it handled handoffs? Is anyone struggling and not saying so?')]):
        x=L+n*(bw+gap);b.rect(x,ys,bw,118,soft,12)
        b.text(x+18,ys+15,name,18.5,'B')
        end=b.para(x+18,ys+44,answer if i else hint,bw-36,16.5,22,'R',ink if i else muted);assert end<=ys+116
    assert ys+118<H-62,ys
    x=W-393;b.reading_key(x,'What it means');y=100
    for lev,(name,body) in enumerate(zip(levels,means)):
        mark(b,x+11,y+10,lev);b.text(x+36,y,name,19,'B');y=b.para(x+36,y+32,body,308,17,24)+34
    if i:end=b.box(x,y+8,345,'Don’t count the boxes','The Process Gap has the most evidence, and it’s what stops people today. Fix only that, and the tracker is still pointed at the wrong problem.',True)
    else:end=b.box(x,y+8,345,'Gaps stack','An Intent Gap breeds Process and Behavior Gaps as people work around a tool never pointed at the right problem. Look at all five before you pick one.',True)
    assert end<H-80,end
