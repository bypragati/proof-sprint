from pathlib import Path
import os, fitz
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
ROOT=Path(__file__).resolve().parent
FONT=Path(os.environ.get('INTER_FONT_DIR','/usr/share/fonts/truetype/artifacts/inter'))
for name,file in [('Inter','Inter_400Regular.ttf'),('InterBold','Inter_700Bold.ttf')]:
    pdfmetrics.registerFont(TTFont(name,str(FONT/file)))
W,H=792,612
INK='#303432'; MUTED='#555D57'; SAGE='#718577'; LINE='#D6D9D5'; WHITE='#FFFFFF'; PALE='#F6F7F5'; TERR='#B76A46'
TITLE='Invisible Work Canvas'; SUB='Uncover the hidden work a change creates.'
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
def block(c,x,y,s,w,size=10,leading=12.4,bold=False,color=MUTED):
    for l in wrap(s,w,size,bold):
        text(c,x,y,l,size,bold,color);y+=leading
    return y
def rect(c,x,y,w,h,fill=WHITE,stroke=LINE,lw=.7):
    c.setFillColor(HexColor(fill));c.setStrokeColor(HexColor(stroke));c.setLineWidth(lw)
    c.rect(x,H-y-h,w,h,fill=1,stroke=1)
def line(c,x1,y1,x2,y2,color=LINE,lw=.7):
    c.setStrokeColor(HexColor(color));c.setLineWidth(lw);c.line(x1,H-y1,x2,H-y2)
def footer(c,kind,page):
    line(c,24,583,768,583)
    text(c,24,597,'Proof Sprint by Pragati Sinha | Free to use, not for resale | proofsprint.com',7.7,color=MUTED)
    text(c,768,597,f'{kind} | {page} of 5',7.7,color=MUTED,align='right')
def header(c,part,example):
    text(c,24,34,TITLE,23,True);text(c,24,51,SUB,10.7,color=MUTED)
    if part==1:
        inst=['Describe the proposed change.','Compare before and after.','Consider three possible outcomes.']
    else:
        inst=['List the work the change creates.','Estimate added hours; check capacity.','Decide whether the change is worth it.']
    for i,t in enumerate(inst,1):
        text(c,535,21+13*(i-1),f'{i if part==1 else i+3}.',9.4,True,SAGE)
        text(c,551,21+13*(i-1),t,9.4,True)
    text(c,768,63,('Illustrative example: coffee shop | ' if example else 'Canvas | ')+f'Part {part} of 2',8.4,color=TERR if example else MUTED,align='right')
    line(c,24,70,768,70,SAGE,.8)
def guide(c):
    line(c,24,18,41,18,SAGE,1.8);text(c,24,31,'TOOLS FOR THINKING',8.7,True,SAGE)
    text(c,24,56,TITLE,25,True);text(c,24,73,SUB,11,color=MUTED)
    line(c,24,89,768,89,SAGE,.8);line(c,316,109,316,487,LINE,.6)
    y=116
    for t,b in [
        ('What is it?','A way to see the tasks, fixes and upkeep that a proposed change creates but that may not be part of the project plan.'),
        ('When to use it','Before you commit to a new process, tool or other change.'),
        ('Who to involve','The people doing the work today, those who will carry it after the change, and the person who can make the decision.'),
        ('What you need','A clear idea of the proposed change and the problem it should solve. Rough estimates of added hours are fine. Ask the people who do the work.')]:
        text(c,24,y,t,15,True);y=block(c,24,y+19,b,273,11,14.4)+13
    assert y<490,y
    text(c,338,116,'A way to work through it',16,True);y=144
    for n,(t,b) in enumerate([
        ('Describe the change','Separate the proposed change from the problem it aims to solve.'),
        ('Compare before and after','Include informal fixes and workarounds. Check whether the change addresses the problem.'),
        ('Test three possible outcomes','Consider failure, low adoption and success. What work does each create?'),
        ('List the invisible work','For each process step, name who does it now and after the change. Add new steps, note the extra tasks and estimate added hours per week. Mark work that disappears, changes hands or multiplies.'),
        ('Check the burden','Count steps that disappear. Add up new hours. Do the roles fit the work, and do those people have room?'),
        ('Decide with eyes open','Use capacity, ownership and fit with the problem to guide your decision: go, pilot or stop and rethink.')],1):
        text(c,338,y,f'{n:02d}',11,True,SAGE);text(c,368,y,t,13.5,True)
        y=block(c,368,y+18,b,400,10.6,13.1)+7
    assert y<497,y
    line(c,24,505,768,505,SAGE,.8)
    text(c,24,525,'Worth remembering',14,True)
    assert block(c,24,543,'New work is not always bad. But a change that adds work without taking any away can compound the load on a team. Know who will carry it, and whether it solves the right problem.',744,10.7,13.5)<578
    text(c,24,575,'Make it your own.',9.8,True)
    text(c,24+pdfmetrics.stringWidth('Make it your own.  ','InterBold',9.8),575,'Use the canvas to inform your judgment. The decision prompts are not an automatic verdict.',9.8,color=MUTED)
    footer(c,'Guide',1);c.showPage()

def section(c,y,label,desc):
    text(c,24,y,label,13.5,True);text(c,24,y+14,desc,9.6,color=MUTED)

def box(c,x,y,w,h,label,prompt,answer=None,sz=10.2):
    rect(c,x,y,w,h);text(c,x+9,y+15,label,11.1,True)
    yy=block(c,x+9,y+30,prompt,w-18,9.4,11.4)
    if answer:
        yy=block(c,x+9,yy+6,answer,w-18,sz,sz+2.6,color=INK)
        assert yy-(sz+2.6)<=y+h-5,(label,yy,y+h)

def part1(c,example):
    header(c,1,example)
    section(c,86,'The Change',"What you're changing, and the problem it solves.")
    fields=[
        ('What are we changing?','Describe the change itself, not its goal or benefit.','Launch a digital loyalty rewards program with app-based punch cards and exclusive offers.'),
        ('What problem does this solve?', "What's broken, and what does it cost to leave it as-is?", "Foot traffic is down 15% year over year. Owner Maria sees fewer regulars and spots some at Starbucks. She hopes rewards will win them back.")]
    for i,(l,p,a) in enumerate(fields):box(c,24+i*376,108,368,91,l,p,a if example else None)
    section(c,218,'Before & After','The real work, including the parts no one documents.')
    fields=[
        ('Before the change',"How does this work get done today, including the workarounds and informal fixes no one documents?","Maria, Jake and Sam take orders at the counter and remember regulars' usual drinks. A line builds from 7-9am and service gets rushed. Tom and Aisha now visit 2-3 times a week instead of daily."),
        ('After the change',"What does the work look like after the proposed change? Name what disappears, what shifts, and what's new.","Customers earn a free drink every 10 visits and get double-points alerts. Maria tracks visits and sends offers to lapsed regulars. Staff add app steps to ordering. No work is removed.")]
    for i,(l,p,a) in enumerate(fields):box(c,24+i*376,240,368,111,l,p,a if example else None)
    box(c,24,357,744,67,'Are we solving the problem?','What problem does the Before state reveal that this change does not address?', 'Tom confirms he mobile-orders at Starbucks to skip the wait. The loyalty app does not address the morning queue.' if example else None)
    section(c,443,'Reality Check','Answer honestly, not optimistically.')
    fields=[
        ('What if it fails?','If it fails, does anything still improve, and what would that teach you?', 'If rewards fail to bring regulars back, the wait remains. Tom says some mornings he cannot wait 15 minutes. Loyalty may not be the problem.'),
        ('What if no one uses it?',"If no one adopts it, whose day actually changes? Does the original problem persist?", 'Staff explain an app with little payoff. Maria fixes points errors. Asking about the app slows orders and may worsen the queue.'),
        ('What if it works?', "If it's adopted, what new expectations, dependencies, or commitments does success lock you into?", 'Staff handle broken points, wifi issues and free drinks. People without smartphones may feel left out. More visits could make the rush worse.')]
    for i,(l,p,a) in enumerate(fields):box(c,24+i*251,465,242,109,l,p,a if example else None,9.8)
    footer(c,'Worked example' if example else 'Canvas',4 if example else 2);c.showPage()

ROWS=[
    ['Take orders','Jake, Sam, Maria','Same staff + app steps','Teach downloads, troubleshoot, ask about app mid-rush, update points manually','4','Multiplies'],
    ['Process payment','Jake, Sam, Maria','Counter staff; Maria on disputes','Point errors, free-drink claims, glitches that slow the line','2','Multiplies'],
    ['Customer service','Jake, Sam, Maria','Maria on app disputes','Lost points, double-charge claims, reward disputes, comp drinks','3','Changes Hands'],
    ['Train staff','Maria','Maria','Train each hire on app; write what-if guide; cover feature updates','1','Multiplies'],
    ['Manage promotions','Maria','Maria','Learn the backend, write copy, schedule pushes, resolve alerts and unsubscribes','3','Multiplies'],
    ['Maintain app technology','No one','Maria + app vendor','Broken updates, wifi outages, support, monthly fees and data security checks','3','Multiplies'],
]
def table(c,example):
    xs=[24,142,242,352,572,640,768]
    heads=['Process Step','Today: Who?','After: Who?','Invisible Work Created?','Est. hrs/wk','How Work Changes?']
    y=109;hh=24;rh=26
    rect(c,24,y,744,hh,PALE)
    for i,h in enumerate(heads):
        yy=block(c,xs[i]+5,y+10,h,xs[i+1]-xs[i]-10,9,10.2,True,INK)
        assert yy-10.2<y+hh
    y+=hh
    for r,row in enumerate(ROWS):
        rect(c,24,y,744,rh,WHITE)
        if example:
            for i,v in enumerate(row):
                color=TERR if i==5 and v=='Multiplies' else INK
                yy=block(c,xs[i]+5,y+9.5,v,xs[i+1]-xs[i]-10,8.6,9.4,color=color)
                assert yy-9.4<=y+rh-2,(r,i,v,yy,y+rh)
        y+=rh
    for x in xs[1:-1]:line(c,x,109,x,y)
    return y

def part2(c,example):
    header(c,2,example)
    section(c,85,'The Invisible Work This Creates',"List every piece of invisible work the change creates. Estimate added hours per week; use extra copies if needed.")
    end=table(c,example);assert end==289
    text(c,24,302,'How work changes:',9.1,True)
    text(c,118,302,'Disappears  |  Changes Hands  |  Multiplies (includes new work)',9.1,color=MUTED)
    text(c,24,319,'Pattern Check',12.3,True)
    # One instance of the repeated Notion pattern-check questions.
    yy=block(c,24,333,'How many process steps disappear with this change? If zero, name why.',365,9.4,11.3,True,INK)
    if example: text(c,24,yy+1,'Zero. The app adds work or moves it to Maria.',9.8,color=INK)
    yy=block(c,400,333,'Are the new additional hours landing on people who have room and whose role fits this work?',368,9.4,11.3,True,INK)
    if example: text(c,400,yy+1,'No. Maria has no spare capacity.',9.8,color=INK)
    line(c,24,365,768,365,SAGE,.7)
    text(c,24,380,'Invisible Work Summary',12.3,True)
    for i,(l,p,a) in enumerate([
        ('Added hours per week','Roughly, across everyone.','16 hrs/week'),
        ('Who carries most of it','Name the role or team.','Maria (est. 12 hrs/week)'),
        ('Current capacity','e.g. already running at 90%.','Already working 60 hrs/week')]):
        x=24+i*251;rect(c,x,386,242,42);text(c,x+7,398,l,10,True);text(c,x+7,410,p,8.6,color=MUTED)
        if example:text(c,x+7,423,a,9.5,True)
    text(c,24,442,"If we don't plan for this invisible work, what happens?",10.6,True)
    text(c,24,454,'Name the most likely failures, not a general risk.',9.2,color=MUTED)
    if example:
        text(c,24,466,'Maria spends more time fixing points and comping drinks. Staff explain the app mid-rush; customers wait longer.',9.3)
    line(c,24,474,768,474,SAGE,.7)
    text(c,24,487,'Decision',12.3,True)
    text(c,92,487,'Is this change still worth it, with eyes open to the invisible work?',9.6,color=MUTED)
    for i,(l,p) in enumerate([('Capacity','People carrying it have room.'),('Ownership','Someone has accepted the work.'),('Lever','This is the right change for the problem.')]):
        x=24+i*251
        text(c,x,500,l,9.7,True)
        text(c,x,512,p,9.0)
    statuses=[('GO','All three met.'),('PILOT','One is unproven. Test it with a named owner.'),('STOP / RETHINK','One fails outright.')]
    for i,(l,p) in enumerate(statuses):
        x=24+i*251;rect(c,x,519,242,26,PALE if example and i==2 else WHITE)
        rect(c,x+6,524,8,8,WHITE,SAGE,.7)
        if example and i==2:
            line(c,x+7,528,x+10,531,SAGE,1.2);line(c,x+10,531,x+14,524,SAGE,1.2)
        text(c,x+19,531,l,9.2,True);text(c,x+19,541,p,8.3,color=MUTED)
    if example:
        text(c,24,555,'Capacity and lever fail. Ownership is not agreed. App: $3,000 setup + $150/month + about $1,000/month of Maria’s time.',8.8)
        text(c,24,566,'A second morning barista (est. $800/month) may address the queue instead.',8.8)
    else:
        text(c,24,556,'Why?',9.6,True);line(c,57,559,768,559)
    text(c,24,577,'Decision maker: '+('Maria Chen, Owner' if example else '____________________________________'),9.1,True)
    text(c,530,577,'Date: '+('January 22, 2025' if example else '____________________________'),9.1,True)
    footer(c,'Worked example' if example else 'Canvas',5 if example else 3);c.showPage()

if __name__=='__main__':
    assert sum(int(r[4]) for r in ROWS)==16
    c=canvas.Canvas(str(ROOT/'canvas.pdf'),pagesize=(W,H))
    c.setTitle(TITLE+' Guide and Tool');c.setAuthor('Pragati Sinha | Proof Sprint')
    guide(c);part1(c,False);part2(c,False);part1(c,True);part2(c,True);c.save()
    with fitz.open(ROOT/'canvas.pdf') as d:
        for i,name in enumerate(['guide.png','canvas.png','canvas-part-2.png','example-1.png','example-2.png']):
            assert SUB in d[i].get_text()
            d[i].get_pixmap(matrix=fitz.Matrix(3.2,3.2),alpha=False).save(ROOT/name)
            d[i].get_pixmap(matrix=fitz.Matrix(1.55,1.55),alpha=False).save('/tmp/invisible-work-'+str(i)+'.png')
