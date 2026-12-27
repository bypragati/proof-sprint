"""Run this file to regenerate the lean and detailed boards."""
from design import *

# Area, lean prompt, aim, and original detailed prompts.
areas={1: ('Problem Check',
     'What needs solving?',
     'Check that we understand the problem.',
     ['What exact problem are we trying to solve?',
      'Why does this need solving now?',
      'What evidence shows this is the right problem?',
      'How are people working around this today?',
      "What's the cost of leaving things as they are?"]),
 2: ('Key Players',
     'Who needs to be involved?',
     'Understand who needs to support this work.',
     ['Who has the most to gain from this change?',
      'Where are we seeing the strongest resistance?',
      'Which teams will face the biggest disruption?',
      'What support do we have from leadership?',
      'Who needs to change how they work?']),
 3: ('Resource Reality',
     'What can we realistically support?',
     'Check if we have the resources that we need.',
     ['What specific skills does this project need?',
      'Where are the key resource gaps?',
      'Which experts need to be involved?',
      'How long would this realistically take?',
      "What's our true budget threshold?"]),
 4: ('Technical Viability',
     'What is technically possible?',
     'Assess if the solution is technically possible.',
     ['What technical foundations need to be in place?',
      'Which systems would this touch?',
      'Where are the critical dependencies?',
      'What data does this depend on, and does it exist in a usable form?',
      'What security requirements must we meet?',
      'How complex would implementation be?']),
 5: ('Change Capacity',
     'Can we absorb this change now?',
     'Test if we can handle this change.',
     ['What other changes are in progress?',
      'Where do we see change fatigue?',
      'Which teams are most prepared?',
      'What support structures exist?',
      'How will we handle resistance?']),
 6: ('Red Flags',
     'What could go wrong?',
     'Identify what could go wrong early.',
     ['Which assumptions need testing?',
      'What could derail this project?',
      'Where are our blind spots?',
      'Which dependencies worry us most?',
      'What external factors could impact us?']),
 7: ('Value Check',
     'Is this still worth pursuing?',
     'Check whether it’s still worth it.',
     ['What specific benefits would this deliver?',
      'How quickly would we see returns?',
      'Where would we save money?',
      'What efficiency gains could we expect?',
      'How would we measure success?']),
 8: ('New Normal',
     'How will work change?',
     'Understand how work will change.',
     ['Which roles need to change?',
      'What new skills must teams develop?',
      'How will workflows be different?',
      'What training gaps do we see?',
      'Where will collaboration need to improve?']),
 9: ('Success Signals',
     'What would success look like?',
     'Define what good looks like.',
     ['What metrics would prove success?',
      'Which improvements should we see first?',
      'How would user experience change?',
      'What feedback would indicate progress?',
      'Where should we see the biggest gains?']),
 10: ('Greenlight Check',
      'Are we ready to proceed?',
      'Decide whether to go ahead.',
      ['What critical elements are still missing?',
       'Where do we need more confidence?',
       'Which risks remain unaddressed?',
       "What's our fallback position?",
       'How ready are we to proceed?'])}

W,H=2280,1240
L,R=434,W-434
gap=26
col=(R-L-4*gap)/5
end=H-83
def sides(b,detail):
    b.intro('Scope Check','Is this project worth pursuing?','Detailed canvas' if detail else 'Lean canvas')
    y=b.box(48,214,345,'What it is','A closer look at a new project, while your options are still open, before you commit to it.')
    y=b.step(95,y+46,1,'Explore & diverge','Start with Problem Check. Follow the arrows through the first seven areas. The arrows guide the inquiry; they aren’t a script.',298)
    y=b.step(95,y+42,2,'Pause & reassess','Stop at Value Check. Given what you’ve learned, are the benefits worth the effort?',298)
    y=b.step(95,y+42,3,'Distill & converge','If the project still makes sense, start at New Normal and move left. Describe the change, how you’ll measure it, and whether you’re ready.',298)
    b.line(48,y+34,393,y+34,faint)
    b.cap(48,y+68,'Using this canvas')
    body=('Pick the questions that matter for this project. You can skip the rest. Use the lean canvas to capture answers.' if detail else 'Write one idea per note. If you get stuck, try a question from the detailed canvas.')
    b.para(48,y+102,body,343,17,25)
    x=W-393
    b.reading_key(x)
    y=99
    for code,title,body in [
        ('01–06','What would it take?','Understand the problem, people, and resources before exploring technology. Check what the team can absorb.'),
        ('07','Is it worth it?','Weigh the benefits against the time, cost, and strain on the people doing the work.'),
        ('08–10','Are we ready?','Check that you can describe how work will change and how you’ll know it’s better.')]:
        accent=code=='07'
        b.rect(x,y-4,71,29,peach if accent else soft,14)
        b.text(x+35.5,y+3,code,14,'B',rustink if accent else dark,'center')
        b.text(x+82,y,title,18,'B')
        y=b.para(x,y+41,body,345,17,25)+37
    y=b.box(x,y+2,345,'At Value Check','It’s fine to pause, ask for more evidence, or stop here.',True)
    b.cap(x,y+61,'Open questions')
    y=b.para(x,y+97,'What do you still need to check? Who could help?',337,17,25)
    for k in range(4): b.line(x,y+48+k*52,x+345,y+48+k*52,border,1)
    assert y+48+3*52<end+2,y+48+3*52
def arrow(b,x,y,dx,dy,color=dark):
    u=math.hypot(dx,dy)
    vx,vy=dx/u,dy/u
    a=x+dx;b2=y+dy
    b.line(x,y,a,b2,color,1.9)
    for sign in [-1,1]:b.line(a,b2,a-6*vx+sign*4*vy,b2-6*vy-sign*4*vx,color,1.9)
def area(b,n,x,y,w,h,detail):
    title,short,aim,qs=areas[n]
    accent=n==7
    fill,dc,stroke=(peach,rustink,rust) if accent else (soft,dark,border)
    b.rect(x,y,w,49,fill,11);b.rect(x,y+27,w,22,fill)
    b.rect(x,y,w,h,None,11,stroke,1.65 if accent else 1.24)
    b.text(x+16,y+17,'%02d'%n,15,'B',dc)
    b.text(x+48,y+14,title,19,'B',ink)
    assert length(title,19,'B')<w-58
    if accent:
        for k in [0,7]: b.rect(x+w-31+k,y+17,4,15,rust,1)
    if not detail:
        b.para(x+16,y+66,short,w-32,17,24,color=muted);return
    row=b.para(x+15,y+62,aim,w-29,14.5,18.5,'B')+8
    for question in qs:
        b.dot(x+17,row+7,2.25,sage)
        row=b.para(x+27,row,question,w-39,14.5,18.5)+6
    if row-6>y+h-8:print('Overflow',n,row-6-(y+h-8))
def draw(b,i):
    sides(b,i)
    b.field(L,44,R-L,'Vision statement')
    b.text(L+214,60,'Write what you hope this project will achieve. A rough first draft is fine.',16,color=muted)
    b.cap(L,168,'Explore & diverge')
    b.line(L+197,175,R,175,faint)
    top=200;high=326;low=top+high+gap;last=low+high
    def X(k):return L+k*(col+gap)
    for k,n in enumerate([1,2,4,5,7]):
        pair=k in (1,3);x=X(k)
        area(b,n,x,top,col,high if pair else 2*high+gap,i)
        if pair:
            area(b,n+1,x,low,col,high,i)
            arrow(b,x+col/2,low-gap+5,0,gap-10)
        if k<4:arrow(b,x+col+5,(low if pair else top)+high/2,gap-10,0)
    b.cap(L,last+24,'Distill & converge')
    b.line(L+209,last+31,R-412,last+31,faint)
    b.cap(R-154,last+25,'Continue if worthwhile',rustink,'right',12.5)
    arrow(b,R-col/2,last+7,0,48,rustink)
    bottom=last+62
    mid=365;outside=(R-L-2*gap-mid)/2
    for n,x,w in [(10,L,outside),(9,L+outside+gap,mid),(8,R-outside,outside)]:
        area(b,n,x,bottom,w,end-bottom,i)
        if n!=10:arrow(b,x-5,(bottom+end)/2,10-gap,0)
if __name__=='__main__':export('Scope Check',['Lean','Detailed'],draw,W,H)
