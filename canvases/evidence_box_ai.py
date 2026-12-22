"""AI Fit, formerly Evidence Box: AI Edition. Cell names and all 48 questions come from the August 2026 version."""
from design import *
from evidence_box import rows,summary
W,H=2280,1640
columns=[
 ('Problem Evidence','What people believe is happening',[
  ('Claims & Hypotheses','Is the problem real, or is the solution looking for a problem?',['What does everyone say this AI initiative will fix?','What sparked this conversation? (A demo? A competitor announcement? An exec mandate?)','What is being assumed that hasn’t actually been tested?']),
  ('Hard Signals & Data','What does the data say, independently of the AI proposal?',['What numbers back this up? (Volume, cost, time, error rates. Your numbers, not the vendor’s.)','How long has this been a problem, and is it getting worse?','What has already been tried, and did it work?']),
  ('Inherited Limits','What is already true that would make this harder than it looks?',['What data problems exist? (Quality issues, access gaps, who actually owns it)','What regulations, legal rules, or compliance requirements apply here?','What approval chains or org dynamics would slow this down?']),
  ('Cost of Inaction','Does this actually need solving now, and is AI the right response to that urgency?',['What breaks or gets worse if you do nothing for 12 months?','What is the actual cost? (Revenue lost, risk growing, capacity shrinking.)','Is this a real crisis, or a convenient moment for a solution that’s been waiting?'])]),
 ('User Behavior','What users and teams actually do',[
  ('Observed Actions','Does the AI fit the real workflow, or the ideal one?',['What do the people in this workflow actually do, step by step?','Where have they built workarounds, shortcuts, or unofficial tools to cope?','Does their actual behavior match what the AI proposal assumes they do?']),
  ('Acute Breaks','Is AI targeting the real break point, or just a visible one?',['Where does the workflow reliably fail, slow down, or produce errors?','Where do people stop, escalate, or give up entirely?','What friction is AI supposed to remove? Does removing it actually solve anything?']),
  ('Handoffs & Escalations','Does AI create new risk by removing a human from the loop?',['Who owns the output once the AI produces it? Is that clearly assigned?','What decisions still require a human after the AI acts, and who makes them?','Where does accountability already break between teams, and does AI fix that or hide it?']),
  ('Coping Mechanisms','What is the workaround telling us that the proposal is ignoring?',['What workarounds have people already built to deal with this?','What do those workarounds tell you about what actually needs to be fixed?','Is AI solving a real gap, or automating around a deeper problem that isn’t getting addressed?'])]),
 ('Solution Tests','What fixes are worth exploring',[
  ('Proposed Fixes','Is AI the right fix, or just the first fix that got attention?',['What is the AI proposal, exactly? What does it do, cost, and require?','What are the non-AI options that could solve the same problem?','Why AI over those alternatives? Has that assumption been tested?']),
  ('Vetted Fixes','What does tested evidence say, not assumed evidence?',['Has this AI approach been piloted or tested anywhere comparable?','What did those tests actually show? Not the vendor’s version. The real results.','What went wrong or changed during testing that the original proposal didn’t account for?']),
  ('Guardrails & Rules','What are we committing to that we can’t easily walk back?',['What budget, timeline, and approval limits does this need to stay inside?','What becomes irreversible once this starts? (Contracts signed, processes changed, dependencies locked in)','Who is accountable for this AI in ongoing operations, not just at launch?']),
  ('Metrics to Watch','How will we know, in 90 days and in 12 months, whether this was the right call?',['What is the one metric that confirms this worked, in real operations, not just in a pilot?','What early signals would tell you the AI is working as intended?','What would make you pause, review, or pull the plug?'])])]
def draw(b,detail,title,question):
    b.cap(48,48,'Proof Sprint')
    b.line(202,48,202,61,border,1.3);b.cap(217,48,'Detailed' if detail else 'Lean',muted,size=12.6)
    y=86
    for part in title.replace(': ',':\n').split('\n'):b.text(46,y,part,44,'B');y+=52
    y=b.para(48,y+12,question,340,21,29)
    y=b.box(48,y+26,345,'What it is','One page to gather and organize proof before you invest in AI. Use it before a readiness sprint, business case, pilot approval, vendor selection, or any AI investment decision.')
    for n,(t,body) in enumerate([
      ('State the hypothesis','Write what AI is supposed to solve, and how. Treat it as a hypothesis until the evidence backs it up.'),
      ('Gather the evidence','Record the top row as is: what people claim, do, and suggest. Then work down: verify it, test it against your limits, and weigh what’s at stake.'),
      ('Decide what’s next','Read the whole board. What does the evidence say the cause is? What did it change your mind about?')],1):
        y=b.step(95,y+44,n,t,body,298)
    b.line(48,y+38,393,y+38,faint);b.cap(48,y+66,'Using this board')
    y=b.para(48,y+98,'Pick the questions that matter for this decision. Use the lean board to capture what you learn, or keep this one as a desk reference.' if detail else 'Each box has one key question. If you get stuck, the detailed board has three more. Not every box needs an answer, but a gap you can’t fill is worth noting.',343,17,25)
    assert y<H-90,y
    L,R=434,W-434;x0=558;gap=14;w=(R-x0-2*gap)/3;top=242;h=266;vg=12
    b.rect(L,44,R-L,106,paper,13,sage,1.6);b.cap(L+22,62,'Problem hypothesis')
    b.text(L+22,94,'We believe AI will solve [specific problem] by [mechanism], resulting in [measurable outcome].',17.5,'R',muted)
    for c,(name,sub,cells) in enumerate(columns):
        x=x0+c*(w+gap)
        b.text(x,170,name,22,'B',dark);b.text(x,200,sub,16,'R',muted);b.line(x,229,x+w,229,sage,2)
        for r,(cell,key,more) in enumerate(cells):
            yy=top+r*(h+vg)
            b.rect(x,yy,w,h,soft if r==3 else paper,12,border,1.4)
            b.text(x+16,yy+15,cell,18.5,'B')
            t=b.para(x+16,yy+45,key,w-32,16,21,'B' if detail else 'I',rustink)+7
            if detail:
                for q in more:
                    b.dot(x+20,t+9,2.6,sage);t=b.para(x+32,t,q,w-46,15.5,20)+5
            assert t<=yy+h-3,(cell,t-yy-h)
    for r,name in enumerate(rows):
        yy=top+r*(h+vg)
        b.para(L,yy+17,name,108,18,23,'B',rustink if r==3 else dark)
        if r<3:
            b.line(L+8,yy+76,L+8,yy+h-12,border,1.6)
            b.line(L+2,yy+h-19,L+8,yy+h-12,border,1.6);b.line(L+14,yy+h-19,L+8,yy+h-12,border,1.6)
    ys=top+4*h+3*vg+26
    b.cap(L,ys,'Evidence summary');b.line(L+190,ys+8,R,ys+8,faint)
    sw=(R-L-3*gap)/4
    for n,(name,hint,_) in enumerate(summary):
        x=L+n*(sw+gap);yy=ys+28
        b.rect(x,yy,sw,154,peach if n==3 else paper,12,None if n==3 else border,1.4)
        b.text(x+16,yy+14,name,17.5,'B',rustink if n==3 else ink)
        if n<3:b.para(x+16,yy+41,hint,sw-32,15,20,'R',muted)
        else:
            for k,lab in enumerate(['Proceed','Pause','Reframe','Not yet']):
                xx=x+24+(k%2)*150;yb=yy+62+(k//2)*42
                b.dot(xx,yb,7,paper,rustink,1.6);b.text(xx+16,yb-8.5,lab,17,'B')
    assert ys+182<H-62,ys
    x=W-393;b.reading_key(x,'What to look for');y=100
    for t,body in [
     ('Read down','The top row is raw: what’s claimed, observed, and proposed. Each row tests it further. The bottom row helps you decide whether to act.'),
     ('Read across','Do the claims, the behavior, and the fixes describe the same problem? If they don’t, look again before you invest.'),
     ('Where is the board heavy?','Dense with AI ideas and light on behavior and the problem? That can be a solution in search of a problem. Heavy at the top can be a feature factory that ignores its limits. At the bottom, analysis paralysis.'),
     ('Already live and not working?','Start on the right with the AI you have. Work back to the behavior and the problem it missed.')]:
        b.line(x,y+9,x+15,y+9,sage,3);y0=b.para(x+27,y,t,316,18,23,'B')
        y=b.para(x+27,y0+6,body,316,16.5,23)+40
    end=b.box(x,y+6,345,'Evidence, not enthusiasm','A no counts. So does finding a simpler fix that doesn’t need AI.',True)
    assert end<H-80,end
