"""Printable Proof Sprint guides and canvases, adapted from the original April 2025 canvases.
Run from the repository root with ReportLab, PyMuPDF and installed Inter TTF files.
Source record: Proof Sprint Core Tools (Canva PDF), pages 1 through 6. The worked examples are illustrative adaptations."""
from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor, Color
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import fitz
import sys
ROOT=Path(__file__).resolve().parent
FONT=Path('/usr/share/fonts/truetype/artifacts/inter')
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
DATA={
'requirements-compass':{
'title':'Requirements Compass','subtitle':'Separate what you know from what people want, assume or believe.',
'left':[('What it helps you do','Question what the team thinks is worth solving. Sort requests, fixes, limits and wishes to see which are backed by evidence.'),('When to use it','When shaping a project, making sense of a backlog or questioning a solution that has already been proposed.'),('Example','A team wants to rebuild its lead scoring model. Data shows leads wait hours for a first response. Map the proposed fix and the observed delay. Check whether longer waits are linked to leads going cold.')],
'steps':[('Gather the inputs','Write the problem as you understand it in the Problem Hypothesis field. It is a starting point, not a given fact. Collect requests, ideas, limits and observations, one per note.'),('Map by type and evidence','The quadrant tells you what kind of input it is. The ring tells you how much evidence supports it. Place notes closer to the center when the evidence is strong, not because of who raised them.'),('Tag North Star priorities','Which supported problems, if solved, would make the biggest difference to the outcome? Could solving one help address others? Tag these as North Star priorities.'),('Decide what to focus on','Choose which problems to address, which need more evidence and which to set aside. If slow response times are the problem, the Behavior Lens can help you find the friction behind the delay.')],
'take_title':'Evidence is not the same as importance',
'take':'The most popular request may have the least proof. A quieter problem may be the one most worth solving. The map makes those gaps visible. Let the discussion challenge what you thought was important.',
'canvas_steps':['Gather all requirements in play. Don’t filter.','Map by type (quadrant) and evidence strength (center = strongest).','Tag “North Star” priorities. Uncover what needs proof.'],
'labels':['Real Problems','Assumed Solutions','Perceived Constraints','Wants and Wishes'],
'notes':['Clearly observed issues backed by behavior, data, or repeated friction. We’ve seen it. We can prove it.','Proposed fixes without a confirmed problem. Sounds useful but is it solving the right thing?','Assumed blockers we haven’t tested. Are they real or just inherited limits?','Early wants, hopes, or opinions. May be grounded in real need. Just not fully shaped or tested yet.'],
'rings':[('Low/No Evidence','Vibes, opinions, inherited beliefs, or unverified guesses'),('Some Evidence','Anecdotal, partial, or assumed from a small group'),('Strong Evidence','Directly observed, measured, or tested')]
},
'behavior-lens':{
'title':'Behavior Lens','subtitle':'Find where the process breaks down and what people do to get around it.',
'left':[('What it helps you do','Map the problems themselves instead of mapping every step. Find patterns, gaps at handoffs and workarounds that a process map may miss.'),('When to use it','When a process is not working as it should. If you are still deciding which problem to investigate, the Requirements Compass can help.'),('Example','New sales leads wait too long for a response. If sales reps track leads in spreadsheets, ask what the spreadsheets let them see that the official system does not.')],
'steps':[('Gather observations','Write the problem or part of the process in the Problem Hypothesis field. Gather observations from watching people work, support tickets and people who do the work. Write one issue per note.'),('Map by type and severity','Sort notes into the four quadrants. Look for misalignment at handoffs and escalations. Place occasional issues near the edge, daily grinds in the middle and possible root causes near the center. Consider both frequency and impact, without a formal score.'),('Investigate patterns','Look for patterns and ask what makes a common workaround useful. Investigate issues near the center and check suspected root causes. If lead ownership is unclear, the Solution Field Map can help explore ways to address it.')],
'take_title':'Look at the work, not the worker',
'take':'A workaround may point to a need the system does not meet. Consider rare but serious issues and the combined impact of small, recurring problems. Understand what is broken before weighing how hard it is to fix.',
'canvas_steps':['Gather all process friction points.','Map by type (quadrant) and severity (center = highest).','Investigate likely root causes. Check the impact of other issues.'],
'labels':['Inefficiencies','Bottlenecks','Misalignment','Workarounds'],
'notes':['What users actually do that’s clunky, manual, or slower than expected?','Where things break, stall, or block users from completing a task?','Where do handoffs or escalations break down between people, teams or systems?','How users bend the rules, hack the system, or create their own fixes?'],
'rings':[('Occasional Issues','Issues that pop up sometimes; consider their impact'),('Daily Grinds','Repeated friction that can add up over time'),('Root Causes','Systemic issues: Fix these, and multiple things improve')]
},
'solution-field-map':{
'title':'Solution Field Map','subtitle':'Explore different ways to solve a problem before choosing what to build or change.',
'left':[('What it helps you do','Explore the type of change and how far it could go. Look beyond the obvious fix across people, process and technology.'),('When to use it','When you have evidence for the problem and want to explore what could solve it. This can include choosing ways to support a change.'),('Example','If sales leads go unanswered, put a rep in charge of unassigned leads, set a 30-minute acceptance rule or configure the CRM to assign leads automatically. Explore small and more ambitious changes.')],
'steps':[('Set the problem','Write the problem you have evidence for in the Validated Problem Statement field. The aim is to find ways to address that problem, not to justify an agreed solution.'),('Explore the nine spaces','Explore people, process and technology, from a small change (Safe Bet) to a substantial change (Stretch Goal) or a more ambitious vision (North Star). One idea per note; each box can hold multiple notes. Some boxes may be empty.'),('Choose one lens','Choose one lens based on what matters most to the project: feasibility (can we do it?), appetite (are people willing?) or confidence (will it solve the problem?). Use the traffic-light tags for that lens on every idea. Discuss what would need to change for a red idea.')],
'take_title':'Look at what the map reveals',
'take':'An empty row or column may reveal options you have not explored. The traffic-light tags add context, not a ranking, and the North Star is not automatically best. Discuss which ideas deserve further investigation or testing.',
'canvas_steps':['One idea per note. Place by type and ambition.','Explore all nine boxes. Add multiple notes where useful.','Choose one traffic-light lens for the whole map.']
}}
def draw_guide(c,d):
    line(c,24,18,41,18,SAGE,1.8)
    text(c,24,31,'TOOLS FOR THINKING',8.7,True,SAGE)
    text(c,24,56,d['title'],25,True)
    text(c,24,73,d['subtitle'],11,False,MUTED)
    line(c,24,89,768,89,SAGE,.8)
    line(c,316,109,316,487,LINE,.6)
    y=116
    for title,body in d['left']:
        text(c,24,y,title,16,True); y+=22
        y=block(c,24,y,body,273,11.6,16.2)+20
    assert y<505,(d['title'],'left overflow',y)
    text(c,338,116,'A way to work through it',16,True); y=146
    for n,(title,body) in enumerate(d['steps'],1):
        text(c,338,y,f'{n:02d}',11,True,SAGE)
        text(c,368,y,title,14,True)
        y=block(c,368,y+21,body,400,11.4,15.7)+21
    assert y<505,(d['title'],'right overflow',y)
    line(c,24,505,768,505,SAGE,.8)
    text(c,24,525,d['take_title'],14,True)
    y=block(c,24,544,d['take'],744,10.8,14.4)
    assert y<582,(d['title'],'bottom overflow')
    footer(c,'Guide | 1 of 3');c.showPage()
def tool_header(c,d,field,example=None):
    text(c,24,37,d['title'],23,True)
    rect(c,24,50,262,62,WHITE,LINE)
    text(c,34,65,field,9.2,True)
    rect(c,294,50,108,62,WHITE,LINE)
    text(c,303,65,'Example type:' if example else 'Last Updated:',9.2,True)
    if example:
        text(c,402,37,'Worked example',9.4,True,TERR,'right')
        y=block(c,34,82,example,242,10.8,13.5,True,INK)
        assert y<=122
        text(c,303,85,'Illustrative',10.4,True)
    # Three compact instruction tiles, as in the original.
    for i,s in enumerate(d['canvas_steps']):
        x=417+i*117
        circle(c,x+58.5,37,8,SAGE,SAGE)
        text(c,x+58.5,40.3,str(i+1),9.5,True,WHITE,'center')
        y=block(c,x+3,57,s,111,9.1,11.5,False,INK,'center')
        assert y<114
    line(c,24,122,768,122,SAGE,.75)
def pill(c,x,y,s,w):
    rect(c,x,y,w,21,SAGE,SAGE,.7,3)
    text(c,x+w/2,y+14,s,10,True,WHITE,'center')
def draw_circle_canvas(c,d,compass):
    tool_header(c,d,'Problem Hypothesis:')
    cx,cy=396,345
    for r,col in [(208,PALE),(145,MID),(76,INNER)]:circle(c,cx,cy,r,col,'#C4CCC4',.9)
    line(c,cx-208,cy,cx+208,cy,'#B2BDB3',.85)
    for a,b in [(137,148),(188,210),(253,291),(340,553)]:
        line(c,cx,a,cx,b,'#B2BDB3',.85)
    # Arrow ends mark the quadrant axes, preserving the original geometry.
    for x,y,dx,dy in [(cx-208,cy,1,0),(cx+208,cy,-1,0),(cx,cy-208,0,1),(cx,cy+208,0,-1)]:
        line(c,x,y,x+dx*7+dy*3,y+dy*7+dx*3,'#B2BDB3',.85)
        line(c,x,y,x+dx*7-dy*3,y+dy*7-dx*3,'#B2BDB3',.85)
    for i,(title,desc) in enumerate(d['rings']):
        y=[159,221,308][i]
        text(c,cx,y,title,11,True,INK,'center')
        width=120 if i==2 else 176
        block(c,cx-width/2,y+13,desc,width,8.2,9.8,False,MUTED,'center')
    for i,s in enumerate(d['labels']):
        x=[198,466,198,466][i];y=[310,310,358,358][i]
        pill(c,x,y,s,128)
    for i,s in enumerate(d['notes']):
        x=24 if i%2==0 else 646;y=154 if i<2 else 444
        rect(c,x,y,122,104,WHITE,LINE,.65,4)
        yy=block(c,x+9,y+17,s,104,9.3,12.2,False,MUTED)
        assert yy<y+105
    if compass:
        # North Star marker outside the writing area; tag notes using this marker.
        circle(c,171,165,8,TERR,TERR)
        text(c,171,168.4,'N',9,True,WHITE,'center')
        text(c,185,168,'North Star tag',8.3,True,TERR)
    footer(c,'Tool | 2 of 3');c.showPage()
def draw_map_canvas(c,d):
    tool_header(c,d,'Validated Problem Statement:')
    x0=100;y0=157;cw=149;ch=134
    for j,s in enumerate(['Safe Bet','Stretch Goal','North Star']):
        text(c,x0+j*cw+cw/2,147,s,11.6,True,INK,'center')
    for i,s in enumerate(['People','Process','Technology']):
        text(c,91,y0+i*ch+ch/2+4,s,10.8,True,INK,'right')
        for j in range(3):
            rect(c,x0+j*cw,y0+i*ch,cw-5,ch-5,WHITE,'#A9B7AC',.9)
    # Colors belong to tags, not particular boxes or levels of ambition.
    rect(c,566,137,202,420,PALE,LINE,.75,4)
    text(c,578,155,'Traffic-light tags',11,True)
    text(c,578,169,'Context, not a ranking',11,True)
    y=block(c,578,187,'Pick one lens based on what matters most to the project. Use it for every idea.',178,9.6,12.5)
    y+=6
    col=['#CBE3C2','#F4E4A8','#F1C6C3']
    y+=11
    for heading,values in [('Feasibility',['Do it now','Might work, needs digging','Blocked or unrealistic']),('Appetite',['Let’s go','Mixed or unclear','No appetite']),('Confidence',['Strong case','Gut feel','Just guessing'])]:
        text(c,578,y,heading,10.6,True);y+=15
        for label,color,signal in zip(values,col,['Green','Yellow','Red']):
            rect(c,579,y-8,8,8,color,color,.5,1)
            text(c,593,y,signal+': '+label,9.2,False,MUTED);y+=16
        y+=18
    assert y<563,y
    footer(c,'Tool | 2 of 3');c.showPage()

def note_card(c,x,y,w,h,content,tag=None):
    rect(c,x,y,w,h,'#FFFFFF','#A9B7AC',.8,3)
    if tag=='N':
        circle(c,x+3,y-3,7,TERR,TERR)
        text(c,x+3,y,'N',8,True,WHITE,'center')
        start=y+13
    else:
        start=y+13
    yy=block(c,x+7,start,content,w-14,9.3,11.1,False,INK)
    assert yy-11.1<y+h-3,(content,yy,y+h)

def draw_circle_example(c,d,compass):
    hypothesis='Poor lead scoring causes low conversion.' if compass else 'New sales leads wait too long for a first response.'
    tool_header(c,d,'Problem Hypothesis:',hypothesis)
    cx,cy=396,345
    for r,col in [(208,PALE),(145,MID),(76,INNER)]:
        circle(c,cx,cy,r,col,'#C4CCC4',.9)
    line(c,cx-208,cy,cx+208,cy,'#B2BDB3',.85)
    line(c,cx,cy-208,cx,cy+208,'#B2BDB3',.85)
    for i,(title,_) in enumerate(d['rings']):
        y=[158,219,279][i]
        w=pdfmetrics.stringWidth(title,'InterBold',10)+14
        col=[PALE,MID,INNER][i]
        rect(c,cx-w/2,y-11,w,15,col,col,0)
        text(c,cx,y,title,10,True,INK,'center')
    # Put the same four quadrant labels just outside the map to make the filled notes readable.
    for i,label in enumerate(d['labels']):
        x=24 if i%2==0 else 640
        y=288 if i<2 else 377
        pill(c,x,y,label,128)
    if compass:
        circle(c,32,160,8,TERR,TERR)
        text(c,32,163.4,'N',9,True,WHITE,'center')
        text(c,45,163,'North Star tag',8.8,True,TERR)
        notes=[
            (313,290,81,52,'Data: 2+ hr waits linked to lower conversion.','N'),
            (462,205,85,48,'Rebuild lead scoring to raise conversion.',None),
            (446,263,94,60,'Reps think a live view of unclaimed leads would help.',None),
            (265,390,91,54,'Reps say territory rules delay assignment.',None),
            (466,429,87,48,'Personal dashboard for each rep.',None),
        ]
        takeaway='Focus: Check the causes of slow response before committing to a scoring rebuild.'
    else:
        notes=[
            (265,256,92,58,'Reps manually check for new leads every hour.',None),
            (462,205,84,54,'Some mornings: leads pile up before assignment.',None),
            (446,270,91,55,'Territory checks delay lead assignment.',None),
            (312,352,82,60,'Sales handoff: no owner for unclaimed leads.',None),
            (439,390,96,58,'Reps keep their own spreadsheets to track leads.',None),
        ]
        takeaway='Investigate: Does unclear ownership at the handoff explain the delays and workarounds?'
    for x,y,w,h,content,tag in notes:
        note_card(c,x,y,w,h,content,tag)
    text(c,24,572,takeaway,10.2,True,MUTED)
    footer(c,'Worked example | 3 of 3');c.showPage()

def draw_map_example(c,d):
    tool_header(c,d,'Validated Problem Statement:','Leads go unanswered when the handoff to sales leaves ownership unclear.')
    x0,y0,cw,ch=100,157,149,134
    for j,label in enumerate(['Safe Bet','Stretch Goal','North Star']):
        text(c,x0+j*cw+cw/2,147,label,11.6,True,INK,'center')
    for i,label in enumerate(['People','Process','Technology']):
        text(c,91,y0+i*ch+ch/2+4,label,10.8,True,INK,'right')
        for j in range(3):
            rect(c,x0+j*cw,y0+i*ch,cw-5,ch-5,WHITE,'#A9B7AC',.9)
    signals={'Green':('#DDEAD8','#42633E'),'Yellow':('#F6E9B9','#805F19'),'Red':('#F4D4D1','#963F38')}
    ideas=[
      (0,0,0,'Green','Name one rep to own the inbound queue each day.'),
      (0,0,1,'Green','Name a backup rep for absences.'),
      (0,1,0,'Yellow','Rotate an on-call sales rep for live leads.'),
      (0,2,0,'Red','Hire a dedicated inbound response team.'),
      (1,0,0,'Green','Check unassigned leads at 10 am and 2 pm.'),
      (1,1,0,'Green','Require leads to be accepted or reassigned within 30 minutes.'),
      (2,0,0,'Yellow','Add a CRM alert for leads unclaimed after 10 minutes.'),
      (2,1,0,'Yellow','Auto-assign leads to available sales reps.'),
      (2,2,0,'Red','Route leads using real-time availability and urgency.'),
    ]
    for i,j,k,signal,idea in ideas:
        x=x0+j*cw+7;y=y0+i*ch+8+k*57;w=cw-19;h=54 if i==0 and j==0 else 73
        fill,ink=signals[signal]
        rect(c,x,y,w,h,fill,'#A9B7AC',.65,3)
        text(c,x+7,y+12,signal.upper(),7.7,True,ink)
        yy=block(c,x+7,y+25,idea,w-14,9.4,11.2,False,INK)
        assert yy-11.2 < y+h-3,(idea,yy,y+h)
    rect(c,566,137,202,420,PALE,LINE,.75,4)
    text(c,578,157,'Chosen lens: Feasibility',12,True)
    y=block(c,578,179,'The team can test new roles and rules now. CRM changes need review; there is no budget for new staff or complex routing.',178,10.5,14)
    y+=15
    for signal,label in [('Green','Can do now'),('Yellow','Needs more investigation'),('Red','Blocked or unrealistic now')]:
        fill,ink=signals[signal]
        rect(c,578,y-10,10,10,fill,fill,.5,1)
        text(c,595,y,signal,10.5,True,ink)
        y=block(c,595,y+15,label,161,9.5,12.5)+13
    line(c,578,y,756,y,LINE,.7);y+=17
    text(c,578,y,'Discuss',11.4,True);y+=19
    y=block(c,578,y,'Can we test clear ownership first? What would it take to make the red ideas possible?',178,10.4,14)
    y+=14
    y=block(c,578,y,'The colors reflect feasibility only. They do not tell us which idea will work best.',178,10.1,13.6,False,MUTED)
    assert y<557,y
    text(c,24,572,'Explore before committing: Some cells hold several ideas; others are intentionally empty.',10.2,True,MUTED)
    footer(c,'Worked example | 3 of 3');c.showPage()

for slug in sys.argv[1:] or DATA:
    d=DATA[slug]
    folder=ROOT/'tools'/slug
    out=folder/'canvas.pdf'
    c=canvas.Canvas(str(out),pagesize=(W,H),pageCompression=1)
    c.setTitle(d['title']+' Guide and Tool');c.setAuthor('Pragati Sinha')
    draw_guide(c,d)
    if slug=='solution-field-map':
        draw_map_canvas(c,d)
        draw_map_example(c,d)
    else:
        draw_circle_canvas(c,d,slug=='requirements-compass')
        draw_circle_example(c,d,slug=='requirements-compass')
    c.save()
    pdf=fitz.open(out)
    assert len(pdf)==3 and all(tuple(p.rect)==(0,0,792,612) for p in pdf)
    for i,name in enumerate(['guide.png','canvas.png','example.png']):
        pdf[i].get_pixmap(matrix=fitz.Matrix(5/3,5/3),alpha=False).save(folder/name)
    print(slug,'validated',len(pdf),'pages')
