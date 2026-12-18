"""Generate the Process Gate printable pack and page previews. Requires ReportLab, PyMuPDF and Inter TTF fonts. Set INTER_FONT_DIR to the folder containing Inter_400Regular.ttf and Inter_700Bold.ttf if needed. Run from the repository root with python tools/process-gate/make_process_gate.py."""
from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor, Color
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import fitz
import os
ROOT=Path(__file__).resolve().parent
FONT=Path(os.environ.get('INTER_FONT_DIR', '/usr/share/fonts/truetype/artifacts/inter'))
for name, file in [('Inter','Inter_400Regular.ttf'),('InterBold','Inter_700Bold.ttf')]:
    pdfmetrics.registerFont(TTFont(name,str(FONT/file)))
W,H=792,612
INK='#303432'; MUTED='#555D57'; SAGE='#718577'; LINE='#D6D9D5'; WHITE='#FFFFFF'; PALE='#F6F7F5'; MID='#E9EDE9'; INNER='#D4DED4'; TERR='#B76A46'
def text(c,x,y,s,size=11.6,bold=False,color=INK,align='left'):
    c.setFont('InterBold' if bold else 'Inter',size);c.setFillColor(HexColor(color)); fn={'left':c.drawString,'center':c.drawCentredString,'right':c.drawRightString}[align];fn(x,H-y,s)
def block(c,x,y,s,width,size=11.6,leading=15.7,bold=False,color=MUTED,align='left'):
    font='InterBold' if bold else 'Inter'
    lines=[]
    for para in s.split('\n'):
        words=para.split(); line=''
        for word in words:
            new=(line+' '+word).strip()
            if pdfmetrics.stringWidth(new,font,size)>width and line:
                lines.append(line);line=word
            else: line=new
        if line: lines.append(line)
    for ln in lines:
        anchor=x+width/2 if align=='center' else x+width if align=='right' else x
        text(c,anchor,y,ln,size,bold,color,align);y+=leading
    return y
def rect(c,x,y,w,h,fill=WHITE,stroke=LINE,lw=.8,r=0):
    c.setFillColor(HexColor(fill));c.setStrokeColor(HexColor(stroke));c.setLineWidth(lw)
    if r:c.roundRect(x,H-y-h,w,h,r,fill=1,stroke=1)
    else:c.rect(x,H-y-h,w,h,fill=1,stroke=1)
def line(c,x1,y1,x2,y2,color=LINE,lw=.8):
    c.setStrokeColor(HexColor(color));c.setLineWidth(lw);c.line(x1,H-y1,x2,H-y2)
def circle(c,x,y,r,fill,stroke=LINE,lw=.75):
    c.setFillColor(HexColor(fill));c.setStrokeColor(HexColor(stroke));c.setLineWidth(lw);c.circle(x,H-y,r,fill=1,stroke=1)
def footer(c,kind):
    line(c,24,583,768,583)
    text(c,24,597,'Proof Sprint by Pragati Sinha | Free to use, not for resale | proofsprint.com',7.7,color=MUTED)
    text(c,768,597,kind,7.7,color=MUTED,align='right')

TITLE='Process Gate'
SUBTITLE='Reduce the burden of moving a process forward.'
DEFINITIONS=[
 ('Process','The complete flow from start to finish.'),
 ('Step','A major part of the process.'),
 ('Gate','A point at which conditions must be met before the process can advance.'),
 ('Condition','Something that must happen or be true to pass a gate.')
]
CENTRAL='What must happen or be true at each gate for the process to move forward?'
GATE_BOUNDARIES='Trigger gate: conditions to begin. Exit gate: conditions to finish.'
ESSENCE="We're not necessarily investigating a broken process. It might be functioning exactly as designed, but the design itself may place more demands on people and systems than necessary."
QUESTIONS='Does something need to happen at this point? Could it happen elsewhere? Does it need to happen at all?'
LEFT=[
 ('What it helps you do','A process map shows how a process moves forward. Process Gate examines what it takes for it to move forward.'),
 ('When to use it','When designing a new process or auditing an existing one.'),
 ('Example','Do you need a shipping address to review an equipment request or to ship the equipment?')
]
STEPS=[
 ('Map the process and its gates','Start with three broad steps. Aim for five or fewer (max seven). Mark a gate before the first step, between steps and after the last. The trigger gate covers conditions to begin; the exit gate covers conditions to finish. The canvas shows four steps and five gates. Adapt it as needed.'),
 ('Brainstorm the conditions','Invite people who use the process, carry out its steps or set its rules, checks, approvals and decisions. '+CENTRAL+' Capture actual conditions for an audit, proposed ones for a new process. Use one note per condition and a color per gate. Add who or what requires it in parentheses (e.g. IT, policy).'),
 ('Rethink the gates','Look at where conditions pile up and what it takes to meet them. '+QUESTIONS+' Explore changes to when, how or whether conditions are met. Move notes worth rethinking below, keeping their gate colors. Moving a note flags it for discussion, not removal. Check changes for new burdens or risks.')
]
TAKE_TITLE='A need is not always a reason to hold up the process'
TAKE=ESSENCE+' The Process Gate helps us question those demands. A business may need something without needing it at this gate.'
INSTRUCTIONS=['Map 3–5 steps (max 7). Mark gates. Adapt this map as needed.','Brainstorm conditions at each gate. One condition per note.','Challenge each condition. Move notes worth rethinking below.']
LANES=[
 ('Could we meet this condition at another gate?','(Change when it is met)',[
 'Move tasks earlier to prevent rework.',
 'Delay checks until their results are needed.',
 'Collect information when available.',
 'Group related checks at one gate.',
 'Move approvals closer to the step they authorize.']),
 ('Could we meet this condition another way?','(Change how it is met)',[
 'Reuse information already on file.',
 'Get details from another system.',
 'Have the team that holds the data supply it.',
 'Automate a manual check.',
 'Run independent checks in parallel.']),
 ('Could we do without this condition?','(Remove it or limit when it applies)',[
 'Retire rules that no longer serve a purpose.',
 'Drop workarounds for problems already fixed.',
 'Remove duplicate requests or checks.',
 'Keep conditions only for cases that need them.',
 'Make preferences optional.'])
]
GATE_COLORS=['#718577','#B76A46','#497F9D','#8D79AC','#AF913F']
GATES=[
 ('Trigger',['Equipment need identified (Manager)','Employee eligible (IT)']),
 ('Ready for review',['Business reason stated (Manager)','Manager approval logged (Manager)','Cost center entered (Finance)','Employee ID re-entered (IT)','Shipping address provided (Logistics)','Device model selected (IT)','Old device ID entered (IT)','Paper form signed (IT)']),
 ('Ready to prepare',['Budget approved (Finance)','Request meets policy (IT)','Device in stock (IT)','Manager approval verified (Manager)']),
 ('Ready to release',['Device configured (IT)','Asset tag logged (IT)','Delivery method set (Logistics)']),
 ('Exit',['Receipt confirmed (Logistics)','Asset owner recorded (IT)','Employee notified (IT)'])
]
CANDIDATES=[
 [(1,4,'Collect the address when arranging delivery.')],
 [(1,2,'Have Finance supply the cost center.'),(1,3,'Use the signed-in employee’s ID.')],
 [(2,3,'Use the approval already logged.'),(1,6,'Ask only when replacing a device.'),(1,7,'Check if a paper signature is still needed.')]
]
MOVED={(g,i) for lane in CANDIDATES for g,i,_ in lane}

def width(s,size=9,bold=False):
    return pdfmetrics.stringWidth(s,'InterBold' if bold else 'Inter',size)
def wrap(s,w,size=9,bold=False):
    out=[]
    for p in s.split('\n'):
        buf=''
        for word in p.split():
            new=(buf+' '+word).strip()
            if buf and width(new,size,bold)>w:
                out.append(buf);buf=word
            else:buf=new
        if buf:out.append(buf)
    return out
def tinted(col,weight=.13):
    a=HexColor(col);return Color(a.red*weight+1-weight,a.green*weight+1-weight,a.blue*weight+1-weight).hexval().replace('0x','#')
def diamond(c,x,y,col,r=5.5):
    c.setFillColor(HexColor(col));p=c.beginPath();p.moveTo(x,H-(y-r));p.lineTo(x+r,H-y);p.lineTo(x,H-(y+r));p.lineTo(x-r,H-y);p.close();c.drawPath(p,fill=1,stroke=0)
def definition_rows(c,x,y,w,size=10,leading=12.5):
    for term,meaning in DEFINITIONS:
        tw=width(term+': ',size,True)
        text(c,x,y,term+':',size,True,INK)
        # Keep the definition on the same line as the term and wrap under its text.
        result=block(c,x+tw,y,meaning,w-tw,size,leading,False,MUTED)
        y=result+1
    return y

def guide(c):
    line(c,24,18,41,18,SAGE,1.8)
    text(c,24,31,'TOOLS FOR THINKING',8.7,True,SAGE)
    text(c,24,56,TITLE,25,True);text(c,24,73,SUBTITLE,11,False,MUTED)
    line(c,24,89,768,89,SAGE,.8);line(c,316,109,316,487,LINE,.6)
    y=116
    for title,body in LEFT:
        text(c,24,y,title,16,True);y=block(c,24,y+20,body,273,11.1,14.7)+11
    text(c,24,y,'Four terms',14,True)
    y=definition_rows(c,24,y+17,271,10.1,12.8)+8
    text(c,24,y,'Process debt',12.2,True)
    y=block(c,24,y+15,'The burden that builds up when we add to a process without rethinking it as a whole.',273,10.4,12.2)+3
    y=block(c,24,y+7,'A tall stack of notes is a starting point, not a measure of burden.',273,10.4,13)
    assert y<498,('guide left',y)
    text(c,338,116,'A way to work through it',16,True);y=146
    for n,(title,body) in enumerate(STEPS,1):
        text(c,338,y,f'{n:02d}',11,True,SAGE);text(c,368,y,title,14,True)
        y=block(c,368,y+19,body,400,10.8,13.6)+11.5
    text(c,338,y,'A condition could involve:',11.4,True)
    y=block(c,338,y+15,'A task being completed · an approval being granted · a review being performed · a system check passing · information being available · a decision being made · a waiting period having elapsed.',430,10.4,13,False,MUTED)
    assert y<498,('guide right',y)
    line(c,24,505,768,505,SAGE,.8);text(c,24,525,TAKE_TITLE,14,True)
    assert block(c,24,543,TAKE,744,10.6,12.7)<582
    footer(c,'Guide | 1 of 4');c.showPage()

def tool_header(c,kind):
    text(c,24,34,TITLE,23,True)
    text(c,24,50,SUBTITLE,10.7,False,MUTED)
    y=definition_rows(c,24,65,370,9,10.7)
    assert y<117,('tool definitions',y)
    text(c,24,119,GATE_BOUNDARIES,8.5,False,MUTED)
    for i,s in enumerate(INSTRUCTIONS):
        x=417+i*117
        circle(c,x+58.5,35,8,SAGE,SAGE)
        text(c,x+58.5,38.3,str(i+1),9.5,True,WHITE,'center')
        assert block(c,x+3,54,s,111,9.1,11.2,False,INK,'center')<96
    rect(c,417,95,351,25,WHITE,LINE,.65)
    text(c,425,110,'Process:',9.2,True)
    if kind!='blank':text(c,473,110,'Equipment request',9.3)
    line(c,24,129,768,129,SAGE,.75)

def small_note(c,x,y,w,s,g,size=8.9):
    col=GATE_COLORS[g];ls=wrap(s,w-12,size)
    h=max(15.5,2.5+len(ls)*10.25)
    rect(c,x,y,w,h,tinted(col,.16),tinted(col,.16),0,2)
    rect(c,x,y,2.8,h,col,col,0)
    yy=y+10
    for l in ls:text(c,x+7,yy,l,size,False,INK);yy+=10.25
    return y+h+1.5

def draw_candidate(c,x,y,w,g,i,idea):
    s=f'G{g+1}  '+GATES[g][1][i]
    y=small_note(c,x,y,w,s,g,8.5)
    y=block(c,x+4,y+7.8,idea,w-8,8.5,10.25,False,MUTED)+1
    return y

def draw_canvas(c,kind):
    tool_header(c,kind)
    text(c,24,144,CENTRAL,10.4,True)
    text(c,24,156,'Tasks · Approvals · Reviews · System checks · Information · Decisions · Waiting periods',8.4,False,MUTED)
    text(c,768,156,'Color by gate. Add the source (e.g. IT, policy) in parentheses.',8.4,False,MUTED,'right')
    gap=8;cw=(744-gap*4)/5
    xs=[24+i*(cw+gap) for i in range(5)];centers=[x+cw/2 for x in xs]
    process_steps=['Capture request','Review request','Prepare equipment','Handoff / close'] if kind!='blank' else ['Step 1: __________','Step 2: __________','Step 3: __________','Step 4: __________']
    flow_y=179
    for i in range(4):
        l,r=centers[i],centers[i+1]
        line(c,l,flow_y,r,flow_y,'#A7B1A8',.9)
        line(c,r-10,flow_y,r-16,flow_y-3,'#A7B1A8',.9)
        line(c,r-10,flow_y,r-16,flow_y+3,'#A7B1A8',.9)
        text(c,(l+r)/2,171,process_steps[i],9.2,True,INK,'center')
    for g,x in enumerate(xs):
        diamond(c,centers[g],flow_y,GATE_COLORS[g])
        gate_title=['Trigger gate','Gate 2','Gate 3','Gate 4','Exit gate'][g] if kind=='blank' else f'G{g+1} | {GATES[g][0]}'
        text(c,centers[g],194,gate_title,9.2,True,INK,'center')
        # Open space preserves relative pile height.
        if g>0:line(c,x-4,201,x-4,(309 if kind=='review' else 356),LINE,.45)
        if kind=='blank':
            continue
        y=201
        for i,s in enumerate(GATES[g][1]):
            if kind=='review' and (g,i) in MOVED:continue
            y=small_note(c,x,y,cw,s,g)
        if kind=='review':
            m=sum(gg==g for gg,_ in MOVED)
            if m:text(c,x+3,y+8,f'{m} moved below',8.3,False,MUTED)
        assert y<370,(g,y)
    # The discussion area is the same across the blank canvas and both worked-example stages.
    lower=326 if kind=='review' else 371
    line(c,24,lower-5,768,lower-5,SAGE,.75)
    text(c,24,lower+9,'Rethink the gates',13,True)
    text(c,161,lower+9,'How can we reduce the burden at each gate?',11.2,False,INK)
    text(c,768,lower+9,'Ideas to explore, not decisions.',8.6,False,MUTED,'right')
    top=lower+18;lane_height=573-top;lw=(744-14*2)/3
    for index,(question,sub,cues) in enumerate(LANES):
        x=24+index*(lw+14)
        rect(c,x,top,lw,lane_height,WHITE,LINE,.65,3)
        yy=block(c,x+8,top+13,question,lw-16,10.3,11.5,True,INK)
        assert yy<=top+37
        text(c,x+8,top+39,sub,8.7,False,MUTED)
        y=top+52
        for cue in cues:
            text(c,x+8,y,'•',8.4,False,MUTED)
            y=block(c,x+17,y,cue,lw-25,8.45,10.1,False,MUTED)+.6
        # Keep room for notes on the blank; in the example, notes demonstrate the discussion.
        if kind=='review':
            y+=2
            for g,i,idea in CANDIDATES[index]:y=draw_candidate(c,x+7,y,lw-14,g,i,idea)
        assert y<top+lane_height,(index,kind,y,top+lane_height)
    footer(c,{'blank':'Tool | 2 of 4','map':'Worked example: Map | 3 of 4','review':'Worked example: Rethink | 4 of 4'}[kind]);c.showPage()

if __name__=='__main__':
    out=ROOT/'canvas.pdf'
    c=canvas.Canvas(str(out),pagesize=(W,H),pageCompression=1)
    c.setTitle('Process Gate Guide and Tool');c.setAuthor('Pragati Sinha | Proof Sprint')
    guide(c)
    for mode in ('blank','map','review'):draw_canvas(c,mode)
    c.save()
    doc=fitz.open(out)
    for i,name in enumerate(['guide','canvas','example-map','example-rethink']):
        doc[i].get_pixmap(matrix=fitz.Matrix(2,2),alpha=False).save(ROOT/(name+'.png'))
    print(out, len(doc), 'pages')
