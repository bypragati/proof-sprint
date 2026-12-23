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
TITLE='AI Use Case Brief'
SUBTITLE='Define a concrete AI use case.'
def header(c,example=False):
    text(c,24,34,TITLE,23,True);text(c,24,51,SUBTITLE,10.7,False,MUTED)
    text(c,768,27,'Start with one pain point.',10,True,INK,'right')
    text(c,768,42,'Keep answers short. Mark assumptions.',9.5,False,MUTED,'right')
    if example:text(c,768,56,'Fictional worked example',9,False,TERR,'right')
    line(c,24,66,768,66,SAGE,.8)
def field(c,x,y,w,h,n,title,hint,answer='',example=False):
    rect(c,x,y,w,h,WHITE,LINE,.7)
    text(c,x+8,y+14,f'{n:02d}',9,True,SAGE)
    text(c,x+28,y+14,title,11,True)
    if hint:
        end=block(c,x+28,y+27,hint,w-38,8.7,10.6,False,MUTED)
    else:end=y+25
    if example:
        assert block(c,x+8,end+5,answer,w-16,10.5,13,False,INK)<=y+h+7,(n,answer,end,y+h)
def workflow(c,x,y,w,h,n,title,hint,steps,example=False):
    rect(c,x,y,w,h,PALE,LINE,.75)
    text(c,x+8,y+15,f'{n:02d}',9,True,SAGE);text(c,x+28,y+15,title,11.3,True)
    assert block(c,x+28,y+29,hint,w-38,9,11.2,False,MUTED)<y+48
    top=y+45;rh=(h-45)/3
    for i,s in enumerate(steps):
        yy=top+rh*i
        rect(c,x+7,yy,w-14,rh-5,WHITE,LINE,.5,2)
        circle(c,x+19,yy+15,6.5,SAGE);text(c,x+19,yy+18,str(i+1),8,True,WHITE,'center')
        if example:assert block(c,x+32,yy+14,s,w-48,10.1,12.1,False,INK)<=yy+rh+3,(n,i)
def guide(c):
    line(c,24,18,41,18,SAGE,1.8);text(c,24,31,'TOOLS FOR THINKING',8.7,True,SAGE)
    text(c,24,56,TITLE,25,True);text(c,24,73,SUBTITLE,11,False,MUTED)
    line(c,24,89,768,89,SAGE,.8);line(c,316,109,316,487,LINE,.6)
    y=116
    for title,body in [
        ('What it helps you do','Use ten short prompts to turn one pain point into a use case people can picture, discuss and refine. A use case describes what starts a situation, who does what, and how AI might help.'),
        ('When to use it','When you have a specific pain point and an AI idea worth exploring. Before designing a pilot or committing to a solution.'),
        ('Who to involve','People familiar with the process and those who may help build or test the idea.'),
        ('Example','Sorting support tickets: rather than saying “AI for support,” show how a new ticket is routed today and what AI might do differently.')
    ]:
        text(c,24,y,title,15,True);y=block(c,24,y+19,body,273,11,14.4)+13
    assert y<491
    text(c,338,116,'A way to work through it',16,True);y=144
    for n,(t,b) in enumerate([
        ('Name one scenario','Use prompts 1-5 to name the use case, business process, problem, actors and trigger. Choose a real event and roles, not individual names.'),
        ('Show today and with AI','In prompts 6 and 7, show three key steps today and three with AI. Use concrete actions. What would AI do? Where does a person review or take over? Think of the proposed flow as an idea to test.'),
        ('Describe what would make it worthwhile','In prompts 8-10, name the information AI would need, expected value and one or two key performance indicators (KPIs) you would watch. Mark estimates and unknowns. Check that a business colleague can picture the scenario and a builder knows what to ask next.')
    ],1):
        text(c,338,y,f'{n:02d}',11,True,SAGE);text(c,368,y,t,14,True);y=block(c,368,y+19,b,400,10.9,14.1)+12
    assert y<491
    line(c,24,505,768,505,SAGE,.8);text(c,24,525,'A sketch, not a specification.',14,True)
    assert block(c,24,543,'Keep answers short. The sketch explains a possible use case; it does not prove that AI is the right solution or that the idea will work. Use it to decide what to investigate next.',744,10.7,13.2)<578
    text(c,24,575,'Make it your own.',9.8,True)
    text(c,24+pdfmetrics.stringWidth('Make it your own.  ','InterBold',9.8),575,'Use the prompts to shape a conversation. Capture what you know and mark what is still unclear.',9.8,color=MUTED)
    footer(c,'Guide | 1 of 3');c.showPage()
def tool(c,example=False):
    header(c,example)
    field(c,24,74,350,60,1,'Use case title','Short action phrase.','Suggest ticket type and priority',example)
    field(c,384,74,384,60,2,'Business area / process','Which area or process is this in?','Customer support: sorting new tickets.',example)
    field(c,24,141,744,61,3,'Primary problem (one sentence)','What problem are you trying to solve?','Agents read and classify each ticket manually; urgent tickets can wait in the general queue.',example)
    field(c,24,209,366,66,4,'Primary actors','Which roles are involved? Not names.','Customer, support agent.',example)
    field(c,400,209,368,66,5,'Trigger','What real event starts this use case?','A customer submits a ticket to the general inbox.',example)
    workflow(c,24,284,366,173,6,'Today: 3 key steps (as-is)','What happens now?',[
        'Agent opens and reads the new ticket.',
        'Agent assigns the issue type and priority.',
        'Agent routes the ticket to the right queue.'
    ],example)
    workflow(c,400,284,368,173,7,'With AI: 3 key steps (to-be concept)','What would AI do? Where would a person review or take over?',[
        'AI reads the ticket and suggests type and priority.',
        'Agent reviews and confirms or corrects the suggestion.',
        'Agent routes the ticket; uncertain cases get manual review.'
    ],example)
    field(c,24,466,240,109,8,'Key data used','What information would AI use, and from where?','Ticket text, ticket metadata, queue labels and priority rules.',example)
    field(c,274,466,240,109,9,'Expected value','What improves if this works?','Faster ticket sorting without delaying urgent tickets.',example)
    field(c,524,466,244,109,10,'1-2 KPIs to watch','How would you measure success?','• Median time from arrival to routing.\n• % of urgent tickets correctly flagged.',example)
    footer(c,'Worked example | 3 of 3' if example else 'Canvas | 2 of 3');c.showPage()
if __name__=='__main__':
    c=canvas.Canvas(str(ROOT/'canvas.pdf'),pagesize=(W,H))
    c.setTitle(TITLE+' Guide and Tool');c.setAuthor('Pragati Sinha | Proof Sprint')
    guide(c);tool(c);tool(c,True);c.save()
    with fitz.open(ROOT/'canvas.pdf') as d:
        for i,name in enumerate(['guide.png','canvas.png','example.png']):
            d[i].get_pixmap(matrix=fitz.Matrix(3.2,3.2),alpha=False).save(ROOT/name)
