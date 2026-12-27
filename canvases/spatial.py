"""Two spatial work surfaces. Items and their positions follow the approved examples."""
from design import *
from behavior_lens import quadrant
from render import intro
def compass(b,title,q,i):
    y=intro(b,title,q,'Worked example' if i else 'Blank')
    cx,cy=868,545
    b.field(cx-318,44,636,'Problem hypothesis','Poor lead scoring causes low conversion.' if i else '')
    labels=['Real problems','Assumed solutions','Perceived constraints','Wants and wishes']
    prompts=['Issues people report or observe, expressed as problems rather than proposed solutions.',
             'Which fixes sound useful? Would they solve the right problem?',
             'Which limits have we taken for granted? Have we tested them?',
             'What would people like to see or do? What needs might lie behind a wish?']
    for r in [350,245,136]:
        b.dot(cx,cy,r,None,sage if r<150 else border,2.6 if r<150 else 1.6)
    b.line(cx-350,cy,cx+350,cy,sage,1.5);b.line(cx,cy-350,cx,cy+350,sage,1.5)
    x=b.w-393;b.reading_key(x)
    ry=100
    for k,(name,ask) in enumerate(zip(labels,prompts)):
        dx,dy=(1 if k%2 else -1),(1 if k>=2 else -1)
        b.text(cx+dx*324,cy+dy*296-8,name,16,'B',dark,'center')
        b.line(cx+dx*268,cy+dy*268,cx+dx*248,cy+dy*248,sage,1.4)
        b.dot(cx+dx*248,cy+dy*248,3,sage)
        quadrant(b,x+15,ry+10,k);b.text(x+46,ry,name,19,'B')
        ry=b.para(x+46,ry+31,ask,295,17,23)+22
    b.line(x,ry,x+344,ry,faint);b.cap(x,ry+32,'What backs it up?');ry+=76
    for r,lab,fill,body in [(136,'Strong evidence',dark,'Seen, tested, or measured'),(245,'Some evidence',mid,'A few observations'),(350,'Little or no evidence',soft,'Guesses or opinions')]:
        w=length(lab,15,'B')+35
        b.rect(cx-w/2,cy-r-15,w,30,fill,15,border if r==350 else fill)
        b.text(cx,cy-r-7.5,lab,15,'B',paper if r==136 else ink,'center')
        b.dot(x+10,ry+9,9,fill,sage);b.text(x+34,ry,lab,17,'B')
        b.text(x+34,ry+24,body,16);ry+=67
    assert ry<930,ry
    if i:
        data=[('2+ hour waits linked to lower conversion.',-66,-49,'Long waits'),('Rebuild the scoring model.',212,-209,'Scoring model'),('A live view of unclaimed leads might help.',296,-55,'Live view'),('Reps say rules for territories cause delays.',-169,119,'Territory rules'),('A dashboard for each rep.',219,201,'Rep dashboard')]
        y=b.box(48,y+25,345,'Lead response','The team wants to rebuild lead scoring. How well does the evidence support that fix?')
        b.cap(48,y+32,'What the team gathered');y+=78
        for num,(txt,dx,dy,lab) in enumerate(data,1):
            b.num(63,y+10,num,15);y=b.para(95,y,txt,291,17,24)+16
            b.num(cx+dx,cy+dy,num,17)
            w=length(lab,15,'B')+12
            b.rect(cx+dx-w/2,cy+dy+20,w,23,paper,6);b.text(cx+dx,cy+dy+24,lab,15,'B',ink,'center')
            if num==1:b.num(cx+dx-26,cy+dy-21,'N',13,rustink,13)
        b.box(48,y,345,'Focus','Check the causes of slow response before committing to a scoring rebuild.',True)
    else:
        y=b.box(48,y+33,345,'Problem hypothesis','Write the problem as you understand it today. Be ready to change your mind.')
        for n,(a,c) in enumerate([('Gather the inputs','Collect requests, ideas, limits, and observations. Put one on each note. Wait to sort them.'),('Map what you gathered','Pick the quadrant by input type. Move the note toward the center as its evidence grows.'),('Choose a focus','Which problems deserve attention? Which need more evidence? Which can you set aside for now?')],1):
            y=b.step(95,y+34,n,a,c,298)
    b.num(x+15,ry+22,'N',15,rustink,14);b.text(x+45,ry+12,'North Star tag',18,'B',rustink)
    end=b.para(x,ry+50,'If you solved one well-supported problem, which other requests might fall away?',345,17,24)
    assert end<935 and y<893,(end,y)
def field(b,title,q,i):
    y=intro(b,title,q,'Worked example' if i else 'Blank')
    b.field(557,44,920,'Validated problem statement','Leads go unanswered when nobody owns the handoff.' if i else '')
    x=555;top=232;w=300;h=219;gap=14
    colors=[('#E3EFE2','#405D42','Green'),('#FCF0BF','#775417','Yellow'),('#F9E2DF','#903E34','Red')]
    for col,title in enumerate(['Safe Bet','Stretch Goal','North Star']):
        xx=x+col*(w+gap)
        b.text(xx+w/2,173,title,21,'B',rustink if col==2 else ink,'center')
        b.line(xx,211,xx+w,211,rust if col==2 else sage,2)
    for r,title in enumerate(['People','Process','Technology']):
        yy=top+r*(h+gap)
        b.text(x-18,yy+h/2-10,title,18,'B',dark,'right')
        for c in range(3):
            xx=x+c*(w+gap)
            b.rect(xx,yy,w,h,paper,12,border,1.4)
    side=b.w-393;b.reading_key(side)
    if not i:
        y=b.box(48,y+34,345,'Validated problem','Start with a problem you have evidence for. What other ways could you solve it?')
        for k,(title,body) in enumerate([('Explore by row','What could people do differently? What could change in the process or the technology?'),('Vary the ambition','Try starting with the ideal. Work back to a stretch goal, then a smaller step. Use one note per idea.'),('Choose one lens','Use the same question to tag every idea. What would have to change to turn a red idea green?')],1):
            y=b.step(95,y+35,k,title,body,296)
        b.para(48,y+32,'A box can hold several ideas or stay empty. Have you considered changes to people, process, and technology?',343,17,24,'I',muted)
        y=104
        for name,question,values in [('Feasibility','Can we do it?',['Can do now','Might work, needs digging','Blocked or unrealistic']),('Appetite','Do people want it?',['Strong support','Mixed or unclear','No appetite']),('Confidence','Will it solve the problem?',['Strong evidence','Some evidence; uncertain','Little or no evidence'])]:
            b.text(side,y,name,20,'B');b.text(side,y+32,question,17);y+=73
            for (fill,fg,label),value in zip(colors,values):
                b.rect(side,y,75,26,fill,7);b.text(side+37.5,y+6,label,14,'B',fg,'center')
                b.para(side+87,y+4,value,260,16,21);y+=36
            y+=44
        b.box(side,y,345,'Reading the colors','The tags show each idea through one lens. Use them to decide what to explore next.')
    else:
        y=b.box(48,y+35,345,'Lead response','The team needs someone to pick up every lead. What could change, from a daily assignment to live routing?')
        for n,(title,body) in enumerate([('Explore by row','People could own the queue, a rule could set a time limit, or the CRM could assign leads.'),('Vary the ambition','Name an owner now, rotate the role next, or hire a whole team.'),('Choose one lens','The team asked what it could do now, so every idea is tagged for feasibility.')],1):
            y=b.step(95,y+41,n,title,body,294)
        b.para(48,y+32,'Some cells hold several ideas. Others are intentionally empty.',344,17,24,'I',muted)
        data=[(0,0,0,'Name one rep to own the inbound queue each day.'),(0,0,0,'Name a backup rep for absences.'),(0,1,1,'Rotate an on-call sales rep for live leads.'),(0,2,2,'Hire a dedicated inbound response team.'),(1,0,0,'Check unassigned leads at 10 am and 2 pm.'),(1,1,0,'Require leads to be accepted or reassigned within 30 minutes.'),(2,0,1,'Add a CRM alert for leads unclaimed after 10 minutes.'),(2,1,1,'Auto-assign leads to available sales reps.'),(2,2,2,'Route leads using real-time availability and urgency.')]
        for j,(r,c,t,txt) in enumerate(data):
            xx=x+c*(w+gap)+10;yy=top+r*(h+gap)+12+(102 if j==1 else 0)
            fill,fg,tag=colors[t]
            height=94 if j<=1 else 117
            b.rect(xx,yy,w-20,height,fill,9);b.cap(xx+13,yy+10,tag,fg,size=12.3)
            assert b.para(xx+13,yy+31,txt,w-46,15.6,20)<yy+height
        b.text(side,104,'Chosen lens',20,'B');b.text(side,139,'Feasibility',25,'B',dark)
        y=b.para(side,191,'The team can test new roles and rules now. CRM changes need review. There is no budget for new staff or complex routing.',344,17,25)+52
        for (fill,fg,tag),desc in zip(colors,['Can do now','Might work, needs digging','Blocked or unrealistic']):
            b.rect(side,y,22,22,fill,5);b.text(side+36,y+2,tag,18,'B',fg);b.text(side+36,y+31,desc,17);y+=83
        y=b.box(side,y+12,345,'Discuss','Can we test clear ownership first? What would it take to make the red ideas possible?',True)
        b.para(side,y+42,'The colors reflect feasibility only. They do not tell us which idea will work best.',344,17,24,'I',muted)
def spatial(b,slug,name,q,idx):
    (compass if slug=='requirements-compass' else field)(b,name,q,idx)
