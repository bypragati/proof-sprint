"""Proof Bar. Anchors, the above and below line, and the timeline dots come from the original article."""
from rails import *
W,H=2116,1180
red,yellow='#B93A32','#E9BE4E'
anchors=[('Pure Assumption','One person’s opinion or gut feeling. No backing.'),('Anecdotal Agreement','Multiple voices have mentioned it. No hard proof yet.'),
 ('Observed in Action','You’ve seen it happen. Real behavior. Real situation.'),('Data Point Exists','You have some data (survey, ticket trend, etc.) that supports it.'),
 ('Pattern Confirmed','The behavior or signal repeats across teams or time.'),('Multi-Source Proof','Evidence from different angles aligns. Data, behavior, and stakeholder agreement all point to the same conclusion.')]
fills=[paper,'#F3F7F3',soft,'#DCE7DE',mid,'#AFC5B4']
# column, vertical slot (1 is nearest the bar, negative is below it), dot, title, why it sits there
notes=[(0,1,red,'AI booking assistant','The founder saw a demo last month.'),(1,1,None,'Dark mode','A few customers have asked.'),
 (2,1,None,'Waitlist for full days','Front desks already keep one on paper.'),(3,1,None,'Group bookings','18% of calls ask for it.'),
 (4,1,yellow,'Calendar sync','Requested in every region, two years running.'),
 (1,-1,yellow,'New payment provider','Two managers worry about fees.'),(4,-1,None,'Password resets','The top support ticket every month.'),
 (5,-1,red,'Failed reminders','Logs, no-shows, and front desks all agree.')]
def marker(b,x,y,c,r=9):b.dot(x,y,r,c,ink if c==yellow else c,1.4)
def draw(b,i,title,question):
    if i:
        left(b,i,title,question,('Next year’s roadmap','A company makes booking software for salons. Eight ideas are competing for the first half of the year.'),
         [('Place by proof','Each idea goes where its evidence puts it, not where enthusiasm would.'),('Go above or below','Five are opportunities. Three protect what’s already there.'),
          ('Add the dots','Two are marked for this quarter. They’re at opposite ends of the bar.')])
    else:
        left(b,i,title,question,('What it is','One line for sorting ideas by how much proof you have, before anyone ranks them by impact or effort.'),
         [('Place by proof','Put each idea along the bar. How much proof do you actually have that it’s worth doing?'),('Go above or below','Above the bar is an opportunity. Below it is a threat.'),
          ('Add the dots','Mark perceived urgency. A dot doesn’t change the evidence position.')],
         'Go fast the first time. Come back later and ask what evidence backs each placement. The anchors are reference points, not scores or gates.')
    L,R=434,W-434;cw=(R-L)/6;top,bar,bh,bot=84,474,200,1060
    b.cap(L,48,'Opportunity');b.text(L+138,45,'Unlocks growth, expansion, or innovation',16.5,'R',muted)
    b.rect(L,top,R-L,bot-top,None,13,border,1.4)
    for k in range(1,6):b.line(L+k*cw,top,L+k*cw,bot,faint,1.2)
    for k,(n,d) in enumerate(anchors):
        x=L+k*cw;b.rect(x,bar,cw,bh,fills[k],0,sage,1.4)
        b.text(x+14,bar+14,str(k),22,'B',dark);b.text(x+14,bar+46,n,16.5,'B')
        b.para(x+14,bar+72,d,cw-24,14.5,19,'R',ink)
    b.cap(L,bot+18,'Threat');b.text(L+84,bot+15,'Defends the core, reduces risk, or responds to instability',16.5,'R',muted)
    b.text(R,45,'More proof to the right',16.5,'R',muted,'right')
    if i:
        for k,s,dot,t,why in notes:
            nh=124;x=L+k*cw+10;w=cw-20;yy=bar-22-nh if s>0 else bar+bh+22
            b.rect(x,yy,w,nh,'#FBFBF7',6,sage,1.3)
            end=b.para(x+12,yy+13,t,w-(38 if dot else 20),16.5,21,'B')
            b.para(x+12,end+5,why,w-22,14.8,19.5,'R',muted)
            if dot:marker(b,x+w-17,yy+20,dot)
    x=W-393
    if i:items=[('Red dot, low proof','The founder wants the booking assistant this quarter, but the demo is the only backing.'),
        ('Red dot, strong proof','The logs, no-shows, and front desks support the reminder problem as well as its urgency.'),
        ('A slow burn','Calendar sync has two years of evidence but isn’t marked for this quarter.'),]
    else:items=[('Clustered left','Many ideas rest on opinions or early signals. Which need investigation?'),('All below the line','Most ideas protect the existing business. Is that intentional?'),
        ('Red dot, low proof','Urgency is not evidence. What would you need to know before committing?'),('Ideas drifting right','New evidence supports these ideas. Check what it establishes.'),('Dots disappearing','Urgency may have changed. Check the reason separately from the proof.')]
    b.reading_key(x,'What to look for')
    b.rect(x,84,345,112,soft,13)
    for yy,c,t in [(112,red,'Urgent this quarter'),(140,yellow,'Important in 6 to 12 months')]:marker(b,x+27,yy,c);b.text(x+48,yy-9,t,16.5)
    b.text(x+20,161,'No dot: no timeline pressure identified',16.5)
    y=232
    for n,t in items:
        b.line(x,y+9,x+18,y+9,sage,3);b.text(x+31,y,n,19,'B');y=b.para(x+31,y+32,t,314,17,24)+34
    end=b.box(x,y+4,345,*(('A choice, not a score','The bar doesn’t say what to build. It shows the team which conversation to have first.') if i else ('Proof before priority','Separate urgency from evidence before ranking ideas.')),True);assert end<H-68,end
