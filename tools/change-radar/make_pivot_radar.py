from pathlib import Path
import os
import fitz
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

ROOT=Path(__file__).resolve().parent
FONT=Path(os.environ.get('INTER_FONT_DIR','/usr/share/fonts/truetype/artifacts/inter'))
for name,file in [('Inter','Inter_400Regular.ttf'),('InterBold','Inter_700Bold.ttf')]:
    pdfmetrics.registerFont(TTFont(name,str(FONT/file)))
W,H=792,612
INK='#303432'; MUTED='#555D57'; SAGE='#718577'; LINE='#D6D9D5'; WHITE='#FFFFFF'; PALE='#F6F7F5'; MID='#E9EDE9'; TERR='#B76A46'
def width(s,size=10,bold=False):return pdfmetrics.stringWidth(s,'InterBold' if bold else 'Inter',size)
def text(c,x,y,s,size=10,bold=False,color=INK,align='left'):
    c.setFont('InterBold' if bold else 'Inter',size);c.setFillColor(HexColor(color))
    {'left':c.drawString,'center':c.drawCentredString,'right':c.drawRightString}[align](x,H-y,s)
def wrap(s,w,size=10,bold=False):
    out=[]
    for p in s.split('\n'):
        buf=''
        for word in p.split():
            new=(buf+' '+word).strip()
            if buf and width(new,size,bold)>w:out.append(buf);buf=word
            else:buf=new
        if buf:out.append(buf)
    return out
def block(c,x,y,s,w,size=10,leading=12.4,bold=False,color=MUTED,align='left'):
    for l in wrap(s,w,size,bold):
        text(c,x+(w/2 if align=='center' else 0),y,l,size,bold,color,align);y+=leading
    return y
def rect(c,x,y,w,h,fill=WHITE,stroke=LINE,lw=.8,r=0):
    c.setFillColor(HexColor(fill));c.setStrokeColor(HexColor(stroke));c.setLineWidth(lw)
    if r:c.roundRect(x,H-y-h,w,h,r,fill=1,stroke=1)
    else:c.rect(x,H-y-h,w,h,fill=1,stroke=1)
def line(c,x1,y1,x2,y2,color=LINE,lw=.8):
    c.setStrokeColor(HexColor(color));c.setLineWidth(lw);c.line(x1,H-y1,x2,H-y2)
def circle(c,x,y,r,fill):
    c.setFillColor(HexColor(fill));c.circle(x,H-y,r,fill=1,stroke=0)
def footer(c,kind):
    line(c,24,583,768,583)
    text(c,24,597,'Proof Sprint by Pragati Sinha | Free to use, not for resale | proofsprint.com',7.7,color=MUTED)
    text(c,768,597,kind,7.7,color=MUTED,align='right')

AXES=[{'label': 'Workflow Disruption', 'scores': [1, 2, 5], 'prompt': 'How much does this change how people work day to day?\n- Is the task flow shifting?\n- Are familiar steps or sequences changing?\n- Will this break muscle memory?'}, {'label': 'Team Capacity', 'scores': [0, 2, 4], 'prompt': 'Can the current team absorb this work, or does it exceed available bandwidth?\n- Do they have the hours and the expertise?\n- Will it stretch their ability to make good decisions under pressure?\n- Is this piling on when they’re already threadbare?'}, {'label': 'Tech/Tooling Impact', 'scores': [2, 5, 5], 'prompt': 'Does this require new tools, systems, or complex integrations?\n- Are we adding or replacing tools?\n- Will this ripple into system redesigns or data cleanup?\n- Who maintains it after launch?'}, {'label': 'Culture/Mindset Shift', 'scores': [1, 3, 5], 'prompt': 'Will this challenge current norms, habits, or unspoken ways of working?\n- Does it push against how people see their role?\n- Does it ask for a mindset shift that could trigger resistance?\n- Will this feel like "how we work" or like a foreign thing?'}, {'label': 'Stakeholder Appetite', 'scores': [2, 1, 3], 'prompt': 'Are key stakeholders fully supportive, hesitant, or resistant to this idea?\n- Are they championing it or just nodding?\n- What happens when this idea meets competing priorities?\n- Will they fight for it or ghost it?'}, {'label': 'External Dependencies', 'scores': [1, 4, 5], 'prompt': 'Will this rely on vendors, partners, or external timelines that may slow progress?\n- Do we control the timeline?\n- Are we waiting on others to deliver key pieces?\n- Is coordination straightforward or high-risk?'}]
import math
TITLE='Pivot Radar'
SUBTITLE='Anticipate the demands of a proposed change.'
colors=['#587261','#B76A46','#303432']
names=['Safe Bet','Stretch Goal','North Star']
letters=['A','B','C']
example_names=[
 'Add a checklist to the current customer system.',
 'Connect customer and account setup systems.',
 'Create self-service onboarding with automated approvals and setup.'
]

def guide(c):
    line(c,24,18,41,18,SAGE,1.8);text(c,24,31,'TOOLS FOR THINKING',8.7,True,SAGE)
    text(c,24,56,TITLE,25,True);text(c,24,73,SUBTITLE,11,False,MUTED)
    line(c,24,89,768,89,SAGE,.8);line(c,316,109,316,487,LINE,.6)
    y=116
    for t,b in [
        ('What it helps you do','See how far a proposed change will stretch the people, processes and technology affected by it. Consider how much change the organization can absorb before planning it.'),
        ('When to use it','Before taking on a new project or major change, especially when the team is already busy or has gone through other changes.'),
        ('Who to involve','People affected by the change, people who would deliver it and those whose support you need.'),
        ('Example','After a major system rollout, a team wants to improve customer onboarding. Compare a checklist, a system integration and a new way of onboarding customers.')
    ]:
        text(c,24,y,t,15,True);y=block(c,24,y+19,b,273,11,14.4)+13
    assert y<491
    text(c,338,116,'A way to work through it',16,True);y=144
    for n,(t,b) in enumerate([
        ('Name the proposed change','Use any one option column for a single change, or compare alternatives for the same goal: a small change (Safe Bet), a more substantial change (Stretch Goal) and a bold change (North Star).'),
        ('Score the stretch','Consider the team’s workload and recent changes. Score the six dimensions using the thinking prompts. 0 means little or no stretch; 5 means major stretch. A lack of capacity or support increases the score. Discuss the reasons for the scores.'),
        ('Look at the shape','Plot each option: 0 at the center, 5 at the edge. Join the six points. A small shape suggests little stretch. A spike shows one area that needs attention. A wide shape suggests demands across many areas. Use this to plan time, capacity and support.')
    ],1):
        text(c,338,y,f'{n:02d}',11,True,SAGE);text(c,368,y,t,14,True);y=block(c,368,y+19,b,400,10.9,14.1)+12
    assert y<491
    line(c,24,505,768,505,SAGE,.8)
    text(c,24,525,'A starting point for change planning.',14,True)
    assert block(c,24,543,'The radar is not a ranking of ideas or a change plan. Ask what the organization needs to absorb the change. Consider more time, resources, training or support, or delivering the change in phases.',744,10.7,13.2)<578
    text(c,24,575,'Make it your own.',9.8,True)
    text(c,24+pdfmetrics.stringWidth('Make it your own.  ','InterBold',9.8),575,'Use the scores to prompt discussion, not to make the decision for you.',9.8,color=MUTED)
    footer(c,'Guide | 1 of 3');c.showPage()

def poly(c,points,stroke,fill=None,lw=.7,dash=()):
    c.setStrokeColor(HexColor(stroke));c.setLineWidth(lw);c.setDash(*dash) if dash else c.setDash()
    p=c.beginPath();p.moveTo(points[0][0],H-points[0][1])
    for x,y in points[1:]:p.lineTo(x,H-y)
    p.close()
    if fill:c.setFillColor(HexColor(fill))
    c.drawPath(p,fill=bool(fill),stroke=1);c.setDash()

def point(cx,cy,r,i):
    ang=math.pi*i/3
    return (cx+r*math.sin(ang),cy-r*math.cos(ang))

def marker(c,x,y,i,color):
    c.setStrokeColor(HexColor(color));c.setFillColor(HexColor(WHITE));c.setLineWidth(1.3)
    if i==0:c.circle(x,H-y,2.7,stroke=1,fill=1)
    elif i==1:c.rect(x-2.5,H-y-2.5,5,5,stroke=1,fill=1)
    else:poly(c,[(x,y-3.6),(x+3.6,y),(x,y+3.6),(x-3.6,y)],color,WHITE,1.1)

def radar(c,example):
    cx,cy,r=625,327,80
    for lvl in range(1,6):
        poly(c,[point(cx,cy,r*lvl/5,k) for k in range(6)],LINE,None,.7)
    for i in range(6):
        px,py=point(cx,cy,r,i);line(c,cx,cy,px,py,LINE,.65)
    if example:
        for j in reversed(range(3)):
            vals=[a['scores'][j] for a in AXES]
            pts=[point(cx,cy,r*v/5,i) for i,v in enumerate(vals)]
            poly(c,pts,colors[j],None,1.6,(() if j==0 else (5,3) if j==1 else (1.5,2.4)))
            for px,py in pts:marker(c,px,py,j,colors[j])
    for lvl in range(6):
        px,py=point(cx,cy,r*lvl/5,0)
        text(c,px+6,py+3,str(lvl),8.2,False,MUTED)
    labels=[('Workflow\nDisruption',625,226),('Team\nCapacity',727,269),('Tech/Tooling\nImpact',727,376),('Culture/Mindset\nShift',625,420),('Stakeholder\nAppetite',523,376),('External\nDependencies',523,269)]
    for label,x,y in labels:
        for k,word in enumerate(label.split('\n')):text(c,x,y+11*k,word,9.3,True,INK,'center')
    # Marker shapes and distinct line patterns keep plotted options readable in grayscale.
    for i,x in enumerate([484,581,682]):
        line(c,x,475,x+14,475,colors[i],1.5);marker(c,x+7,475,i,colors[i]);text(c,x+19,478,letters[i]+' '+names[i],8.4,True,colors[i])
    text(c,625,492,'0 = little or no stretch   5 = major stretch',8.6,False,MUTED,'center')

def tool(c,example=False):
    text(c,24,34,TITLE,23,True);text(c,24,51,SUBTITLE,10.7,False,MUTED)
    text(c,768,23,'1. Name the change. Use one or more columns.',9.6,True,INK,'right')
    text(c,768,36,'2. Score each dimension from 0 to 5.',9.6,True,INK,'right')
    text(c,768,49,'3. Plot the shape and identify the demands.',9.6,True,INK,'right')
    if example:text(c,768,62,'Illustrative scenario; original spreadsheet scores.',8.3,False,TERR,'right')
    line(c,24,69,768,69,SAGE,.8)
    text(c,24,86,'Goal / context',10,True)
    if example:text(c,111,86,'Reduce onboarding delays. The team has just completed a major system rollout.',10.2)
    else:line(c,111,89,768,89,LINE,.7)
    for i,x in enumerate([24,275,526]):
        rect(c,x,98,242,48,WHITE,LINE,.7)
        text(c,x+8,112,f'Option {letters[i]} ({names[i]})',10.2,True,colors[i])
        if example:assert block(c,x+8,126,example_names[i],226,9.6,11.6,False,INK)<=150
    text(c,24,162,'Score the stretch given workload and recent changes',11.2,True)
    text(c,24,175,'Higher = more stretch, including less capacity or support.',8.8,False,MUTED)
    text(c,481,162,'Plot the stretch',11.2,True)
    text(c,481,175,'Mark each score on its axis. Join the six points.',8.8,False,MUTED)
    tx=24;ty=185
    widths=[88,27,27,27,278]
    assert sum(widths)==447
    heads=['Change\nDimension','A','B','C','Thinking Prompt']
    header=31
    x=tx
    for j,(w,title) in enumerate(zip(widths,heads)):
        rect(c,x,ty,w,header,MID,LINE,.7)
        for k,v in enumerate(title.split('\n')):text(c,x+(w/2 if j in (1,2,3) else 6),ty+13+10*k,v,9.4,True,INK,'center' if j in (1,2,3) else 'left')
        x+=w
    y=ty+header
    for idx,a in enumerate(AXES):
        h=8+10*len(wrap(a['prompt'],widths[-1]-12,8.6))
        label=a['label']
        x=tx
        for j,w in enumerate(widths):
            rect(c,x,y,w,h,WHITE,LINE,.65)
            if j==0:
                end=block(c,x+6,y+13,label,w-12,9.2,11.2,True,INK)
                assert end<=y+h
            elif j in (1,2,3) and example:
                text(c,x+w/2,y+h/2+4,str(a['scores'][j-1]),12.5,True,colors[j-1],'center')
            elif j==4:
                end=block(c,x+6,y+10,a['prompt'],w-12,8.6,10.0,False,MUTED)
                assert end<=y+h+4,(idx,label,end,y+h)
            x+=w
        y+=h
    assert y<=561
    radar(c,example)
    if example:
        rect(c,481,505,287,55,PALE,LINE,.65)
        text(c,488,519,'What the change would need',9.8,True)
        assert block(c,488,532,'A: fits routine work. B: plan technical support and partner timelines. C: phase the project around team capacity.',273,8.9,10.4,False,INK)<=562
    else:
        rect(c,481,505,287,55,WHITE,LINE,.65)
        text(c,488,519,'What the change would need',9.8,True)
        text(c,488,533,'What time, resources or support would help?',8.6,False,MUTED)
    footer(c,'Worked example | 3 of 3' if example else 'Canvas | 2 of 3');c.showPage()

if __name__=='__main__':
    c=canvas.Canvas(str(ROOT/'canvas.pdf'),pagesize=(W,H))
    c.setTitle(TITLE+' Guide and Tool');c.setAuthor('Pragati Sinha | Proof Sprint')
    guide(c);tool(c);tool(c,True);c.save()
    with fitz.open(ROOT/'canvas.pdf') as d:
        for i,name in enumerate(['guide.png','canvas.png','example.png']):
            d[i].get_pixmap(matrix=fitz.Matrix(3.2,3.2),alpha=False).save(ROOT/name)
