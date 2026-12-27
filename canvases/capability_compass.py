"""Capability Compass. Copy and geometry come from the December 20, 2026 development notes."""
from rails import *
W,H=1660,1010
# number, name, angle in degrees, share of the radius, label width
placed=[(1,'Send documents once',126,.31,116),(2,'See where an application stands',40,.58,112),(3,'Approve simple cases without a review',146,.86,120),
 (4,'Get a better welcome pack',-22,.49,120),(5,'See every account in one place',-145,.80,92)]
def draw(b,i,title,question):
    q=question.replace('one thing, what','one thing,\nwhat')
    if i:
        y=left(b,i,title,q,('Modernize onboarding','Sales, operations, compliance, and IT each arrived with their own list.'),[],gap=0)
        b.cap(48,y+34,'What we heard');y+=64
        for n,t in [(1,'Customers send the same documents twice'),(2,'Everyone calls sales for an update'),(3,'Compliance reviews even the simple cases'),(4,'The welcome pack looks dated'),(5,'We need a new CRM')]:
            b.num(63,y+11,n,13,dark,14);y=max(b.para(88,y,t,300,16.5,22),y+22)+13
        y+=6;b.line(48,y,393,y,faint);y=b.para(48,y+16,'Would go away with the North Star',343,16.5,22,'B',rustink)+4
        for t in ['Hire more onboarding staff','A fast lane for big customers','Cancellations before day one']:
            b.dot(56,y+10,3,rust);b.text(72,y,t,16.5);y+=27
        assert y<H-68,y
    else:
        left(b,i,title,q,('Capability','What people need to be able to do, whatever ends up being built.'),
         [('Collect','Write down everything you hear. Don’t filter yet.'),('Find the North Star','The one capability that, delivered alone, would make the most other asks go away. Only one. No clear winner yet? Keep talking.'),
          ('Place the rest','Toward the North Star or away. Stronger evidence for the placement goes nearer the center.')],gap=38)
    L,R=434,W-434;cx=(L+R)/2;r=352;cy=548
    c=b.c
    b.dot(cx,cy,r,paper)
    c.setFillColor(HexColor('#F1F3F1'));c.wedge(cx-r,H-cy-r,cx+r,H-cy+r,180,180,stroke=0,fill=1)
    c.setFillColor(HexColor(soft));c.wedge(cx-r*.38,H-cy-r*.38,cx+r*.38,H-cy+r*.38,0,180,stroke=0,fill=1)
    for k,t in [(1,1.4),(.68,1.4),(.38,2)]:b.dot(cx,cy,r*k,None,sage if k<1 else border,t)
    b.line(cx-r,cy,cx+r,cy,sage,1.6)
    b.rect(cx-280,44,560,110,peach,13,rust,2);b.cap(cx-258,62,'North Star',rustink)
    if i:b.para(cx-258,90,'New customers can start using the service within a week of signing.',516,18.5,24,'B')
    else:b.line(cx-258,130,cx+258,130,rust,1.1)
    b.line(cx,cy,cx,164,rust,2.4);b.line(cx-8,174,cx,163,rust,2.4);b.line(cx+8,174,cx,163,rust,2.4)
    b.cap(cx-r+18,cy-26,'Toward');b.cap(cx-r+18,cy+14,'Away',muted)
    for k,t in [(1,'We think so'),(.68,'We’ve been told'),(.38,'We’ve seen it')]:
        w=length(t,14.5,'B')+26;yy=cy-r*k;b.rect(cx-w/2,yy-14,w,28,paper,14,sage,1.3);b.text(cx,yy-7.5,t,14.5,'B',dark,'center')
    if i:
        for n,t,a,k,tw in placed:
            x=cx+r*k*math.cos(math.radians(a));y=cy-r*k*math.sin(math.radians(a))
            b.num(x,y,n,15,dark if n==1 else sage if n<4 else muted,15)
            yy=y+22
            for l in wrap(t,tw,15,'B'):
                ww=length(l,15,'B');b.rect(x-ww/2-4,yy-2,ww+8,20,soft if n==1 else paper if n<4 else '#F1F3F1');b.text(x,yy,l,15,'B',ink,'center');yy+=19
    x=W-393;b.reading_key(x);y=88
    for n,t in [('We’ve seen it','Data, observation, or a test.'),('We’ve been told','Several people, same story.'),('We think so','One voice, a belief, or a guess.')]:
        b.line(x,y+9,x+18,y+9,sage,3);b.text(x+31,y,n,19,'B');b.text(x+31,y+30,t,17);y+=72
    y=b.para(x,y+2,'The evidence for the placement decides the ring, not who said it.',345,17,24,'I',rustink)+22
    b.line(x,y,x+345,y,faint);y+=20
    if i:rows=[('Build','Send documents once. Records show 40% are asked twice.'),('Prove first','2 has several voices behind it. 3 has one. Find out before you build.'),('Set aside','4 and 5 may be useful, but haven’t been shown to get customers started sooner.')]
    else:rows=[('Build','Strong candidate: toward, in the center.'),('Prove first','Toward, in the outer rings.'),('Set aside','Away, in any ring.')]
    for n,t in rows:
        b.text(x,y,n,18,'B',dark);y=b.para(x,y+28,t,345,17,23)+14
    y+=8;b.rect(x,y,345,H-84-y,soft,13);b.cap(x+21,y+20,'Constraints')
    if i:
        e=b.para(x+21,y+50,'Identity checks stay. We’ve seen it: they’re in the regulations.',303,17,24)
        b.para(x+21,e+12,'Live by June. We think so. Check before it shapes the design.',303,17,24)
    else:
        e=b.para(x+21,y+50,'Technology, timing, budget, or policy. Note them here. They get the same question: how do we know?',303,17,24)
        while e+40<H-94:e+=40;b.line(x+21,e,x+324,e,border,1)
