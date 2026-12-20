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
TITLE='Context Glossary'
SUBTITLE='Capture the business context behind key terms.'
def guide(c):
    line(c,24,18,41,18,SAGE,1.8);text(c,24,31,'TOOLS FOR THINKING',8.7,True,SAGE)
    text(c,24,56,TITLE,25,True);text(c,24,73,SUBTITLE,11,False,MUTED)
    line(c,24,89,768,89,SAGE,.8);line(c,316,109,316,487,LINE,.6)
    y=116
    for t,b in [
        ('What it helps you do','Capture more than definitions. Bring together the meanings, business rules, exceptions, related terms and sources that help you understand a term and apply it correctly.'),
        ('When to use it','When you are new to a company or team and trying to make sense of its language, people and processes. Also useful for gathering business context for AI.'),
        ('Example','“Active customer” may be defined in a reporting guide. A billing policy explains who counts during a grace period; a process map shows what happens when it ends.'),
        ('Where to keep it','Use a shared spreadsheet, document or wiki. Start small and keep adding rows.')
    ]:
        text(c,24,y,t,15,True);y=block(c,24,y+19,b,273,11,14.4)+13
    assert y<491
    text(c,338,116,'A way to work through it',16,True);y=144
    for n,(t,b) in enumerate([
        ('Start with a few terms','Create one row for each term you keep hearing or reading. Record what it means here. Include aliases and acronyms; note differences across teams.'),
        ('Capture the context','Record the rules that shape each term, when they do not apply and what happens instead. Link related terms to their rows and each rule to its exact source. You do not need every answer at once.'),
        ('Keep it current','Record questions, gaps or conflicting rules instead of guessing. Check with the people who know, and update the table as you learn. Share approved entries and relevant source documents with AI when needed.')
    ],1):
        text(c,338,y,f'{n:02d}',11,True,SAGE);text(c,368,y,t,14,True);y=block(c,368,y+19,b,400,10.9,14.1)+12
    assert y<491
    line(c,24,505,768,505,SAGE,.8)
    text(c,24,525,'A definition is a starting point.',14,True)
    assert block(c,24,543,'A definition is not enough to apply a business rule correctly. Capture the rules and exceptions alongside the meaning so people and AI have the context they need. Keep the source documents.',744,10.7,13.2)<578
    text(c,24,575,'Make it your own.',9.8,True)
    text(c,24+pdfmetrics.stringWidth('Make it your own.  ','InterBold',9.8),575,'Adapt the table to your business. Start with what you know and build on it.',9.8,color=MUTED)
    footer(c,'Guide | 1 of 4');c.showPage()

columns=[
    (78,'Term / acronym','Include aliases and full forms.'),
    (101,'Business meaning','What does it mean here?'),
    (136,'Business rules','What must be true? What rules apply?'),
    (134,'Exceptions & edge cases','What exceptions or unusual cases are known? What happens then?'),
    (82,'Related terms','Link to related rows.'),
    (119,'Sources','Which document or section supports each rule?'),
    (94,'Still to clarify','Gaps, questions or conflicts.')
]
example_rows=[
    ['Active customer','A customer with at least one active subscription.',
     'Counts once, even with several active subscriptions [1]. A free trial alone does not qualify [1].',
     'Overdue payment: still counts if the subscription is in its grace period [2].',
     'Active subscription; Free trial; Payment grace period',
     '[1] Reporting rules: Customer count\n[2] Billing policy: Grace periods',
     'Do internal test accounts count?'],
    ['Active subscription','A subscription that currently provides paid service.',
     'Becomes active when the first payment is accepted [3].',
     'Overdue: stays active during the grace period [2].',
     'Active customer; Overdue payment; Payment grace period',
     '[3] Customer lifecycle guide: Subscription states\n[2] Billing policy: Grace periods',
     'What if the first payment is refunded?'],
    ['Payment grace period','Time allowed to pay an overdue charge before service is paused.',
     'Starts when a recurring charge is overdue [2].',
     'If paid: resume normal billing [2].\nIf it expires unpaid: suspend service and send to billing [4].',
     'Overdue payment; Suspended subscription',
     '[2] Billing policy: Grace periods\n[4] Past-due payment process map',
     'Does the period differ for annual plans?'],
    ['Free trial','Limited free access before paid service.',
     'Does not count as active by itself [1]. Paid service starts after the first payment [3].',
     'Trial expires without payment: access ends [3].',
     'Active customer; Active subscription',
     '[1] Reporting rules: Customer count\n[3] Customer lifecycle guide: Subscription states',
     'Can a trial be extended? By whom?'],
    ['Overdue payment','A recurring charge that is unpaid when due.',
     'Starts the grace period [2].',
     'Failed first payment: no active subscription or grace period [3].',
     'Payment grace period; Active subscription',
     '[2] Billing policy: Grace periods\n[3] Customer lifecycle guide: Subscription states',
     'What if the payment is disputed?'],
    ['Suspended subscription','Paid service that has been paused.',
     'Not an active subscription [1]. Service pauses when an unpaid grace period ends [4].',
     'Payment received after suspension: billing reviews before restoring service [4].',
     'Payment grace period; Active customer',
     '[1] Reporting rules: Customer count\n[4] Past-due payment process map',
     'Can a support agent restore access manually?']
]

def tool(c,example=False,part=1):
    text(c,24,34,TITLE,23,True);text(c,24,51,SUBTITLE,10.7,False,MUTED)
    text(c,768,27,'Add one row per term.',10,True,INK,'right')
    text(c,768,42,'Capture rules, exceptions and sources.',9.5,False,MUTED,'right')
    if example:text(c,768,56,f'Fictional worked example | {part} of 2',9,False,TERR,'right')
    line(c,24,66,768,66,SAGE,.8)
    x0=24;top=74;header=80;row_h=133
    assert sum(x[0] for x in columns)==744
    x=x0
    for w,label,hint in columns:
        rect(c,x,top,w,header,MID,LINE,.75)
        label_end=block(c,x+7,top+15,label,w-14,10.5,12.1,True,INK)
        end=block(c,x+7,max(top+43,label_end+2),hint,w-14,8.7,10.5,False,MUTED)
        assert end<=top+header+3,(label,end)
        for i in range(3):
            y=top+header+i*row_h
            rect(c,x,y,w,row_h,WHITE,LINE,.75)
        x+=w
    if example:
        for i,row in enumerate(example_rows[(part-1)*3:part*3]):
            x=x0;y=top+header+i*row_h
            for j,((w,label,hint),val) in enumerate(zip(columns,row)):
                end=block(c,x+7,y+16,val,w-14,10.0,13.0,j==0,INK)
                assert end<=y+row_h,(i,label,end,y+row_h)
                x+=w
    if example:text(c,24,569,'Source names and rules are illustrative; use actual document links in a live glossary.',8.8,False,MUTED)
    else:text(c,24,569,'Start with what you know. Add more rows as you learn, in a shared spreadsheet, document or wiki.',8.8,False,MUTED)
    footer(c,f'Worked example | {part+2} of 4' if example else 'Canvas | 2 of 4');c.showPage()
if __name__=='__main__':
    c=canvas.Canvas(str(ROOT/'canvas.pdf'),pagesize=(W,H))
    c.setTitle(TITLE+' Guide and Tool');c.setAuthor('Pragati Sinha | Proof Sprint')
    guide(c);tool(c);tool(c,True,1);tool(c,True,2);c.save()
    with fitz.open(ROOT/'canvas.pdf') as d:
        for i,name in enumerate(['guide.png','canvas.png','example-1.png','example-2.png']):
            d[i].get_pixmap(matrix=fitz.Matrix(3.2,3.2),alpha=False).save(ROOT/name)
