"""Generate printable Process Audit Canvas and previews. Requires reportlab, PyMuPDF and Inter TTF.
Guide US Letter landscape; full canvas and example 24 × 18 in landscape.
Set INTER_FONT_DIR if the Inter fonts are installed elsewhere.
"""
from pathlib import Path
import os
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import fitz
ROOT=Path(__file__).resolve().parent
FONTS=Path(os.environ.get("INTER_FONT_DIR","/usr/share/fonts/truetype/artifacts/inter"))
for name,file in [("Inter","Inter_400Regular.ttf"),("InterBold","Inter_700Bold.ttf")]:
    pdfmetrics.registerFont(TTFont(name,str(FONTS/file)))
INK="#303432"; MUTED="#555D57"; SAGE="#718577"; DARK="#4E6856"; LINE="#D6D9D5"; PALE="#F6F7F5"; MID="#E9EDE9"; WHITE="#FFFFFF"; TERR="#B76A46"
W,H=792,612
TITLE="Process Audit Canvas"
SUBTITLE="Find where a process creates avoidable burden."
def text(c,x,y,s,size=11,bold=False,color=INK,align="left"):
    c.setFont("InterBold" if bold else "Inter",size);c.setFillColor(HexColor(color))
    {"left":c.drawString,"center":c.drawCentredString,"right":c.drawRightString}[align](x,H-y,s)
def wrap(s,w,size,bold=False):
    font="InterBold" if bold else "Inter";out=[]
    for para in s.split("\n"):
        cur=""
        for word in para.split():
            n=(cur+" "+word).strip()
            if cur and pdfmetrics.stringWidth(n,font,size)>w:out.append(cur);cur=word
            else:cur=n
        if cur:out.append(cur)
    return out
def block(c,x,y,s,w,size=11,leading=14,bold=False,color=INK,align="left"):
    for ln in wrap(s,w,size,bold):
        assert pdfmetrics.stringWidth(ln,"InterBold" if bold else "Inter",size)<=w+.1,(ln,w)
        text(c,x+w/2 if align=="center" else x,y,ln,size,bold,color,align);y+=leading
    return y
def rect(c,x,y,w,h,fill=WHITE,stroke=LINE,lw=.7):
    c.setFillColor(HexColor(fill));c.setStrokeColor(HexColor(stroke));c.setLineWidth(lw);c.rect(x,H-y-h,w,h,fill=1,stroke=1)
def line(c,x,y,x1,y1,color=LINE,lw=.8):
    c.setStrokeColor(HexColor(color));c.setLineWidth(lw);c.line(x,H-y,x1,H-y1)
def circle(c,x,y,r,fill=SAGE):
    c.setFillColor(HexColor(fill));c.circle(x,H-y,r,fill=1,stroke=0)
def footer(c,kind,m=24,size=7.7):
    line(c,m,H-27,W-m,H-27)
    text(c,m,H-12,"Proof Sprint by Pragati Sinha | Free to use, not for resale | proofsprint.com",size,color=MUTED)
    text(c,W-m,H-12,kind,size,color=MUTED,align="right")
def guide(c):
    global W,H
    W,H=792,612;c.setPageSize((W,H))
    line(c,24,18,41,18,SAGE,1.8);text(c,24,31,"TOOLS FOR THINKING",8.7,True,SAGE)
    text(c,24,56,TITLE,25,True);text(c,24,73,SUBTITLE,10.9,color=MUTED)
    line(c,24,89,768,89,SAGE,.8);line(c,316,109,316,485,LINE,.6)
    y=116
    left=[
      ("What it helps you do","Connect the demands of a process to the burden on its users and the effects on the business."),
      ("When to use it","When auditing an existing process for ways to simplify it."),
      ("Example","A ticket takes 24 hours to reach the team that can fix it. The repair takes 20 minutes. The customer waits, repeats information and chases updates. Where does the burden come from? (Fictional case.)"),
      ("Before you start","Bring together people who run the process, those it serves and those who set its rules. Use their input and available data. Mark assumptions and unknowns."),
      ("Look for process debt","Demands that pile up, repeat, come too early, apply too widely, shift work to users or remain after their purpose changes.")
    ]
    for heading,body in left:
        text(c,24,y,heading,15,True);y=block(c,24,y+18,body,271,10.8,13.5,color=MUTED)+8
    assert y<485,y
    text(c,338,116,"A way to work through it",16,True);y=145
    steps=[
     ("Map the process","Name who it serves and what it should achieve. Map the five steps across the top: the trigger event, three core steps and the end event. Use more than one canvas if needed."),
     ("Examine each step through three lenses","Internal reality: ask who drives each demand, where the delay is and what we would lose by removing it. End-user reality: compare what users need with what we make them do and what they actually do. Look for effort, time, repetition, complexity and uncertainty. Business impact: link those demands and user experiences to the business effects. Look across steps. Record what matters; mark gaps in the evidence."),
     ("Decide what to keep, cut or fix","Keep what serves the need well. Cut what is not needed. Fix how or when other demands are met. Record a proposed change. Separate real risks from assumptions.")
    ]
    for i,(heading,body) in enumerate(steps,1):
        circle(c,345,y-4,9);text(c,345,y-.7,str(i),9,True,WHITE,"center")
        text(c,363,y,heading,13.2,True);y=block(c,363,y+17,body,405,10.7,13.4,color=MUTED)+12
    text(c,338,y,"Use the full-size canvas",11.3,True)
    y=block(c,338,y+16,"Pages 2 and 3 are 24 × 18 inches. Zoom in or use a shared board; print at full size for notes. The PDF is not fillable.",430,10.2,13,color=MUTED)
    assert y<498,y
    line(c,24,504,768,504,SAGE,.8);text(c,24,524,"A process can work well for its teams and still ask too much of its users.",13.3,True)
    assert block(c,24,543,"That burden affects the business too. The aim is to meet business needs with less burden, not to get rid of them. Check that a change does not just shift the burden or risk to someone else.",743,10.8,13.4,color=MUTED)<581
    text(c,24,575,'Make it your own.',9.8,True)
    text(c,24+pdfmetrics.stringWidth('Make it your own.  ','InterBold',9.8),575,'Use the questions that help you understand the process. Leave irrelevant cells blank.',9.8,color=MUTED)
    footer(c,"Guide | 1 of 3");c.showPage()

# Shared row prompts retain the full four-lens audit. No summary, ribbon or score.
SECTIONS=[
 ("Internal Reality","What the business asks for and why",[
    ("Whose requirement drives this?","Tasks, checks, approvals, rules, decisions",["Support requires a ticket with a description and logs.","Support uses an arrival-order queue, even for urgent cases.","Support requires standard checks before escalation.","A manager must approve the handoff. The next team requests the logs again.","Engineering must repair the issue and confirm that service works."]),
    ("What would we lose if we removed this?","Business or user need, benefit or risk",["Without intake, we lose a case record and diagnostic evidence.","Without routing, we lose a way to assign work fairly. Arrival order is not the only option.","Without relevant checks, simple faults may take up specialist time.","Without routing review, cases may reach the wrong team. Repeat log requests add no evidence here.","Without repair and verification, we cannot confirm service is restored."]),
    ("Where's the delay?","Active tasks, waiting, handoffs, approvals",["Time to submit not measured.","6 hours waiting for first reply.","6 hours for checks, reply and return to the queue.","12 hours for approval, handoff and repeat review.","20 minutes for repair and verification; no additional wait identified."])
 ]),
 ("End User Reality","What the user needs and experiences",[
    ("What do they see?","Messages, status, instructions",["Ticket form and auto-reply.","No useful status update.","Generic instructions, unrelated to supplied logs.","Escalation message, then a second request for the logs.","Repair update and confirmation."]),
    ("What do they need vs what we make them do?","Effort, time, repetition, complexity, uncertainty",["Need: urgent help. Asked: fill form and upload logs.","Need: timely response and status. Asked: wait.","Need: review of evidence. Asked: retry checks and report back.","Need: a fix. Asked: resend logs and explain the issue again.","Need: restored service. Asked: confirm it works."]),
    ("What do they actually do?","Actions, workarounds, retries, abandonment",["Submit a ticket with logs.","Chase the account team for an update.","Try the checks and reply that the issue persists.","Resend the logs to the new team.","Verify that service works."])
 ]),
 ("Business Impact","What the process costs or enables",[
    ("Time to Outcome","How does this affect elapsed time?",["Case logged at start.","6 hours before first reply.","12 hours since intake.","24 hours before Engineering sees the case.","Total: 24 hours 20 minutes."]),
    ("Completion Rate","Do users complete this process?",["Unknown for other cases.","Check whether cases stall in the queue.","Check whether users give up after repeated checks.","Check for cases that stall during handoff.","This case is resolved; wider completion rate unknown."]),
    ("Outcome Quality","Does this help achieve the intended result?",["Logs provide evidence for diagnosis.","Urgent cases are not identified early.","The checks did not address this issue.","The second request adds no new evidence in this case.","Service restored; fix verified."]),
    ("Long-term Value","Does this build trust or ongoing value?",["One record can support follow-up.","Silence may undermine trust.","Irrelevant checks may weaken confidence.","Repeating requests may weaken confidence in handoffs.","A clear repair record supports later follow-up."]),
    ("Attrition Risk","Might users stop using the service?",["Not assessed.","Test whether long waits affect retention.","Not assessed.","Test whether repeat handoffs affect retention.","No evidence of customer loss or renewal impact."]),
    ("Support Burden","Does this prevent or create future work?",["One case record avoids duplicate intake.","Status chase adds work for the account team.","Extra checks and replies add work for both sides.","Repeat review and log requests add work for both teams.","A repair record can help prevent repeat investigation."])
 ]),
 ("Decision","Explore changes to meet the need with less burden",[
    ("Can we make exceptions at this step? Under what conditions?","Urgent cases, prior evidence, low complexity",["Offer a faster intake route for severe issues; log the case either way.","Prioritize verified severe issues.","Skip irrelevant checks when logs already show the fault.","Fast-track clear cases that meet escalation criteria.","Retain repair and verification."]),
    ("What actually breaks if we skip this vs what just scares us?","Distinguish real risks from assumptions",["Real: loss of the case record. Untested: urgent intake would bypass logging.","Real: limited specialist capacity. Untested: priority routing would be unfair.","Real: missing relevant checks. In this case, the logs already show the fault.","Real: wrong routing or lost evidence. Repeat log requests add no evidence here.","Real: the service issue could remain unresolved. Keep repair and verification."]),
    ("If we fixed this, what would users gain?","What burden could we reduce?",["Less effort to seek urgent help.","Less waiting and uncertainty.","Fewer unnecessary checks and replies.","No repeat log request; less delay.","The benefit of a reliable fix."])
 ])
]
DECISIONS=[("FIX","Keep the case record; add urgent intake."),("FIX","Test priority routing for severe cases."),("FIX","Use checks that fit the evidence."),("CUT / FIX","Cut repeat log requests; pass logs on. Retain needed review."),("KEEP","Repair and verify the fix.")]
STEP_NAMES=["Submit ticket","Wait in queue","Troubleshoot","Escalate & review","Repair & confirm"]

def audit(c,example):
    global W,H
    W,H=1728,1296;c.setPageSize((W,H))
    m=32;end=W-m;total=W-2*m;left=286;cw=(total-left)/5
    text(c,m,49,TITLE,38,True)
    text(c,m,77,SUBTITLE,17,color=MUTED)
    text(c,m,103,"Worked example · Fictional service issue; all times are illustrative" if example else "Audit an existing process.",14.5,True,TERR if example else MUTED)
    for i,s in enumerate(["Map the process\nin five steps.", "Examine each step\nthrough three lenses.", "Decide what to keep,\ncut or fix."],1):
        x=940+(i-1)*252
        circle(c,x+13,46,13);text(c,x+13,51,str(i),14.5,True,WHITE,"center")
        assert len(wrap(s,214,14,True))==2
        assert block(c,x+36,43,s,214,14,17,True)<96
    y=120
    # Four context fields, across the full canvas.
    fields=[("Process","Support ticket resolution"),("Owner or team","Support / Engineering"),("Who does this process serve?","Customers with a serious service issue"),("What should the process achieve?","Restore service and confirm the fix")]
    for idx,(label,value) in enumerate(fields):
        x=m+idx*total/4;w=total/4
        rect(c,x,y,w,50,WHITE,LINE)
        text(c,x+10,y+17,label,12.7,True,DARK)
        if example: text(c,x+10,y+37,value,14.1)
    y+=63
    text(c,m,y+2,"Use evidence where you have it. Mark assumptions and unknowns. Look across steps as well as down each column.",14,color=MUTED)
    y+=10
    # Column headings, horizontal flow.
    rect(c,m,y,left,58,MID,LINE)
    text(c,m+12,y+23,"Process steps",16,True)
    text(c,m+12,y+43,"From start to finish →",13,color=MUTED)
    for i in range(5):
        x=m+left+i*cw;rect(c,x,y,cw,58,MID,LINE)
        role="Trigger Event" if i==0 else "End Event" if i==4 else "Core Step"
        text(c,x+11,y+19,f"Step {i+1}",12.2,True,DARK)
        text(c,x+cw-11,y+19,role,12.2,color=MUTED,align="right")
        if example:text(c,x+11,y+42,STEP_NAMES[i],17,True)
        else:line(c,x+12,y+43,x+cw-12,y+43,SAGE,.7)
    y+=58
    # Fit all original levels of analysis on the one working surface.
    row_h=[58,58,58,58,58,58,48,48,48,48,48,48,58,58,58]
    ri=0
    for idx,(section,desc,rows) in enumerate(SECTIONS):
        rect(c,m,y,total,29,DARK,DARK)
        text(c,m+10,y+20,section,17,True,WHITE)
        text(c,m+left+10,y+20,desc,14,color=WHITE)
        y+=29
        for prompt,cue,answers in rows:
            h=row_h[ri];ri+=1
            rect(c,m,y,left,h,PALE,LINE)
            yy=block(c,m+9,y+17,prompt,left-18,14.4,16.4,True)
            assert block(c,m+9,yy+1,cue,left-18,11.4,13.1,color=MUTED)-13.1<=y+h-4,(prompt,y,h)
            for i in range(5):
                x=m+left+i*cw;rect(c,x,y,cw,h,WHITE,LINE)
                if example:
                    yy=block(c,x+10,y+16,answers[i],cw-20,12.7,14.5,color=INK)
                    assert yy-14.5<=y+h-5,(prompt,i,yy,y,h)
            y+=h
    h=59
    rect(c,m,y,left,h,MID,LINE)
    text(c,m+10,y+20,"KEEP / CUT / FIX",16,True)
    text(c,m+10,y+40,"Proposed decision and why",12.5,color=MUTED)
    for i,(label,why) in enumerate(DECISIONS):
        x=m+left+i*cw;rect(c,x,y,cw,h,MID if example else WHITE,LINE)
        if example:
            text(c,x+10,y+18,label,14,True,TERR if "CUT" in label else DARK)
            assert block(c,x+10,y+34,why,cw-20,12.5,14)-14<=y+h-4
        else:text(c,x+10,y+19,"Keep  /  Cut  /  Fix",12,color=MUTED)
    y+=h
    assert y<H-55,(y,H)
    text(c,m,y+22,"Keep what meets the need well. Cut what is not needed. Fix how or when other demands are met. Test changes before acting.",13.5,color=MUTED)
    footer(c,("Worked example | 3 of 3" if example else "Canvas | 2 of 3")+" · 24 × 18 in",m,11.4)
    c.showPage()

if __name__=="__main__":
    out=ROOT/"canvas.pdf";c=canvas.Canvas(str(out),pageCompression=1)
    c.setTitle("Process Audit Canvas Guide and Tool");c.setAuthor("Pragati Sinha | Proof Sprint")
    guide(c);audit(c,False);audit(c,True);c.save()
    with fitz.open(out) as d:
        for i,name in enumerate(["guide","canvas","example"]):
            scale=2 if i==0 else 1.8
            d[i].get_pixmap(matrix=fitz.Matrix(scale,scale),alpha=False).save(ROOT/(name+".png"))
    print(out)
