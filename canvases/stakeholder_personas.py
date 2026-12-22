"""Stakeholder Personas. The six personas and their questions come from the recovered concept notes."""
from rails import *
W,H=2116,1180
people=[('User','Lived experience','How work actually happens, including friction and workarounds.','What makes your work harder than it needs to be?'),
 ('Expert','Domain knowledge','Business rules and exceptions.','What would someone unfamiliar with this area overlook?'),
 ('Connector','Relationships and dependencies','Other groups the change affects.','Who else needs to be part of this conversation?'),
 ('Builder','Feasibility and implementation','Technical constraints, and what it takes to build.','What would it take to make this work?'),
 ('Decider','Priorities and trade-offs','Business priorities, decisions, and acceptable trade-offs.','What matters most when we have to choose?'),
 ('Steward','Long-term ownership and integrity','Governance, sustainability, and ongoing ownership.','What needs to remain true after we deliver this change?')]
example=[('Dana, field engineer','She photographs every receipt because the upload times out. Is that where the first week goes?'),
 ('Luis, payroll','He knows which claims need a second approval, and why. Which rules are never written down?'),
 ('Mei, regional coordinator','She mentioned that contractors use a different form. Who else does?'),
 ('Sam, finance systems','He can say whether the upload limit can change, and what depends on it.'),
 ('Ruth, finance director','When speed and control pull in different directions, which one gives?'),
 ('Nobody yet','The policy’s last owner left in the spring. Who keeps the rules current now?')]
def draw(b,i,title,question):
    if i:
        left(b,i,title,question.replace('me understand','me\nunderstand'),('Slow expense claims','Claims take three weeks to get paid. The first meeting had four finance managers in it.'),
         [('Start with a question','They want to know where the three weeks go, so they can’t only ask the people who set the policy.'),('Find who can help','Dana has no say in the policy. She knows more than anyone about how it feels to use it.'),
          ('Notice who’s missing','There’s no Steward. Whatever they fix could drift again.')])
    else:
        left(b,i,title,question.replace('me understand','me\nunderstand'),('What it is','Six kinds of insight you might need, and who could give them to you. They aren’t job titles.'),
         [('Start with a question','What do you need to understand? Write it at the top.'),('Find who can help','Put a name beside each kind of insight you need. Add what you’d ask them.'),
          ('Notice who’s missing','Which boxes are empty? What wouldn’t you hear because of that?')],
         'The question in each box is one way to open the conversation. Skip the ones you don’t need.')
    L,R=434,W-434;gap=16;w=(R-L-2*gap)/3;top=162;h=448
    b.rect(L,44,R-L,96,paper,13,sage,1.6);b.cap(L+22,61,'What do I need to understand?')
    if i:b.text(L+22,92,'Why do expense claims take three weeks to get paid?',19,'B')
    else:b.line(L+22,118,R-22,118,border,1)
    for k,(n,kind,what,q) in enumerate(people):
        x=L+(k%3)*(w+gap);y=top+(k//3)*(h+gap);miss=i and k==5
        b.rect(x,y,w,78,peach if miss else soft,13);b.rect(x,y+50,w,28,peach if miss else soft)
        b.rect(x,y,w,h,None,13,rust if miss else border,2 if miss else 1.4)
        b.text(x+20,y+15,n,22,'B',rustink if miss else dark);b.text(x+20,y+46,kind,16,'R',muted)
        e=b.para(x+20,y+96,what,w-40,16.5,22.5);e=b.para(x+20,e+8,'“'+q+'”',w-40,16.5,22.5,'I',rustink)
        yy=y+218;b.line(x+20,yy,x+w-20,yy,faint)
        b.text(x+20,yy+16,'Who could that be?',15,'B',muted)
        if i:b.text(x+20,yy+42,example[k][0],18,'B',rustink if miss else ink)
        b.text(x+20,yy+92,'What do I need from them?',15,'B',muted)
        if i:end=b.para(x+20,yy+118,example[k][1],w-40,16.5,22.5);assert end<=y+h-8,(n,end)
    assert top+2*h+gap<H-64
    if i:items=[('Rank isn’t the test','Four finance managers can explain the policy. None of them has submitted a claim this year.'),('One new name leads to another','Mei didn’t know the answer. She knew who else was affected, and that was more useful.'),
        ('An empty box','The rules have no owner. That could explain why nobody can say which ones still apply.')]
    else:items=[('Same person, two boxes','Someone can be both an Expert and a Steward. Ask them both kinds of question.'),('All Deciders','You’ll hear what matters to the business. You may not hear how the work gets done.'),
        ('An empty box','You might not need it. Or you might not have noticed who’s missing.'),('Rank isn’t the test','A person’s importance here comes from what they can help you understand.')]
    right(b,'What to look for',items,('Insight, not influence','The question isn’t who has the most power. It’s who can help you understand this.'))
