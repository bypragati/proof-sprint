"""Generate the Process Design Explorer PDF and previews.
Requires ReportLab, PyMuPDF and Inter TTF fonts. Set INTER_FONT_DIR as needed.
"""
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
TITLE='Process Design Explorer'
SUBTITLE='Map what must be true to achieve an outcome.'
PROMPTS=[
 'Could we meet this condition once instead of repeatedly?',
 'Could we use something we already have?',
 'Could we meet it another way?',
 'Do we need it in every case?',
 'Do we need it at all?',
 'What could the new process allow us to retire?'
]
def width(s,size=10,bold=False):return pdfmetrics.stringWidth(s,'InterBold' if bold else 'Inter',size)
def text(c,x,y,s,size=10,bold=False,color=INK,align='left'):
    c.setFont('InterBold' if bold else 'Inter',size);c.setFillColor(HexColor(color))
    {'left':c.drawString,'center':c.drawCentredString,'right':c.drawRightString}[align](x,H-y,s)
def wrap(s,w,size=10,bold=False):
    lines=[]
    for p in s.split('\n'):
        buf=''
        for word in p.split():
            nxt=(buf+' '+word).strip()
            if buf and width(nxt,size,bold)>w:lines.append(buf);buf=word
            else:buf=nxt
        if buf:lines.append(buf)
    return lines
def block(c,x,y,s,w,size=10,leading=12.5,bold=False,color=MUTED,align='left'):
    for l in wrap(s,w,size,bold):
        text(c,x+(w/2 if align=='center' else 0),y,l,size,bold,color,align);y+=leading
    return y
def rect(c,x,y,w,h,fill=WHITE,stroke=LINE,lw=.8):
    c.setFillColor(HexColor(fill));c.setStrokeColor(HexColor(stroke));c.setLineWidth(lw);c.rect(x,H-y-h,w,h,fill=1,stroke=1)
def line(c,x1,y1,x2,y2,color=LINE,lw=.8):
    c.setStrokeColor(HexColor(color));c.setLineWidth(lw);c.line(x1,H-y1,x2,H-y2)
def circle(c,x,y,r,fill):
    c.setFillColor(HexColor(fill));c.circle(x,H-y,r,fill=1,stroke=0)
def footer(c,kind):
    line(c,24,583,768,583)
    text(c,24,597,'Proof Sprint by Pragati Sinha | Free to use, not for resale | proofsprint.com',7.7,color=MUTED)
    text(c,768,597,kind,7.7,color=MUTED,align='right')
def guide(c):
    line(c,24,18,41,18,SAGE,1.8)
    text(c,24,31,'TOOLS FOR THINKING',8.7,True,SAGE)
    text(c,24,56,TITLE,25,True);text(c,24,73,SUBTITLE,11,False,MUTED)
    line(c,24,89,768,89,SAGE,.8);line(c,316,109,316,490,LINE,.6)
    y=116
    sections=[
      ('What it helps you do','Work backwards from an outcome to uncover what must be true and explore ways to meet those needs before designing the process.'),
      ('When to use it','Before designing a new process or rethinking an existing one from the ground up.'),
      ('Four terms to know','Outcome: What we want to achieve.\nCondition: What must be true to achieve it.\nDependency: How one condition relies on another.\nDesign opportunity: A possible way to meet, change or remove a condition.'),
      ('Who to involve','People who do the work, set its rules or rely on the outcome.')
    ]
    for title,body in sections:
        text(c,24,y,title,14.5,True);y=block(c,24,y+18,body,273,10.9,14)+14
    assert y<490,('guide left',y)
    text(c,338,116,'A way to work through it',16,True);y=144
    steps=[
      ('Define the outcome','Start with what you want to achieve, why it matters and what you must preserve. For a refund, a shorter wait should not come at the cost of accuracy or the checks that protect customers.'),
      ('Work backwards','Ask what must be true for the outcome, then for each condition. Use one note per condition. The words in the outcome may help you start. Try describing a state rather than a task: “The original purchase is known,” rather than “Ask for a receipt.” Link conditions that rely on one another. Where branches share a condition, connect them to one note.'),
      ('Explore design opportunities','Use the six prompts to explore ways to meet, change or remove conditions. Link your ideas to the relevant conditions. Some conditions may turn out to be unnecessary. Keep what you need to preserve in mind, and consider what old work the new process could replace. You now have a map of the conditions and design opportunities to explore before designing the process.')
    ]
    for n,(heading,body) in enumerate(steps,1):
        text(c,338,y,f'{n:02d}',11,True,SAGE);text(c,368,y,heading,14,True)
        y=block(c,368,y+18,body,400,10.9,14.0)+12
    assert y<491,('guide right',y)
    line(c,24,505,768,505,SAGE,.8)
    text(c,24,525,'What must be true is not the same as how we make it true.',14,True)
    assert block(c,24,543,'Start with the outcome, not the steps of today’s process. Ideas on the map are possibilities to explore, not a finished process design.',744,10.7,13.2)<568
    text(c,24,575,'Make it your own.',9.8,True)
    text(c,24+width('Make it your own.  ',9.8,True),575,'Explore as far as useful. Use the prompts that help you think.',9.8,color=MUTED)
    footer(c,'Guide | 1 of 3');c.showPage()
def header(c,example):
    text(c,24,33,TITLE,22,True)
    text(c,24,50,SUBTITLE,10.2,False,MUTED)
    for i,(a,b) in enumerate([('Define the','outcome.'),('Work backwards.','Connect shared needs.'),('Explore design','opportunities.')]):
        center=430+i*112+54
        circle(c,center,22,8,SAGE);text(c,center,25.5,str(i+1),9.5,True,WHITE,'center')
        text(c,center,40,a,9.5,False,INK,'center');text(c,center,52,b,9.5,False,INK,'center')
    line(c,24,64,768,64,SAGE,.8)
    if example:text(c,768,77,'Illustrative worked example',8.8,False,TERR,'right')
def outcome(c,example):
    x,y,w,h=24,194,132,222
    rect(c,x,y,w,h,WHITE,SAGE,1.1)
    fields=[('What are you trying to achieve?','An eligible customer receives the correct refund promptly.'),('Why does it matter?','Customers get their money back without unnecessary waits.'),('What must we preserve?','Accurate refunds and checks for misuse.')]
    offsets=[0,84,153]
    ends=[84,153,222]
    for i,((q,v),dy,end) in enumerate(zip(fields,offsets,ends)):
        if dy:line(c,x,y+dy,x+w,y+dy,LINE,.65)
        yy=block(c,x+7,y+dy+13,q,w-14,9.6,11.2,True,INK)+1
        if example:assert block(c,x+7,yy,v,w-14,9.0,11,False,INK)<=y+end+6,(q,yy,end)
    return (x+w,y+h/2)
def conditions_heading(c):
    text(c,24,95,'Outcome',13,True)
    text(c,172,95,'Conditions',13,True)
    text(c,172,110,'What must be true? Ask again for each condition.',9.6,color=MUTED)
    text(c,589,95,'Design opportunities',13,True)
    text(c,589,110,'What could we rethink?',9.6,color=MUTED)
    line(c,24,118,768,118,LINE,.6)
    # Keep the branching space free of fixed columns or prescribed depth.
    line(c,165,126,165,560,LINE,.5);line(c,580,126,580,560,LINE,.5)
def prompts(c):
    x=589;y=433
    line(c,x,y-11,768,y-11,LINE,.65)
    text(c,x,y,'Thinking prompts',9.6,True,SAGE);yy=y+14
    for p in PROMPTS:
        circle(c,x+2,yy-2.9,1.3,SAGE)
        yy=block(c,x+8,yy,p,171,9.05,10.9,False,MUTED)+4
    assert yy<578,yy
# condition notes in three illustrative depth levels; this is not a fixed template
NODES={
 'a1':(174,134,107,49,'Customer is eligible'),
 'a2':(174,229,107,49,'Refund amount is correct'),
 'a3':(174,324,107,49,'Refund reaches the customer'),
 'a4':(174,419,107,49,'Refund is issued on time'),
 'b1':(307,130,108,52,'Return is allowed under policy'),
 'b2':(307,194,108,52,'Original purchase is known'),
 'b3':(307,258,108,52,'Price, tax and discounts are known'),
 'b4':(307,324,108,49,'Payment destination is valid'),
 'b5':(307,419,108,49,'Required checks can be completed on time'),
 'c1':(441,130,126,52,'Return policy and item status are known'),
 'c2':(441,194,126,52,'Reliable purchase evidence is available'),
 'c3':(441,258,126,52,'Purchase price and adjustments are recorded'),
 'c4':(441,324,126,49,'Payment details are available'),
 'c5':(441,419,126,49,'The need for extra review is known')
}
OPPS={
 'o1':(589,144,179,63,'Could we look up the order once and reuse it for both checks?'),
 'o2':(589,220,179,63,'Ask for a receipt only when the original purchase cannot be found another way.'),
 'o3':(589,316,179,48,'Could we reserve extra review for unusual cases?'),
 'o4':(589,370,179,43,'Retire the manual refund tracker if the new process provides the same oversight.')
}
def midleft(node):
    x,y,w,h,_=node;return x,y+h/2
def midright(node):
    x,y,w,h,_=node;return x+w,y+h/2
def connect(c,a,b,color=SAGE,lw=.9):
    # Straight links are intentional: they show a dependency, not a sequence.
    line(c,a[0],a[1],b[0],b[1],color,lw)
def node(c,n,fill=WHITE,color=INK,stroke=SAGE):
    x,y,w,h,v=n;rect(c,x,y,w,h,fill,stroke,.75)
    ls=wrap(v,w-14,9.5)
    baseline=y+(h-(len(ls)-1)*11.5)/2+3
    for i,l in enumerate(ls):text(c,x+7,baseline+i*11.5,l,9.5,False,color)
def example_graph(c):
    start=(156,236)
    # Lines precede cards so text is never obscured.
    for a in ['a1','a2','a3','a4']:connect(c,start,midleft(NODES[a]))
    for a,b in [('a1','b1'),('a1','b2'),('a2','b2'),('a2','b3'),('a3','b4'),('a4','b5'),('b1','c1'),('b2','c2'),('b3','c3'),('b4','c4'),('b5','c5')]:
        connect(c,midright(NODES[a]),midleft(NODES[b]))
    # The right-hand branch refers to specific conditions, without imposing tags.
    for a,b in [('c2','o1'),('c2','o2'),('c5','o3')]:
        p1=midright(NODES[a]);p2=midleft(OPPS[b])
        # Use the narrow gap so long offsets stay outside the condition cards.
        g=575
        line(c,p1[0],p1[1],g,p1[1],TERR,.9);line(c,g,p1[1],g,p2[1],TERR,.9);line(c,g,p2[1],p2[0],p2[1],TERR,.9)
    for k,n in NODES.items():node(c,n,MID if k=='b2' else WHITE)
    for k,n in OPPS.items():node(c,n,PALE,INK,TERR)
    # The fourth opportunity applies to the whole proposed process, not one specific condition.
def tool(c,example=False):
    header(c,example);conditions_heading(c);outcome(c,example)
    if example:example_graph(c)
    else:
        text(c,172,138,'Use notes and draw lines to connect related conditions.',9.2,color=MUTED)
        text(c,589,138,'Ideas and questions to explore',9.2,color=MUTED)
    prompts(c)
    footer(c,'Worked example | 3 of 3' if example else 'Canvas | 2 of 3')
    c.showPage()
if __name__=='__main__':
    c=canvas.Canvas(str(ROOT/'canvas.pdf'),pagesize=(W,H),pageCompression=1)
    c.setTitle(TITLE);c.setAuthor('Pragati Sinha')
    guide(c);tool(c);tool(c,True);c.save()
    with fitz.open(ROOT/'canvas.pdf') as doc:
        assert len(doc)==3
        for page,name in zip(doc,['guide.png','canvas.png','example.png']):
            page.get_pixmap(matrix=fitz.Matrix(2.5,2.5),alpha=False).save(ROOT/name)
