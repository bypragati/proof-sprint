"""MVP Funnel. The central question, four filters, and three steps come from the recovered concept notes."""
from rails import *
W,H=2116,1240
filters=[('Urgency','Is now the right time to address this?'),('Consequence','What happens if we delay it?'),('Learning','What will delivering this first teach us?'),('Scopeability','Can we deliver a small but valuable slice?')]
example=[('Cut the time customers wait for a quote',[(1,'Two competitors now quote the same day.'),(1,'People book someone else while they wait.'),(1,'Will customers trust a price based on photos?'),(1,'Start with one repair: leaking taps.')]),
 ('Reduce missed appointments',[(1,'One visit in six is missed.'),(1,'Each one costs a technician two hours.'),(0,'We’re confident reminders work.'),(1,'Text reminders in one region.')]),
 ('Grow repeat business',[(0,'It’s been steady for two years.'),(0,'Nothing gets worse if it waits.'),(1,'What brings people back?'),(0,'It needs customer accounts first.')]),
 ('Give managers one view of every job',[(0,'The daily call covers it for now.'),(0,'Annoying, but not harmful.'),(0,'We know what they’d look at.'),(0,'It needs data from every branch.')]),None]
def draw(b,i,title,question):
    q=question.replace('belong in','belong\nin')
    if i:
        left(b,i,title,q,('Online booking','A home repair company is planning its first online booking service. Four objectives are competing for the first release.'),
         [('Identify','Each one is a business objective. Nobody is arguing about features yet.'),('Filter','Every objective gets a yes or no, with the reason beside it.'),
          ('Decide','Two are front-runners. Photo-based quotes test whether customers trust a price without a visit.')])
    else:
        left(b,i,title,q,('What it is','One page for choosing what to tackle first, so you end up with the smallest useful first release.'),
         [('Identify','List two to five business objectives. Leave the features for later.'),('Filter','Ask all four questions about each one. Answer yes or no, and add a short note on why.'),
          ('Decide','Choose one or two front-runners. Then name the objective for the first phase and say why.')],
         'If you’ve written a feature, ask what it’s for. Name the outcome the feature would improve.')
    L,R=434,W-434;ow=272;cw=(R-L-ow)/4;top=140;rh=122
    b.rect(L,44,R-L,96,soft,13);b.rect(L,110,R-L,30,soft)
    b.text(L+18,62,'Business objective',18,'B',dark);b.text(L+18,90,'Two to five',15.5,'R',muted)
    for k,(n,d) in enumerate(filters):
        x=L+ow+k*cw;b.text(x+16,62,n,18,'B',dark);b.para(x+16,88,d,cw-26,15,19,'R',muted)
    for r in range(5):
        y=top+r*rh;b.line(L,y,R,y,sage if r==0 else border,1.6 if r==0 else 1.2)
        row=example[r] if i else None
        if row:b.para(L+18,y+20,row[0],ow-34,17.5,23,'B')
        elif not i:b.text(L+18,y+20,str(r+1),17,'B',sage)
        for k in range(4):
            x=L+ow+k*cw+16
            if i and not row:continue
            yes=row and row[1][k][0]
            for dx,t,on in [(0,'Yes',row and yes),(66,'No',row and not yes)]:
                b.dot(x+dx+7,y+29,7,dark if on else paper,dark if (on or not row) else border,1.5)
                b.text(x+dx+20,y+20,t,16,'B' if on else 'R',ink if (on or not row) else sage)
            if row:b.para(x,y+52,row[1][k][1],cw-26,15.3,20)
    bottom=top+5*rh
    for k in range(4):b.line(L+ow+k*cw,top,L+ow+k*cw,bottom,faint,1.2)
    b.line(L,top,L,bottom,border,1.2);b.line(R,top,R,bottom,border,1.2)
    # The table narrows into a decision
    fy=bottom+168;inset=250
    c=b.c;p=c.beginPath()
    for n,(x,y) in enumerate([(L,bottom),(R,bottom),(R-inset,fy),(L+inset,fy)]):(p.moveTo if n==0 else p.lineTo)(x,H-y)
    p.close();c.drawPath(p,**b.style(soft,sage,1.6))
    cx=(L+R)/2;b.text(cx,bottom+20,'One or two front-runners',18.5,'B',dark,'center')
    if i:
        b.text(cx,bottom+58,'Cut the time customers wait for a quote',18,'B',ink,'center');b.text(cx,bottom+88,'Reduce missed appointments',18,'B',ink,'center')
    b.rect(L+inset,fy,R-L-2*inset,206,paper,13,dark,2)
    x=L+inset+24;w=R-L-2*inset-48
    b.cap(x,fy+22,'First-phase objective')
    if i:b.para(x,fy+50,'Cut the wait for a quote, starting with leaking taps.',w,20,27,'B')
    b.line(x,fy+98,x+w,fy+98,faint);b.text(x,fy+112,'Why this one?',16.5,'B',dark)
    if i:b.para(x,fy+138,'Both front-runners matter now. This one also tells us whether customers will trust a price without a visit. Reminders can follow.',w,16.3,21.5)
    assert fy+206<H-64,fy
    right(b,'What it means',[('A yes for Urgency','There is a reason to act now, such as a new deadline or growing customer losses.'),('A yes for Consequence','Waiting would cost you something you can describe.'),
      ('A yes for Learning','The test would answer a question that affects the next investment.'),('A yes for Scopeability','A small slice would still be useful on its own.'),('Don’t add up the yeses','The notes matter more than the count. One strong reason can outweigh three weak ones.')],
      ('Smaller isn’t the goal','A smaller solution isn’t a better MVP if it’s solving the wrong problem first.'))
