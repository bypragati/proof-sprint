"""Rebuild the reviewed artwork from the specified Git revision.
Run from the site repository root in a clean worktree with the base commit available.
Use the selected approved PDF files directly for publication. Regeneration is optional.
Requires PyMuPDF 1.26.6, FontTools, and the Inter WOFFs in fonts.
Run without arguments for all packs or pass zero-based positions in the frozen file list.
Rebuild in a private directory so a source mismatch cannot overwrite current work.
"""
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess, sys, shutil, json, os
revision='eb37f3cb68e5724d890e87894093ba47dd6631bb'
repo=Path(__file__).resolve().parents[1]
tmp=TemporaryDirectory()
os.chdir(tmp.name)
data={'10-line-use-case': ['Define a concrete AI use case.', 'Where could AI help with a specific task?'], 'ai-pilot-canvas': ['Find out whether an AI solution is worth a larger investment.', 'Is this AI pilot worth a bigger investment?'], 'ai-safety-card': ['Report problems or unexpected behavior while using AI.', 'How do I report a problem with AI at work?'], 'behavior-lens': ['Find and diagnose process friction.', 'Where do people struggle, and how do they work around it?'], 'behind-the-bottleneck': ['Analyze a known bottleneck.', 'Why does work keep getting stuck here?'], 'bye-canvas': ['Pass on unspoken knowledge before you leave.', 'What should I pass on before I leave?'], 'glossary-on-steroids': ['Capture the business context behind key terms.', 'What do these terms mean in our business?'], 'hi-canvas': ['Learn how a new team really works.', 'How does my new team really work?'], 'invisible-work-canvas': ['Uncover the hidden work a change creates.', 'What extra work will this change create, and for whom?'], 'pivot-radar': ['Anticipate the demands of a proposed change.', 'How far will this change stretch our team right now?'], 'process-audit-canvas': ['Find where a process creates avoidable burden.', 'Which parts of this process should we keep, cut, or fix?'], 'process-design-explorer': ['Map what must be true to achieve an outcome.', 'What must be true to achieve the outcome we want?'], 'process-gate': ['Reduce the burden of moving a process forward.', 'What must people do before work can move forward?'], 'requirements-compass': ['Separate what you know from what people want, assume or believe.', 'What do we know, and what are we assuming?'], 'scope-check': ['Decide if a proposed project is worth pursuing.', 'Is this project worth pursuing?'], 'solution-field-map': ['Explore different ways to solve the same problem.', 'What other ways could we solve this problem?']}
shutil.copytree(repo/'fonts','base/fonts')
for name in data:
    folder=Path('base/tools')/name
    folder.mkdir(parents=True)
    dest=repo/'tools'/name
    for file in ['canvas.pdf','README.md']:
        (folder/file).write_bytes(subprocess.check_output(['git','-C',str(repo),'show',revision+':tools/'+name+'/'+file]))
    for file in dest.glob('*.png'):
        (folder/file.name).touch()
    if data[name][1] != (dest/'README.md').read_text().split('*')[1]:
        raise ValueError('Check approved subtitle before rebuilding '+name)
    (Path('draft/tools')/name).mkdir(parents=True)
from pathlib import Path
from fontTools.ttLib import TTFont
import fitz, re, json,sys
B,D=Path('base'),Path('draft')

font=[]
for wt in ('regular','bold'):
 f=TTFont(B/f'fonts/inter-{wt}.woff');f.flavor=None;f.save(wt+'.ttf');font.append(fitz.Font(fontfile=wt+'.ttf'))
def col(v):return fitz.sRGB_to_pdf(int(v,16))
ink=col('303432');sage=col('516B5B');line=col('c8d1c9');muted=col('505c53');terra=col('b76a46');white=(1,1,1)
def put(x,y,s,size=10,bold=False,c=ink,w=None,align=0):
 if not s:return
 b=int(bold);wid=font[b].text_length(s,fontsize=size)
 if w and wid>w:size*=w/wid;wid=w
 p.insert_text((x-wid*align,y),s,fontname=('PSReg','PSBold')[b],fontfile=('regular.ttf','bold.ttf')[b],fontsize=size,color=c)
def box(x,y,r,b,fill=white,color=None):
 p.draw_rect((x,y,r,b),color=color,fill=fill,width=.65)
def rows(x,y,lines,size=10,b=False,c=ink,step=12,w=112):
 for j,u in enumerate(lines.split('|')):put(x,y+step*j,u,size,b,c,w,.5)
def ring(lens,ex):
 box(18,119,775,562)
 cx,cy=396,345
 for r,cl in zip([205,142,80],['f7f9f7','eaf0eb','d7e3d9']):p.draw_circle((cx,cy),r,color=line,fill=col(cl),width=.75)
 for a,b in [((191,345),(601,345)),((396,140),(396,150)),((396,188),(396,211)),((396,247),(396,273)),((396,310),(396,550))]:p.draw_line(a,b,color=col('a3b4a8'),width=.8)
 names=['Inefficiencies','Bottlenecks','Misalignment','Workarounds'] if lens else ['Real problems','Assumed solutions','Perceived constraints','Wants and wishes']
 desc=['Where do people|spend more time or|effort than needed?','Where does work|slow down, pile up,|or stop?','What gets lost|between teams,|people, or systems?','What do people do|outside the usual|process to get by?'] if lens else ['What problems have|we seen or measured?|What evidence do|we have?','Which fixes sound|useful? Would they|solve the right|problem?','Which limits have we|taken for granted?|Have we tested them?','What would people|like to see or do?|What needs might|lie behind a wish?']
 for j,name in enumerate(names):
  x=100 if j%2==0 else 692;y=266 if j<2 else 398
  box(x-76,y-17,x+76,y+5,sage);put(x,y-3,name,10,1,white,146,.5);rows(x,y+22,desc[j],9.4,0,muted,13,150)
 for j,n in enumerate(['Minor impact','Significant impact','Critical impact'] if lens else ['Little or no evidence','Some evidence','Strong evidence']):
  y=[164,226,286][j];put(cx,y,n,10.8,1,ink,155,.5)
 if not ex:
  for j,label in enumerate(['A small nuisance','Work suffers or needs rework','Serious harm or a lost outcome'] if lens else ['Guesses or opinions','A few observations','Seen, tested, or measured']):
   put(cx,[180,242,302][j],label,8.4,0,muted,142,.5)
 if not lens:
  p.draw_circle((34,155),8,fill=terra,color=None);put(34,158,'N',8.5,1,white,None,.5);put(48,158,'North Star tag',9,1,terra)
 if ex:
  notes=[(290,288,'Hourly checks|cost reps time|on every shift.'),(510,224,'Leads pile up|before|assignment.'),(500,309,'Territory checks|delay assignment|by an hour.'),(362,379,'No owner.|Some leads get|no reply.'),(487,414,'Reps duplicate|lead tracking in|spreadsheets.')] if lens else [(361,318,'2+ hour waits|linked to lower|conversion.'),(520,233,'Rebuild the|scoring model.'),(482,300,'A live view of|unclaimed leads|might help.'),(299,416,'Reps say rules|for territories|cause delays.'),(524,463,'A dashboard|for each rep.')]
  for j,(x,y,n) in enumerate(notes):
   a=32 if (lens and j==3) or (not lens and j==0) else 42
   box(x-a,y-21,x+a,y+21,white,col('9cb0a1'));rows(x,y-8,n,9,0,ink,11.5,2*a-5)
   if not lens and j==0:
    p.draw_circle((x-a,y-21),7.3,fill=terra,color=None);put(x-a,y-18,'N',8,1,white,None,.5)
def decision(ex):
 box(20,473,771,546)
 put(24,486,'Is the change worth the extra work?',12,1)
 put(24,502,'Capacity',9.6,1,sage);put(74,502,'Who has room for it?',9.5)
 put(245,502,'Ownership',9.6,1,sage);put(305,502,'Who has agreed to do it?',9.5)
 put(512,502,'Fit',9.6,1,sage);put(532,502,'Will it solve the problem?',9.5)
 box(24,510,768,544,col('edf2ee'))
 put(32,524,'Decision',10,1)
 put(32,537,'Weigh all three checks.',8.6)
 for j,(x,n,desc) in enumerate([(166,'Go','All three checks look good.'),(360,'Pilot','Test an open question.'),(561,'Stop and rethink','A key condition fails.')]):
  box(x,516,x+9,525,white,sage)
  if ex and j==2:p.draw_polyline([(x+1,520),(x+4,523),(x+9,516)],color=sage,width=1.8)
  put(x+15,524,n,9.6,1);put(x+15,537,desc,8.6)
def textspans(p):return [s for b in p.get_text('dict',flags=0)['blocks'] for l in b['lines'] for s in l['spans'] if s['text'].strip()]
def clean(s):
 return re.sub(r'\s+',' ',s).strip()
falls="""handoff|relationships|reply|fixes|tool|benefit|exceptions|accountability|low adoption|cut|what the AI did|correct it|process|know the history|delays|information|decisions|where the delay is|carry out its steps|what matters now|active work|Jake|set its rules|gaps|when they do not apply|discounts|privacy|limits|wifi issues|document|why it matters|their manager|invite contributions beforehand|ownership|a conversation guide|role|change|capacity|resources|bias|between steps|changes hands|consult others|money|how|processes|complexity|shift work to users|three core steps|discuss|returned work|stop|constraints|Success Signals|rule|design a meaningful experiment|unhelpful|identifying patterns|build-up|know the history|teams|support tickets|key contacts|expected value|processes|practices|unwritten rules|mapping friction|tasks|people|time|checks|the people involved|approvals|feedback|effort|questions|key relationships|evidence|support|workarounds|tasks|risks|rules|skills|data|options|knowledge|fixing lost points|repetition|assumptions""".split('|')
exact={'How to use it':'A way to work through it','Use it as you like.':'Make it your own','Start with the baseline':'Baseline','Explore readiness':'Readiness','Design the smallest useful pilot':'Pilot','Look beyond the experiment':'Implementation','Return to the evidence':'Learning loop','What is it?':'What it helps you do','Worth remembering':'Even success can create more work','Evidence →Revised assumptions →Decision & next action':'Evidence → Revised assumptions → Decision and next action','A sketch, not a specification.':'A brief gives you an idea to test','Primary actors':"Who’s involved",'Trigger':'What starts it','Today: 3 key steps (as-is)':'Today in three steps','With AI: 3 key steps (to-be concept)':'With AI in three steps','1-2 KPIs to watch':'One or two measures','Business area / process':'Business process','Who matters?':'Who should I get to know?','What gave you the most leverage here?':'What helped you most here?','What gave people the most leverage here?':'What helped people most here?','What do they need vs what we make':'What do they need? What do we ask','them do?':'them to do?','vs what just scares us?':'and what just scares us?','Est. hrs/wk':'Hours a week','e.g. already running at 90%.':'For example, running at 90%.','Map by type and severity':'Map by type and impact','Green: Do it now':'Green: Can do now','Green: Let’s go':'Green: Strong support','End User Reality':'End-user reality','Our Sources':'Our sources','Tech/Tooling':'Technology','Culture/Mindset':'Change in','Shift':'habits','Team Capacity':'Team strain','Capacity':'strain','Stakeholder':'Lack of','Appetite':'support','Thinking Prompt':'Thinking prompt','Dimension':'dimension','Dependencies':'dependencies','Disruption':'disruption','Impact':'impact','Team / role / project':'Team, role, or project','Goal / context':'Goal and context','Color by gate. Add the source (e.g. IT, policy) in parentheses.':'Color by gate. Note the source, such as IT or a policy.','who or what requires it in parentheses (e.g. IT, policy).':'who or what requires it in parentheses, such as IT or a policy.','Given what we now know, is this still worth pursuing? Take time to':'Given what you’ve learned so far, are the benefits worth the effort?','investigate open questions, consult others and revisit findings.':'Take time to check open questions, ask others, and revisit findings.','Scope Check':'Scope Check'}
for v in 'Area of Expertise|Attrition Risk|Business Impact|Changes Hands|Completion Rate|Core Step|Due Date|End Event|Internal Reality|New Owner|Outcome Quality|Pattern Check|Process Step|Reality Check|Support Burden|The Change|Time to Outcome|Trigger Event|Work Item|Why They Matter|Invisible Work Summary|What Changes|How Work Changes?|Long-term Value|Who Owns It?|After: Who?|Today: Who?|Invisible Work Created?|What They Know|What They Do|Key Tasks|Key Contacts'.split('|'):exact[v]=v.capitalize()
# Phrase-specific edits also cover series split over multiple lines.
punctuation={
 1:[('experiment and','experiment, and'),('data is usable and','data is usable, and')],
 2:[('unhelpful or','unhelpful, or'),('identifying patterns and','identifying patterns, and'),('override or stop','override, or stop')],
 3:[('support tickets and','support tickets, and')],
 5:[('key contacts and','key contacts, and'),('routines and workarounds','routines, and workarounds')],
 6:[('language, people and','language, people, and')],
 7:[('key relationships and','key relationships, and'),('a project or picking','a project, or picking'),('what to avoid and','what to avoid, and'),('gaps in your knowledge and','gaps in your knowledge, and')],
 8:[('note the extra tasks and','note the extra tasks, and'),('pilot or stop and rethink','pilot, or stop and rethink'),('fees and data security','fees, and data security')],
 9:[('training or support, or delivering the change in phases.', 'training, or support. Would it help to roll out the change in phases?')],
 10:[('repeats information and','repeats information, and'),('serves and those','serves, and those')],
 12:[('approvals and decisions. What','approvals, and decisions. What')],
 13:[('backlog or questioning','backlog, or questioning'),('ideas, limits and','ideas, limits, and')],
 14:[('constraints and gaps','constraints, and gaps'),('Success Signals and','Success Signals, and'),('measures from it and','measures from it, and')]
}
for i,(name,(old,q)) in enumerate(data.items()):
 if len(sys.argv)>1 and str(i) not in sys.argv:continue
 t=B/'tools'/name;out=D/'tools'/name
 d=fitz.open(t/'canvas.pdf')
 pics=['guide.png','canvas.png']+[f.name for pattern in ['canvas-part*.png','detailed.png','example*.png','reference.png'] for f in sorted(t.glob(pattern))]
 assert len(d)==len(pics)
 title=(t/'README.md').read_text().splitlines()[0][2:]
 d.set_metadata({'title':title+' Guide and Tool','author':'Pragati Sinha','subject':q})
 for k,p in enumerate(d):
  S=textspans(p);adds=[];nsub=0
  for a in S:
   x,y=a['origin'];v=clean(a['text']);val=v;size=a['size'];bold='bold' in a['font'].lower();c=fitz.sRGB_to_pdf(a['color']);r=fitz.Rect(a['bbox']);w=r.width+1;align=0;xx=x;yy=y
   if v==old:
    val=q;nsub+=1;w=740 if not k else (850 if p.rect.width>800 else 380)
   elif (i in [3,13,15] and k and 46<y<109 and x<410) or (k and i in (3,13) and 119<y<566) or (i==8 and k in [2,4] and 473<y<546) or (i==14 and k and 100<y<128) or (i==3 and k and 45<y<100):
    val=''
   elif i in [14,1,2] and y>590:
    val='Proof Sprint by Pragati Sinha | Free to use, not for resale | proofsprint.com' if x<200 else (['Guide','Lean canvas' if i!=2 else 'Card','Detailed canvas'][k]+f' | {k+1} of {len(d)}')
    size=7.7;w=520
    if x>200:xx=768;align=1
   elif i==14 and k and 'If the project is still worth' in v:val='Pause at Value Check before moving on.';xx=768;align=1
   elif i==14 and k:continue
   elif i==3 and not k and x>360 and 250<y<310:
    val={256:'Group issues by type. Place each closer to the center as its impact',272:'grows. Ask who is affected and what happens. Consider both the',288:'harm one event could cause and what repeated problems add up to.',303:'If people disagree, ask what each person has seen.'}[round(y)];w=398
   elif i==15 and not k and x>360 and 250<y<310:
    val={256:'Sometimes the easiest place to start is the North Star. What would',272:'you ideally like to achieve? You can work back to a Stretch Goal,',288:'then a Safe Bet. Explore people, process, and technology. Use one',303:'note per idea. A box can hold several ideas or none at all.'}[round(y)];w=398
   elif i==4 and k==3 and v in ('Need gone','Rule stays'):val=''
   elif i==8 and v.startswith('Date:'):val=''
   elif i==8 and v.startswith('Capacity and lever'):val=v.replace('Capacity and lever','Capacity and fit')
   elif i==8 and 'Starbucks' in v:val=v.replace('at Starbucks','at a chain café').replace('he mobile-orders','he orders ahead')
   elif i==10 and v.startswith('Worked example · Fictional'):val='Worked example · Service request'
   elif 'Fictional case' in v:val=v.replace(' (Fictional case.)','')
   elif 'Source names and rules are illustrative' in v:val='Link to the actual sources when you build your glossary.'
   elif re.match('(Fictional|Illustrative)',v):val='Worked example'+(' | '+v.split(' | ')[1] if ' | ' in v else '');xx=r.x1;align=1;w=200
   elif i==0 and 'problem, actors' in v:val='In prompts 1 to 5, name the case, the process, the problem, the people,'
   elif i==0 and 'and trigger.' in v:val='and what starts it. Use roles instead of individual names.'
   elif i==0 and 'key performance indicators' in v:val='one or two measures of success. Mark estimates and unknowns.';w=395
   elif i==0 and v.startswith('estimates and unknowns.'):val='Check that a business colleague can picture the scenario and a builder';w=395
   elif i==0 and v.startswith('scenario and a builder'):val='knows what to ask next.';w=395
   elif i==0 and 'The sketch' in v:val='Keep answers short. The brief gives people something to discuss. You still need to check whether AI fits the problem. Use it to'
   elif i==0 and 'expected value and' in v:val=v.replace('expected value and','expected value, and')
   elif i==9 and v.startswith('- '):val='• '+v[2:]
   else:
    if v in exact and (v not in ['Capacity','Stakeholder','Shift','Dimension','Dependencies','Disruption','Impact','Appetite'] or i==9):val=exact[v]
    if i==9 and k and v in ['Tech/Tooling','Culture/Mindset','Team Capacity','Appetite','Stakeholder','Shift','Capacity','Impact','Disruption','Dependencies']:
     w=78
     if x>440:xx=(r.x0+r.x1)/2;align=.5;w=77
    if v in ('How to use it','What is it?','Worth remembering','Who matters?','Use it as you like.'):w=220
    if i==0 and v in ('Primary actors','Trigger','1-2 KPIs to watch'):w=170
    if i==9 and v=='Goal / context':w=68
    for u in falls:val=re.sub(', '+u+' (and|or) ',r', '+u+r', \1 ',val)
    val=val.replace('process and technology.', 'process, and technology.').replace('appetite (are people willing?) or','appetite (are people willing?), or').replace('people, skills, tools or','people, skills, tools, or').replace('customers or colleagues or','customers, colleagues, or').replace('50% or more','50% or more')
    if i==1 and k==1 and size>15 and y>90:size=13.6
   if i==1 and k==2 and v.startswith('costs and return'):val=val.replace('costs and','costs, and')
   if i==9 and k==0 and v.startswith('deliver it and'):val=val.replace('it and','it, and')
   if i==9 and k==0 and v.startswith('a system integration and'):val=val.replace('integration and','integration, and')
   if i==12 and k==0 and x<30 and round(y) in [136,151,165]:
    val={136:'A process map shows the steps. Process Gate',151:'asks what has to happen before you can take',165:'the next one.'}[round(y)];w=287
   if i==1 and 'privacy, consent or' in val:val=val.replace('consent or','consent, or')
   if i==3 and k==0 and v.startswith('handoffs and workarounds'):val=v.replace('handoffs and','handoffs, and')
   if i==13 and k==0 and v.startswith('Choose which problems'):val=v.replace('evidence and','evidence, and')
   if i==15 and k==0 and v.startswith('rule or configure'):val=v.replace('rule or','rule, or')
   if i==8 and v=='Before & After':val='Before and after';w=152
   if i==0 and k and v in ['Business area / process','Primary actors','Trigger','Today: 3 key steps (as-is)','With AI: 3 key steps (to-be concept)']:xx=x+7
   if v in ('Green: Let’s go','Green: Do it now','them do?'):w=148
   if v=='Est. hrs/wk':w=55
   if i==9 and v=='Goal / context':val='Goal';w=48
   if i==2 and v.startswith("You don't need to diagnose"):val='Make it your own. Share what you know and flag what you don’t. You can leave questions open.'
   if i==12 and not k and round(y) in [543,556,568] and x<26:
    val={543:'A process can work exactly as designed and still ask too much of people. A business may need something without needing it at this gate.',556:'',568:'Make it your own. Add or remove gates to suit the process you want to explore.'}[round(y)];w=735
   if i==8:
    val=val.replace('Changes Hands','Changes hands').replace('hrs/week','hours a week').replace('est. 12','about 12').replace('est. $800/month','about $800 a month')
    if 'new additional hours' in val:val='Do people have time for this work? Does it fit their role?'
    if val=='fits this work?':val=''
    if 'hours a week' in val:w=216
   if i==4 and v=='Users meet a need that could be met':val='Customers or colleagues do work that';w=230
   if i==4 and k==3 and v=='internally.':val='the team could handle itself.';w=230
   if i==4 and k in (1,2) and v in ('Users do what could be done','internally.'):val=''
   if i==8 and k==0 and x<30 and round(y) in (135,149,164):
    val={135:'See the tasks, fixes, and upkeep a change may',149:'create, even when they are missing from the',164:'project plan.'}[round(y)];w=285
   if i==12 and k==0 and x<30 and round(y) in (433,445):
    val={433:'The burden that builds up when we keep adding to a',445:'process without rethinking it as a whole.'}[round(y)];w=283
   if i==0 and 'In prompts 8-10' in v:val='In prompts 8 to 10, name the data AI would need, the expected value, and';w=395
   if i==13 and not k and x>360 and round(y) in (345,361,377):
    val={345:'Which problem has strong evidence behind it? If solving it could',361:'also meet other needs, consider tagging it as your North Star.',377:'What would that help you achieve?'}[round(y)];w=394
   if i==4 and v.startswith('in a process where work slows'):val='in a process where work slows down, piles up, or';w=287
   if i==4 and v=='system or party.':val='system, or party.';w=109
   if i==6 and v=='Gaps, questions or':val='Gaps, questions, or';w=81
   if i==10 and v=='cut or fix.':val='cut, or fix.';w=180
   if i==11 and v=='Price, tax and':val='Price, tax, and';w=109
   if i==9 and v=='capacity and support.':val='capacity, and support.';w=196
   if i==9 and v.startswith('Goal) and a bold'):val=v.replace('Goal) and','Goal), and')
   if i==1 and v.endswith('how well it works'):val=v+','
   if i==0 and v.endswith('queue labels'):val=v+','
   if i==6 and v.endswith('exceptions, related terms'):val=v+','
   if i==11 and v.endswith('way to meet, change'):val=v+','
   for before,after in punctuation.get(i,[]):
    if before in val:val=val.replace(before,after)
   if i==9 and val.startswith('training, or support.'):w=729
   if i==8 and v=='resolve alerts and unsubscribes':val='resolve alerts, and handle opt-outs';w=205
   if i==4 and k in (1,2) and x<409 and 550<y<577:yy-=3
   if val==v and size==a['size'] and yy==y:continue
   if val and font[int(bold)].text_length(val,fontsize=size)>1.16*w:print('shrink',name,k,v[:40],val[:45],round(w))
   p.add_redact_annot((r.x0+.4,y-size*.43,r.x1-.4,y-size*.24),fill=False,cross_out=False)
   adds.append((xx,yy,val,size,bold,c,w,align))
  if not nsub and (k==0 or (k and i not in [3,13,15] and not(k==3 and i==4))):print('missing subtitle',name,k)
  p.apply_redactions(images=0,graphics=0)
  for arg in adds:put(*arg)
  if k and i in (3,13,15):
   box(20,44,411,117);box(24,50,402,105,white,line)
   put(34,66,'Problem hypothesis' if i!=15 else 'Validated problem statement',9.6,1)
   if k==2:put(34,87,{3:'New sales leads wait too long for a first response.',13:'Poor lead scoring causes low conversion.',15:'Leads go unanswered when nobody owns the handoff.'}[i],10.7,1,w=360)
   if i==3:
    rows(476,57,'Gather examples|of friction.',9.2);rows(593,57,'Group by type. Greater|impact goes closer|to the center.',9.2);rows(709,57,'Look for patterns.|Check what might|cause them.',9.2)
   if i!=15:ring(i==3,k==2)
  if i==14 and k:
   box(21,95,771,130);box(24,100,768,127,white,line);put(32,116,'Vision statement',9.5,1)
  if i==8 and k in [2,4]:decision(k==4)
  if i==4 and k in (1,2):
   for j,part in enumerate(['Customers or colleagues','do work that the team','could handle itself.']):
    put(155,560.3+j*7.5,part,7.65,False,muted,117)
  if i==4 and k==3:
   box(522,309,771,422)
   for z,y in enumerate([337,390]):
    box(585,y-13,704,y+13, col('f3f6f4') if not z else col('e2ebe4'),line)
    put(644,y+3,'Need has ended' if not z else 'Rule stays',10.6,1,muted if not z else sage,114,.5)
   p.draw_polyline([(644,351),(644,375)],color=terra,width=1.3);p.draw_polyline([(640,370),(644,375),(648,370)],color=terra,width=1.3)
  if i==1 and k==1:
   for sh in p.get_drawings():
    if sh.get('color') and sh['rect'].width>220 and sh['rect'].height>40:p.draw_rect(sh['rect'],color=col('a4b4a9'),width=.72)
  if i in (1,2,14) and k:box(18,12,174,34)

 d.subset_fonts();d.save(out/'canvas.pdf',garbage=4,deflate=True);d.close()
 d=fitz.open(out/'canvas.pdf')
 for k,p in enumerate(d):
  if p.rect.width>800:scale=2
  else:scale=3
  p.get_pixmap(matrix=fitz.Matrix(scale,scale)).save(out/pics[k])

from tempfile import mkdtemp
result=Path(mkdtemp(prefix='proof-sprint-review-'))
shutil.copytree('draft/tools',result/'tools')
print('Review the generated packs before copying them into the repository.',result)
