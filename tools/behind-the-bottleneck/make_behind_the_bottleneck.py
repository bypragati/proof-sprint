"""Generate Behind the Bottleneck PDF and PNG previews.
Requires ReportLab, PyMuPDF and Inter TTF fonts.
Set INTER_FONT_DIR to a folder containing Inter_400Regular.ttf and Inter_700Bold.ttf.
Run from repository root with python tools/behind-the-bottleneck/make_behind_the_bottleneck.py.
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
TITLE='Behind the Bottleneck'
SUBTITLE='Analyze a known bottleneck.'
DEBT=[
 ('Accumulation','Reasonable demands pile up; total burden is overlooked.'),
 ('Duplication','Multiple tasks serve the same purpose.'),
 ('Premature demands','Tasks or information required too soon.'),
 ('Overgeneralization','A need for some becomes a rule for all.'),
 ('Burden transfer','Users do what could be done internally.'),
 ('Legacy','Rules outlive their original purpose.')
]
OTHER=[
 ('Capacity','Too few resources to handle the work.'),
 ('Demand','Work comes in faster than it can be handled.'),
 ('Dependencies','Waiting for another team, system or party.'),
 ('Variability','Some cases take much longer or more effort.'),
 ('Rework','Errors or missing data lead to repeat work.')
]
HEADERS=[
 ('What must happen to reach or pass this point?','Tasks, checks, approvals, data, decisions, waits.'),
 ('How does this contribute to the bottleneck?','How, if at all, does it hold up work?'),
 ('What could we change?','Keep what is needed. Explore ideas to test.')
]
# Fictional case; observations and hypotheses are explicitly distinguished.
EXAMPLE=[
 ('Sales enters the billing contact before submitting each quote.',
  'Premature demand: incomplete quotes are returned for a field used later, creating repeat reviews.',
  'Collect the billing contact before order setup, not quote review.'),
 ('Sales completes a pricing sheet and enters the same prices in the quote system.',
  'Duplication: reviewers compare two sources. Differences lead to more checks and rework.',
  'Use the quote system as the pricing source; check whether the sheet serves another need.'),
 ('A manager approves every quote before Sales Ops can review it.',
  'Overgeneralization? Approval may delay entry to the review queue, but its effect on the bottleneck is unclear.',
  'Check timestamps. If approval adds to the hold-up, limit it to exceptions.'),
 ('Sales Ops checks prices, discounts and terms for every quote.',
  'Capacity and demand: the queue grows at month end, when more quotes arrive than the team can review.',
  'Check peak workloads. Use standard checks for routine quotes; keep expert review for unusual terms.'),
 ('Sales Ops copies approved quotes into a separate tracking template.',
  'Legacy? The extra task may use review time. Check if the template still serves a current purpose.',
  'See if the system report meets the need. Test removing the extra entry.')
]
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
def guide(c):
    line(c,24,18,41,18,SAGE,1.8)
    text(c,24,31,'TOOLS FOR THINKING',8.7,True,SAGE)
    text(c,24,56,TITLE,25,True);text(c,24,73,SUBTITLE,11,False,MUTED)
    line(c,24,89,768,89,SAGE,.8);line(c,316,109,316,487,LINE,.6)
    y=116
    sections=[
      ('What it helps you do','Find out what contributes to a known bottleneck and explore ways to ease it. A bottleneck is a point in a process where work slows down, piles up or keeps coming back for rework.'),
      ('When to use it','When you know where work gets held up, but not why. Focus on that point, rather than auditing the entire process.'),
      ('Who to involve','People who carry out the work, set its rules or rely on its outcome.'),
      ('Example','Sales quotes wait days for review. Is the team short of people? Are quotes returned for missing data? Does every quote need the same level of review?')
    ]
    for title,body in sections:
        text(c,24,y,title,15,True);y=block(c,24,y+19,body,273,11.0,14.4)+13
    assert y<491,('guide left',y)
    text(c,338,116,'A way to work through it',16,True);y=144
    steps=[
      ('Name the bottleneck','Describe where work repeatedly gets held up and how you know. Look at wait times, queues, returned work or feedback. Start at that point, not at the start of the whole process.'),
      ('Trace what holds it up','In the first column, list what must happen to reach or pass that point, in order. Include tasks, approvals, checks, decisions, information and waits. Use the prompts below the table to explore how each item contributes to the hold-up. The last page illustrates the six ways process debt builds up. Record your findings in the middle column. More than one prompt may apply. Not every item will contribute; mark what you still need to check.'),
      ('Explore possible changes','In the last column, explore ways to reduce the wait, build-up or repeat work. You might remove a duplicate check, collect data later, or add capacity. Keep necessary checks. Treat ideas as changes to test, not decisions already made.')
    ]
    for n,(title,body) in enumerate(steps,1):
        text(c,338,y,f'{n:02d}',11,True,SAGE);text(c,368,y,title,14,True)
        y=block(c,368,y+19,body,400,10.9,14.1)+12
    assert y<491,('guide right',y)
    line(c,24,505,768,505,SAGE,.8)
    text(c,24,525,'The point where work gets held up may not be where the cause lies.',14,True)
    assert block(c,24,543,'Process debt is only one possible cause. Removing tasks that do not contribute to the bottleneck may not ease it. Before making changes, test whether they reduce the hold-up without shifting the problem or losing a necessary check.',744,10.7,13.2)<579
    text(c,24,575,'Make it your own.',9.8,True)
    text(c,24+pdfmetrics.stringWidth('Make it your own.  ','InterBold',9.8),575,'Use the prompts that help explain the hold-up. Leave the rest aside.',9.8,color=MUTED)
    footer(c,'Guide | 1 of 4');c.showPage()
def header(c,example=False):
    text(c,24,33,TITLE,23,True)
    text(c,24,50,SUBTITLE,10.2,False,MUTED)
    for i,(a,b) in enumerate([('Name the','bottleneck.'),('Trace what','holds it up.'),('Explore possible','changes.')]):
        center=425+i*117+53.5
        circle(c,center,23,8,SAGE);text(c,center,26.5,str(i+1),9.5,True,WHITE,'center')
        text(c,center,41,a,9.7,False,INK,'center');text(c,center,53,b,9.7,False,INK,'center')
    line(c,24,64,768,64,SAGE,.8)
    # Keep the existing scope/evidence prompts but combine their labels and writing spaces.
    text(c,24,78,'Bottleneck under investigation',11.2,True)
    if example:text(c,768,78,'Fictional worked example',9,False,TERR,'right')
    for x,w,title,value in [(24,290,'Where does work get held up?','Sales quote process: Sales Ops review.'),(324,444,'How do you know?','Routine quotes wait about three days. The queue grows at month end; incomplete quotes are returned.')]:
        rect(c,x,84,w,38,WHITE,LINE,.7)
        text(c,x+8,96,title,9.6,True)
        if example:
            assert block(c,x+8,107,value,w-16,9.5,10.3,False,INK)<=128
def reference(c,top):
    """Secondary reference rail: two groups, three columns and two rows each."""
    x0=24; split=410; end=768
    # two groups separated with line, no individual box outlines
    rect(c,24,top,744,74,PALE,LINE,.55)
    line(c,split,top+5,split,top+69,LINE,.6)
    text(c,31,top+10,'Process debt',9.8,True,SAGE)
    text(c,31+width('Process debt',9.8,True)+6,top+10,'Burden that builds as demands are added over time.',8.0,False,MUTED)
    text(c,split+7,top+10,'Other contributing factors',9.8,True,SAGE)
    cue='Prompts, not a checklist.'
    cue_x=split+7+width('Other contributing factors',9.8,True)+8
    assert cue_x+width(cue,8.0)<761
    text(c,cue_x,top+10,cue,8.0,False,MUTED)
    for group,x0,total in [(DEBT,31,split-38),(OTHER,split+7,768-split-14)]:
        cw=total/3
        for i,(name,desc) in enumerate(group):
            col=i%3;row=i//3;x=x0+col*cw;y=top+21+row*30
            assert width(name,8.6,True)<=cw-4,(name,cw)
            text(c,x,y,name,8.6,True,INK)
            z=block(c,x,y+9.6,desc,cw-7,8.15,9.0,False,MUTED)
            assert z<=y+28.5,(name,z,y)
    # The sixth other-factor slot deliberately remains blank for an open-ended reminder.
    text(c,split+7+2*(768-split-14)/3,top+51,'Other causes?',8.6,False,MUTED)
    block(c,split+7+2*(768-split-14)/3,top+60.6,'Mark what needs checking.',(768-split-14)/3-7,8.15,9.0,False,MUTED)
def table(c,top,bottom,example=False):
    x0=24;cw=248;header_h=46;rows=5;rh=(bottom-top-header_h)/rows
    rect(c,x0,top,744,bottom-top,WHITE,LINE,.8)
    for i,(heading,prompt) in enumerate(HEADERS):
        x=x0+i*cw
        rect(c,x,top,cw,header_h,MID,LINE,.65)
        block(c,x+8,top+13,heading,cw-16,10.7,11.6,True,INK)
        if i==1:prompt='How, if at all, does it hold up work?'
        assert block(c,x+8,top+35,prompt,cw-16,8.9,10.0,False,MUTED)<=top+header_h+6
        if i:line(c,x,top+header_h,x,bottom,LINE,.7)
    for n in range(rows):
        y=top+header_h+rh*n
        if n:line(c,x0,y,x0+744,y,LINE,.65)
        if example:
            for j,cell in enumerate(EXAMPLE[n]):
                assert block(c,x0+j*cw+8,y+14,cell,cw-16,10.1,12.3,False,INK)<=y+rh+1,(n,j,cell)
def tool(c,example=False):
    header(c,example)
    table(c,126,499,example)
    reference(c,504)
    footer(c,'Worked example | 3 of 4' if example else 'Canvas | 2 of 4')
    c.showPage()

# Original code-drawn miniature sketches. Each is a visual metaphor for the respective mechanism.
def arrow(c,x1,y1,x2,y2,col=SAGE):
    import math
    line(c,x1,y1,x2,y2,col,1.15)
    a=math.atan2(y2-y1,x2-x1)
    line(c,x2,y2,x2-4*math.cos(a-.55),y2-4*math.sin(a-.55),col,1.15)
    line(c,x2,y2,x2-4*math.cos(a+.55),y2-4*math.sin(a+.55),col,1.15)
def check(c,x,y,col=SAGE):
    line(c,x,y+3,x+3,y+6,col,1.1);line(c,x+3,y+6,x+8,y,col,1.1)
def card(c,x,y,w=20,h=13,fill=WHITE,stroke=SAGE):
    rect(c,x,y,w,h,fill,stroke,.8,2)
def mini(c,i,x,y):
    # 100 × 40 local drawing area.
    if i==0: # stack grows
        for j in range(4):
            card(c,x+7+j*17,y+21-j*4,25,12,PALE if j<3 else MID)
        arrow(c,x+6,y+35,x+91,y+35)
    elif i==1: # two identical checks, one purpose
        card(c,x+9,y+5,23,14,PALE);card(c,x+9,y+24,23,14,PALE)
        check(c,x+16,y+8);check(c,x+16,y+27)
        arrow(c,x+34,y+12,x+66,y+21);arrow(c,x+34,y+31,x+66,y+21)
        card(c,x+69,y+13,23,16,MID);check(c,x+77,y+17)
    elif i==2: # early step required for later need
        arrow(c,x+6,y+24,x+96,y+24)
        for dx in [20,48,75]:circle(c,x+dx,y+24,3,SAGE)
        card(c,x+10,y+4,20,12,PALE,TERR)
        line(c,x+20,y+16,x+20,y+20,TERR,.8)
        card(c,x+66,y+4,20,12,MID)
        check(c,x+72,y+7)
        arrow(c,x+33,y+10,x+63,y+10,TERR)
        text(c,x+20,y+38,'Required',6.6,False,TERR,'center')
        text(c,x+76,y+38,'Needed',6.6,False,MUTED,'center')
    elif i==3: # one special case leads to universal check
        for j in range(3):
            circle(c,x+13,y+8+j*12,3,TERR if j==2 else SAGE)
            arrow(c,x+20,y+8+j*12,x+48,y+8+j*12)
        rect(c,x+50,y+2,16,38,MID,SAGE,.8,2)
        for j in range(3):check(c,x+54,y+5+j*12)
        arrow(c,x+69,y+21,x+93,y+21)
    elif i==4: # obligation moves from internal resource to user
        rect(c,x+8,y+11,27,22,PALE,SAGE,.8,2);rect(c,x+65,y+11,27,22,PALE,SAGE,.8,2)
        text(c,x+21.5,y+24,'Team',7.4,True,INK,'center')
        text(c,x+78.5,y+24,'User',7.4,True,INK,'center')
        arrow(c,x+37,y+22,x+63,y+22,TERR)
        card(c,x+43,y+5,15,10,MID,TERR)
    elif i==5: # reason gone, old rule remains
        card(c,x+9,y+6,26,13,PALE,LINE)
        line(c,x+11,y+8,x+33,y+17,LINE,.8)
        arrow(c,x+36,y+12,x+65,y+12,LINE)
        card(c,x+67,y+5,25,15,WHITE,LINE)
        rect(c,x+9,y+25,26,13,MID,SAGE,.8,2)
        check(c,x+18,y+28)
        arrow(c,x+37,y+31,x+65,y+31)
        card(c,x+67,y+24,25,15,MID,SAGE);check(c,x+75,y+28)
        text(c,x+49,y+8,'Need gone',6.2,False,MUTED,'center')
        text(c,x+49,y+27,'Rule stays',6.2,False,INK,'center')
def visual_reference(c):
    text(c,24,36,'Six ways process debt builds up',23,True)
    text(c,24,54,'A visual reference for exploring demands that may add to a bottleneck.',11,False,MUTED)
    line(c,24,67,768,67,SAGE,.8)
    # Large visual reference intended for the guide, not crammed into the working surface.
    entries=[
        ('Accumulation','Reasonable demands pile up; their combined burden goes unnoticed.','Is the total load the problem?'),
        ('Duplication','More than one task or check serves the same purpose.','Are we doing the same thing twice?'),
        ('Premature demands','Information, decisions or tasks are required before they are needed.','Could it happen later?'),
        ('Overgeneralization','A condition needed in some cases becomes mandatory for everyone.','Who actually needs this condition?'),
        ('Burden transfer','Users meet a need that could be met internally.','Who else could meet this need?'),
        ('Legacy','Rules or workarounds remain after their original purpose has changed.','Does its original purpose still exist?'),
    ]
    # Spacious 3 x 2 reference, separate from the writable canvas.
    for i,(title,desc,q) in enumerate(entries):
        col=i%3;row=i//3;x=24+col*252;y=88+row*228
        if col:line(c,x-7,y,x-7,y+205,LINE,.6)
        # draw sketch at 1.65x using canvas transform in PDF space
        c.saveState();c.translate(x+40,H-y-92);c.scale(1.65,1.65);c.translate(0,-H+43);mini(c,i,0,0);c.restoreState()
        text(c,x,y+120,title,14.0,True)
        end=block(c,x,y+138,desc,230,10.8,13.6,False,MUTED)
        end=block(c,x,end+8,q,230,10.4,13.0,True,SAGE)
        assert end<y+220,(i,end,y)
    footer(c,'Visual reference | 4 of 4')
    c.showPage()

if __name__=='__main__':
    c=canvas.Canvas(str(ROOT/'canvas.pdf'),pagesize=(W,H))
    c.setTitle(TITLE+' Guide and Tool');c.setAuthor('Pragati Sinha | Proof Sprint')
    guide(c);tool(c);tool(c,True);visual_reference(c);c.save()
    with fitz.open(ROOT/'canvas.pdf') as d:
        for i,name in enumerate(['guide.png','canvas.png','example.png','reference.png']):
            d[i].get_pixmap(matrix=fitz.Matrix(3.2,3.2),alpha=False).save(ROOT/name)
