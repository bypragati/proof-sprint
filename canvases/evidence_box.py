"""Evidence Box. Cell names, prompts, and quotes come from the published August 2026 version."""
from design import *
W,H=2280,1600
rows=['Start with','Verify with','Pressure test','Decide using']
columns=[
 ('Problem Evidence','What people believe is happening',[
  ('Claims & Hypotheses','Revenue’s leaking somewhere in onboarding.',['What stakeholders say the problem is','Assumptions driving the request','Stated goals or desired outcomes']),
  ('Hard Signals & Data','You can see the spike in tickets after that release.',['Quantitative data confirming the problem','Error logs, support tickets, NPS scores','Trend data showing direction and severity']),
  ('Inherited Limits','We’re locked into this vendor until renewal.',['Technical debt, legacy constraints','Org structure or policy forcing functions','Budget, headcount, or access limitations']),
  ('Cost of Inaction','When it happens, everything stops until someone fixes it.',['What happens if nothing changes','Revenue risk, churn risk, operational cost','Reputational or regulatory exposure'])]),
 ('User Behavior','What users and teams actually do',[
  ('Observed Actions','We follow the process that’s in the SOP.',['What users actually do, not what they say','Patterns from observation or interviews','Frequency and context of behaviors']),
  ('Acute Breaks','This is where everything always gets stuck.',['Points where the workflow fails completely','Where users abandon, escalate, or stop','Highest-friction handoff moments']),
  ('Handoffs & Escalations','I send an email and hope someone picks it up.',['Where ownership breaks between teams','Escalation triggers and gap ownership','Informal workarounds that fill gaps']),
  ('Coping Mechanisms','Honestly, I keep my own spreadsheet because it’s faster.',['Workarounds users have invented themselves','Shadow systems, spreadsheets, manual steps','The invisible work that keeps things moving'])]),
 ('Solution Tests','What fixes are worth exploring',[
  ('Proposed Fixes','Can we just add a dropdown for that?',['Early-stage ideas and suggestions','Vendor recommendations or quick wins','Scope before validation']),
  ('Vetted Fixes','We flipped it on for one region and the ticket volume finally dipped.',['Solutions validated against real evidence','Prototypes tested with actual users','Pilots or proof-of-concept results']),
  ('Guardrails & Rules','Security won’t let that data leave our tenant.',['Compliance, legal, or regulatory constraints','Non-negotiables that bound the solution space','Risk thresholds and approval gates']),
  ('Metrics to Watch','If this works, support never has to touch license renewals again.',['Leading indicators that signal improvement','Outcome metrics tied to solution hypothesis','Guardrail metrics that flag regression'])])]
example=[
 [['Leadership believes ticket volume is the problem: too many simple questions, not enough agents.','A vendor demo showed 70% ticket deflection, so the ROI looks obvious.','The bot will run itself once it’s in.'],
  ['68% of 500 sampled tickets could be solved with the FAQ.','Tier 1 takes 4 to 6 hours. The SLA is 2.','Satisfaction dropped from 4.2 to 3.6 in six months.','The same questions flood in after every release, when docs lag behind.'],
  ['Budget covers a bot pilot, not new staff.','Zendesk has priority routing. It’s never been configured.','Doc updates need product team approval, which takes 4 to 6 weeks.','What Sarah knows is tribal and mostly undocumented.'],
  ['Replacing one agent costs $30K+.','40% user growth is projected for next year.','Sarah is a single point of failure. If she leaves, the team loses its institutional memory overnight.']],
 [['Agents triage every ticket by hand.','They copy from the wiki, realize it’s outdated, write an answer from memory, and never update the wiki.','Customers submit a ticket first. It’s “faster to ask than to search your docs.”'],
  ['First in, first out. Password resets delay critical API issues.','Friday 4 pm ticket, seen Monday 9 am. No weekend coverage.','Mark and Elena route around the docs to ask Sarah. Her queue is 40% longer than theirs.'],
  ['Every escalation routes to Sarah informally.','No SLA exists for doc updates.','Customers mark tickets “urgent” to jump the queue. 35% of those aren’t.','Critical tickets get buried under fake-urgent ones.'],
  ['Sarah keeps a cheat sheet of 40+ answers, so simple questions get answered. That problem can wait. Depending on Sarah can’t.','Overwhelmed agents cherry-pick easy tickets. The metrics look better. The problem doesn’t get solved.']],
 [['AI chatbot (the vendor’s proposal).','Hire two or more agents.','Configure Zendesk priority routing.','Sarah records walkthroughs for the top 10 questions.','Saturday two-hour rotation.','Make customers check the help center first.'],
  ['Priority routing [TESTED, WORKED]: response time on complex tickets dropped 40%.','Sarah’s videos [TESTED, PROMISING]: “ask Sarah” interruptions dropped 60%.','Weekend rotation [DISCUSSION, FEASIBLE]: $150 a weekend.','AI chatbot [DEMO, WORKS BUT…]: 72% of Tier 1 right. Customers prefer it to a 4-hour wait.'],
  ['The bot needs about 25 hours of maintenance a week, mostly from Sarah. That isn’t optional.','A fully autonomous bot was rejected. Trust lost to bot errors is harder to recover from than a slow reply.','Hiring was declined.','Routing needs 2 to 3 days from IT.'],
  ['Leading: Tier 1 in under 2 hours. Complex tickets in under 4. Friday backlog cleared by Monday 9 am.','Outcome: satisfaction back to 4.0 or higher.','Guardrail: Sarah’s queue. More than 30% longer than her teammates’ is a red flag.']]]
summary=[('Root cause','Based on evidence, not the original proposal','Workflow design, not ticket volume: a first in, first out queue, no weekend coverage, and Sarah as a single point of failure. The bot was treating a symptom.'),
 ('What shifted','What the evidence confirmed, challenged, or reframed','The routing they need is already in Zendesk. The vendor’s “100 hours saved” is 75 once maintenance is counted. Three small changes could match it.'),
 ('Still unresolved','What needs answering before committing','Can Sarah keep up the videos on top of her queue? Will IT prioritize the routing? Will this hold if users grow 40%?'),
 ('Next move','','Pause on the bot. Proceed with the three low-cost fixes. Revisit it if satisfaction isn’t above 4.0 within 90 days.')]
def draw(b,i,title,question):
    b.cap(48,48,'Proof Sprint')
    if i:b.line(202,48,202,61,border,1.3);b.cap(217,48,'Worked example',muted,size=12.6)
    b.text(46,86,title,44,'B')
    y=b.para(48,151,question.replace('know this','know\nthis'),340,21,29)
    if i:
        y=b.box(48,y+32,345,'AI chatbot for support','Three agents, Sarah, Mark, and Elena, handle 150 to 200 tickets a day. Replies take 4 to 6 hours. Leadership wants a chatbot.')
        steps=[('State the hypothesis','The chatbot goes in as proposed. Nobody argues with it yet.'),
               ('Gather the evidence','The data confirms slow replies. Watching the team shows why: the queue, the weekends, and how much depends on Sarah.'),
               ('Decide what’s next','Three smaller fixes come first. The bot isn’t ruled out. It has to earn its 25 hours of maintenance a week.')]
    else:
        y=b.box(48,y+32,345,'What it is','One page to gather and organize proof before you pour time and budget into an idea. Use it when you’re time-strapped, on the back foot, or at risk of a knee-jerk solution.')
        steps=[('State the hypothesis','Write the change you’ve been asked for and the problem it should solve. Treat it as a hypothesis until the evidence backs it up.'),
               ('Gather the evidence','Record the top row as is: what people claim, do, and suggest. Then work down: verify it, test it against your limits, and weigh what’s at stake.'),
               ('Decide what’s next','Read the whole board. What does the evidence say the cause is? What did it change your mind about?')]
    for n,(t,body) in enumerate(steps,1):y=b.step(95,y+46,n,t,body,298)
    if not i:
        b.line(48,y+42,393,y+42,faint);b.cap(48,y+72,'Using this board')
        y=b.para(48,y+104,'The quotes show the kind of thing you might hear. The prompts under them suggest where to look. Add evidence as it comes in. Not every box needs an answer, but a gap you can’t fill is worth noting.',343,17,25)
    assert y<H-90,y
    # Working surface
    L,R=434,W-434;x0=558;gap=14;w=(R-x0-2*gap)/3;top=242;h=256;vg=12
    b.rect(L,44,R-L,106,paper,13,sage,1.6);b.cap(L+22,62,'Problem hypothesis')
    if i:b.para(L+22,91,'We believe an AI chatbot will solve our 4 to 6 hour response times by handling 70% of Tier 1 tickets, resulting in Tier 1 replies within 2 hours.',R-L-44,18.5,25,'B')
    else:b.text(L+22,94,'We believe [change] will solve [specific problem] by [mechanism], resulting in [measurable outcome].',17.5,'R',muted)
    for c,(name,sub,cells) in enumerate(columns):
        x=x0+c*(w+gap)
        b.text(x,170,name,22,'B',dark);b.text(x,200,sub,16,'R',muted);b.line(x,229,x+w,229,sage,2)
        for r,(cell,quote,prompts) in enumerate(cells):
            yy=top+r*(h+vg)
            b.rect(x,yy,w,h,soft if r==3 else paper,12,border,1.4)
            b.text(x+16,yy+15,cell,18.5,'B')
            if i:
                t=yy+46
                for note in example[c][r]:
                    b.dot(x+20,t+9,2.6,sage);t=b.para(x+32,t,note,w-46,15.7,20.5)+5
                assert t<=yy+h-3,(cell,t-yy-h)
            else:
                t=b.para(x+16,yy+45,'“'+quote+'”',w-32,15.5,20,'I',rustink)+5
                for p in prompts:
                    assert length(p,15)<=w-32,p
                    b.text(x+16,t,p,15,'R',muted);t+=20
    for r,name in enumerate(rows):
        yy=top+r*(h+vg)
        b.para(L,yy+17,name,108,18,23,'B',rustink if r==3 else dark)
        if r<3:
            b.line(L+8,yy+76,L+8,yy+h-12,border,1.6)
            b.line(L+2,yy+h-19,L+8,yy+h-12,border,1.6);b.line(L+14,yy+h-19,L+8,yy+h-12,border,1.6)
    ys=top+4*h+3*vg+26
    b.cap(L,ys,'Evidence summary');b.line(L+190,ys+8,R,ys+8,faint)
    sw=(R-L-3*gap)/4
    for n,(name,hint,answer) in enumerate(summary):
        x=L+n*(sw+gap);yy=ys+28
        b.rect(x,yy,sw,154,peach if n==3 else paper,12,None if n==3 else border,1.4)
        b.text(x+16,yy+14,name,17.5,'B',rustink if n==3 else ink)
        if i:
            end=b.para(x+16,yy+42,answer,sw-32,15.5,20.5);assert end<=yy+152,(name,end-yy)
        elif n<3:b.para(x+16,yy+41,hint,sw-32,15,20,'R',muted)
        else:
            for k,lab in enumerate(['Proceed','Pause','Reframe','Not yet']):
                xx=x+24+(k%2)*150;yb=yy+62+(k//2)*42
                b.dot(xx,yb,7,paper,rustink,1.6);b.text(xx+16,yb-8.5,lab,17,'B')
    assert ys+182<H-62,ys
    # Reading guide
    x=W-393;b.reading_key(x,'What to look for');y=100
    guide=[('Read down','The top row is raw: what’s claimed, observed, and proposed. Each row tests it further. The bottom row helps you decide whether to act.'),
     ('Read across','Do the claims, the behavior, and the fixes describe the same problem? If they don’t, look again before you build.'),
     ('Where is the board heavy?','On the right can mean a solution in search of a problem. At the top, a feature factory that ignores its limits. At the bottom, analysis paralysis.'),
     ('A workaround that holds','If people cope well enough today, the problem may be able to wait. If there’s no way around it, it probably can’t.'),
     ('Already live and not working?','Start on the right with the fix you have. Work back to the behavior and the problem it missed.')]
    if i:guide=[('Read down','The claim was ticket volume. The data confirms slow replies, but it doesn’t show that volume is the cause.'),
     ('Read across','Leadership describes a volume problem. Behavior points to the queue, the weekends, and Sarah. The two tested fixes address the queue and Sarah.'),
     ('What a demo can’t tell you','72% right is a strong result, and customers liked it. It says nothing about 25 hours of maintenance a week, or who would do it.'),
     ('A workaround that holds','The cheat sheet handles simple questions well enough for now. Relying on one person to keep it going is the bigger risk.'),
     ('How far did each fix get?','The labels under Vetted Fixes keep a tested fix, a demo, and a conversation from looking like the same kind of proof.')]
    for t,body in guide:
        b.line(x,y+9,x+15,y+9,sage,3);y0=b.para(x+27,y,t,316,18,23,'B')
        y=b.para(x+27,y0+6,body,316,16.5,23)+40
    end=b.box(x,y+6,345,'A pause, not a no' if i else 'Evidence, not enthusiasm','A no counts. Sometimes the most useful thing the evidence can tell you is not to build it.' if not i else 'The team didn’t reject AI. It found out what the bot would cost and what to try first.',True)
    assert end<H-80,end
