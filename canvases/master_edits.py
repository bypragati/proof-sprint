"""Targeted wording corrections to the pinned legacy masters. Keep original vector geometry."""
import fitz
from pathlib import Path
HERE=Path(__file__).resolve().parent
def edit_master(p,slug,file):
    # Each replacement references the exact vector-master text. Retain its original baseline, weight, and color.
    rules=[]
    def one(old,new,x=None,y=None,dy=0): rules.append((old,new,x,y,dy))
    if slug=='ai-pilot':
        if file=='canvas':
            one('Current workflow & performance · Existing AI & automation · Data systems · Skills & appetite','Current workflow & performance · Existing AI & automation · Data systems · Skills & openness to AI')
        one('Next wave of value','Expansion')
        if file=='detailed':
            one('What is ready to expand, and where can we','What is ready to expand, and where would it')
            one('extend without overreach?','be risky to go further?')
            one('How will we measure lasting impact, ongoing','How will we measure whether the gains hold up')
            one('costs, and return on investment?','over time and are worth the ongoing cost?')
    if slug=='ai-feedback':
        one('Who was actually affected?','Who was affected, or could be?')
        one('Notice and describe. Leave the diagnosis to the reviewer.','Notice and describe. Leave the diagnosis to the team behind the AI tool.')
    if slug=='bottleneck-analysis' and file!='reference':
        # Open the gap between the two rows of cause prompts. The wording does not change.
        for s in [s for b in p.get_text('dict')['blocks'] if 'lines' in b for l in b['lines'] for s in l['spans']]:
            x,y=s['origin']
            if 520<y<544:one(s['text'],s['text'],x,y,-1.5)
            elif x<400 and 551<y<577:one(s['text'],s['text'],x,y,.6 if s['size']<8 else 1.5)
    if slug=='joining-notes' and file=='example':
        one('Reduce time to setup; clear the backlog of','Reduce setup time; clear the backlog of')
        one('30: learn flow. 90: reduce delays. 180: make','30: learn how setup works. 90: reduce delays.')
        one('setup more predictable.','180: make setup more predictable.')
    if slug=='joining-notes':
        one('Who should I invest time with in the first two weeks?','Who should I meet in the first two weeks?')
        one('Quick wins','Early progress')
        one('What can I accomplish in the first 30 days to build','What could I accomplish in my first 30 days')
        one('credibility?','that would help the team?')
        one('Critical knowledge','Before I change anything')
        one('What do I need to understand before making any','What do I need to understand first?')
        one('significant moves?','')
    if slug=='invisible-work' and file=='example-2':
        one('Changes hands','Multiplies',645,194.5)
    if slug=='change-radar':
        one('Higher = more stretch, including less capacity or support.','Higher scores mean more stretch.')
        one('Are key stakeholders fully supportive, hesitant, or resistant to','Who would actively support the change, and where would')
        one('this idea?','support be missing?')
    if slug=='process-gate':
        one(' Make preferences optional.',' Stop requiring what is only nice to have.')
    if not rules:return
    spans=[s for b in p.get_text('dict')['blocks'] if 'lines' in b for l in b['lines'] for s in l['spans']]
    copies=[]
    for old,new,x,y,dy in rules:
        matches=[s for s in spans if s['text']==old and (x is None or abs(s['origin'][0]-x)<1) and (y is None or abs(s['origin'][1]-y)<1)]
        assert len(matches)==1,(slug,file,old,len(matches))
        s=matches[0]
        # Word boxes for adjacent lines may touch by fractions of a point. A narrow
        # horizontal band crossing the glyphs removes only the intended line.
        a,b,c,d=s['bbox']; baseline=s['origin'][1]
        rect=fitz.Rect(a+.01,baseline-s['size']*.65,c-.01,baseline-.2)
        p.add_redact_annot(rect,fill=False)
        copies.append((s,new,dy))
    p.apply_redactions(images=0,graphics=0)
    for s,new,dy in copies:
        if not new:continue
        color=0xB76A46 if slug=='invisible-work' and file=='example-2' and new=='Multiplies' else s['color']
        rgb=tuple(((color>>shift)&255)/255 for shift in (16,8,0))
        bold='Bold' in s['font']
        ff=str(HERE/'fonts'/('Inter_700Bold.ttf' if bold else 'Inter_400Regular.ttf'))
        p.insert_text((s['origin'][0],s['origin'][1]+dy),new,fontname='InterRound2Bold' if bold else 'InterRound2Regular',fontfile=ff,fontsize=s['size'],color=rgb)
