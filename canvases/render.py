"""Export all print and whiteboard boards from the approved vector masters and side panels."""
from design import *
from content import panels
from master_edits import edit_master
import os,sys,subprocess,json,re,shutil,hashlib
from tempfile import TemporaryDirectory
ROOT=HERE.parent
# Tools with a blank board and a worked example, each drawn by the module of the same name.
PAIRS=('proof-bar','mvp-funnel','stakeholder-personas','capability-compass')
# The fixed revision keeps the original fill-in fields, labels, and diagrams editable as PDF vectors.
SOURCE='a6b5590e484f54a37916c328195b694fd06395b4'
# The masters come from a revision that predates the current folder names.
FORMER={'ai-use-case':'10-line-use-case','ai-pilot':'ai-pilot-canvas','ai-feedback':'ai-safety-card','bottleneck-analysis':'behind-the-bottleneck','handover-notes':'bye-canvas','context-glossary':'glossary-on-steroids','joining-notes':'hi-canvas','invisible-work':'invisible-work-canvas','change-radar':'pivot-radar','process-audit':'process-audit-canvas','condition-map':'process-design-explorer','solution-map':'solution-field-map'}
def master(slug):
    slug=FORMER.get(slug,slug)
    if os.getenv('CANVAS_BASE'):
        return fitz.open(Path(os.environ['CANVAS_BASE'])/(slug+'.pdf'))
    data=subprocess.check_output(['git','show',SOURCE+':tools/'+slug+'/canvas.pdf'],cwd=ROOT)
    return fitz.open(stream=data,filetype='pdf')
def boards(slug):
    if slug=='sprint-mirror':return [('canvas','Blank')]
    if slug in ['ai-pilot','scope-check','ai-fit','recovery-check']:return [('canvas','Lean'),('detailed','Detailed')]
    if slug=='ai-feedback':return [('canvas','Card')]
    if slug=='invisible-work':return [('canvas','Blank · 1 of 2'),('canvas-part-2','Blank · 2 of 2'),('example-1','Worked example · 1 of 2'),('example-2','Worked example · 2 of 2')]
    if slug=='context-glossary':return [('canvas','Blank'),('example-1','Worked example · 1 of 2'),('example-2','Worked example · 2 of 2')]
    if slug=='process-gate':return [('canvas','Blank'),('example-map','Worked example · Map'),('example-rethink','Worked example · Rethink')]
    return [('canvas','Blank'),('example','Worked example')]+([('reference','Visual reference')] if slug=='bottleneck-analysis' else [])
def intro(b,name,question,kind):
    label=kind.split(' · ')[0] if kind!='Blank' else ''
    b.cap(48,48,'Proof Sprint')
    if label:
        b.line(202,48,202,61,border,1.3);b.cap(217,48,label,muted,size=12.6)
    y=b.para(46,86,name,366,44,49,'B')
    return b.para(48,y+15,question,346,21,29)
def sides(b,slug,file,kind,title,question):
    definition,steps,key,close,cases=panels[slug]
    offset=1
    if slug=='invisible-work' and file in ('canvas-part-2','example-2'):
        offset=4
        definition=('The hidden load','Bring the tasks from part 1 here. Ask who will do them and what will give way.')
        steps=[('List the extra work','For each step, compare who does the work now with who would do it next. Include any new tasks.'),('Estimate the hours','Add up the extra hours per week. Which steps go away? Check who has room for what remains.'),('Weigh the change','Do people have time? Have they agreed to do the work? Would it solve the problem?')]
        key=[('Disappears','A step goes away. Check that nobody still has to do it elsewhere.'),('Changes hands','The task stays. Someone else takes it on.'),('Multiplies','A task takes more effort or creates extra work. Include new tasks.'),('Decision','Weigh capacity, ownership, and fit together. What would a small trial tell you?')]
        close=('Make the call','Go ahead, pilot, or stop and rethink. The checks guide your judgment.')
    if file.startswith('example'):
        case=cases[1 if file in ('example-2','example-rethink') else 0]
        definition=case[:2];close=case[2:]
    if file=='reference':
        definition=('Process debt','The burden that builds when we keep adding to a process without rethinking it as a whole.')
        steps=[('Pick one demand','Start with a check, task, or wait that might add to the delay.'),('Compare the patterns','Which of these six patterns could explain the hold-up? More than one might fit.'),('Check the effect','What would change if the demand moved or went away? Ask the people doing the work.')]
        key=[('How much?','Look for tasks that pile up or serve the same purpose.'),('When and for whom?','A demand may come too soon or apply to too many cases.'),('Who bears the cost?','Does the team pass work to someone else?'),('What changed?','Does the reason for the original rule still hold?')]
        close=('Back to the canvas','Use the middle column to record what you learn. Check for other causes, too.')
    y=intro(b,title,question,kind)
    y=b.box(48,y+32,345,*definition,slug=='ai-feedback')
    nlines=sum(len(wrap(body,298,17)) for h,body in steps)
    gap=min(57,(b.h-92-y-102-24*nlines)/3)
    assert gap>=12,(slug,kind,gap)
    for j,(name,body) in enumerate(steps):
        assert length(name,20,'B')<=307,(slug,name)
        y=b.step(95,y+gap,j+offset,name,body,298)
    x=b.w-393
    heading='What it means' if slug in ('condition-map','process-gate','change-radar') or (slug=='invisible-work' and offset==4) else 'What to look for' if slug in ('bottleneck-analysis','process-audit','invisible-work') else 'Questions to ask'
    b.reading_key(x,heading)
    y=108
    for n,(name,body) in enumerate(key):
        b.line(x,y+9,x+18,y+9,sage,3)
        b.text(x+31,y,name,19,'B')
        y=b.para(x+31,y+33,body,314,17,24)+min(45,b.h*.036)
    assert length(close[0].upper(),14,'B',1.55)<310,close
    end=b.box(x,y+7,345,*close,True)
    assert end<=b.h-76,(slug,kind,end)
def central(p,slug,file):
    edit_master(p,slug,file)
    y={'ai-use-case':71,'ai-pilot':83,'ai-feedback':92,'bottleneck-analysis':66,'handover-notes':71,'context-glossary':71,'joining-notes':71,'invisible-work':71,'change-radar':71,'process-audit':115,'condition-map':80,'process-gate':125}[slug]
    if file=='reference':y=73
    audit=slug=='process-audit'
    r=fitz.Rect(29,y,1699,1265) if audit else fitz.Rect(21,y,771,581)
    # Remove the old guide headings and footer from the text layer, not just the preview.
    for region in [fitz.Rect(0,0,p.rect.width,y-.1),fitz.Rect(0,r.y1+.3,p.rect.width,p.rect.height)]:
        p.add_redact_annot(region,fill=False)
    if slug=='bottleneck-analysis' and file=='example':
        for match in p.search_for('Worked example'):
            if match.y0<90:p.add_redact_annot(match,fill=False)
    if slug=='invisible-work' and file in ('canvas-part-2','example-2'):
        p.add_redact_annot(fitz.Rect(115,295,377,301),fill=False)
    p.apply_redactions(images=0,graphics=0)
    if slug=='invisible-work' and file in ('canvas-part-2','example-2'):
        p.insert_text((117,302),'Disappears | Changes hands | Multiplies (includes new work)',fontname='InterText',fontfile=str(HERE/'fonts'/'Inter_400Regular.ttf'),fontsize=9.1,color=(.32,.38,.34))
    return r
def layout(slug,name,q,outdir):
    standard=(2116,1000)
    audit=slug=='process-audit'
    if slug=='requirements-compass':w,h=1736,1000
    elif slug=='solution-map':w,h=1940,1010
    elif audit:w,h=2752,1460
    else:w,h=standard
    doc=None if slug in ('requirements-compass','solution-map') else master(slug)
    pack=fitz.open()
    if doc is not None:assert len(doc)==len(boards(slug))+1
    for idx,(file,kind) in enumerate(boards(slug)):
        with TemporaryDirectory() as temp:
            path=Path(temp)/'board.pdf'
            b=Board(path,w,h,name+' | '+kind)
            if slug in ['requirements-compass','solution-map']:
                from spatial import spatial
                spatial(b,slug,name,q,idx)
            else:
                sides(b,slug,file,kind,name,q)
                if slug=='process-gate':b.field(438,45,w-876,'Process','Equipment request' if idx else '')
                if file=='reference':b.text(w/2,77,'Six ways process debt builds up',33,'B',ink,'center')
            b.finish(name,kind)
            page=fitz.open(path)
            if slug not in ['requirements-compass','solution-map']:
                p=doc[idx+1];r=central(p,slug,file)
                top=150 if slug=='process-gate' else (116 if file=='reference' else 44)
                dest=fitz.Rect(433,top,w-433,h-83)
                rat=min(dest.width/r.width,dest.height/r.height)
                dest.y1=dest.y0+r.height*rat
                page[0].show_pdf_page(dest*fitz.Matrix(.75,.75),doc,idx+1,clip=r)
            pack.insert_pdf(page)
    if slug=="invisible-work":pack.subset_fonts()
    pack.set_toc([[1,kind,i+1] for i,(_,kind) in enumerate(boards(slug))])
    pack.set_metadata({'title':name,'author':'Pragati Sinha | Proof Sprint'})
    pack.save(outdir/'canvas.pdf',garbage=4,deflate=True)
def render(slug):
    folder=ROOT/'tools'/slug
    lines=(folder/'README.md').read_text().splitlines()
    name,q=lines[0][2:],lines[2].strip('*')
    if slug=='sprint-mirror':
        from sprint_mirror import draw
        b=Board(folder/'canvas.pdf',1660,940,name)
        draw(b,name,q)
        b.finish(name,'Blank')
    elif slug in ('behavior-lens','scope-check','evidence-box','ai-fit','adoption-heatmap','adoption-funnel',*PAIRS,'recovery-check'):
        with TemporaryDirectory() as tmp:
            import design,behavior_lens,scope_check,evidence_box,evidence_box_ai,adoption_heatmap,adoption_funnel,importlib
            save=design.HERE
            design.HERE=Path(tmp)/'source'
            if slug=='behavior-lens':design.export(name,['Blank','Worked Example'],behavior_lens.draw,1660,940)
            elif slug=='evidence-box':design.export(name,['Blank','Worked example'],lambda b,i:evidence_box.draw(b,i,name,q),evidence_box.W,evidence_box.H)
            elif slug=='ai-fit':design.export(name,['Lean','Detailed'],lambda b,i:evidence_box_ai.draw(b,i,name,q),evidence_box_ai.W,evidence_box_ai.H)
            elif slug=='adoption-heatmap':design.export(name,['Blank','Worked example'],lambda b,i:adoption_heatmap.draw(b,i,name,q),adoption_heatmap.W,adoption_heatmap.H)
            elif slug=='adoption-funnel':design.export(name,['Blank','Worked example'],lambda b,i:adoption_funnel.draw(b,i,name,q),adoption_funnel.W,adoption_funnel.H)
            elif slug in PAIRS or slug=='recovery-check':
                mod=importlib.import_module(slug.replace('-','_'))
                design.export(name,[k for _,k in boards(slug)],lambda b,i:mod.draw(b,i,name,q),mod.W,mod.H)
            else:design.export(name,['Lean','Detailed'],scope_check.draw,2280,1240)
            design.HERE=save
            shutil.copyfile(Path(tmp)/name.replace(' ','-')/(name.replace(' ','-')+'.pdf'),folder/'canvas.pdf')
    else:layout(slug,name,q,folder)
    with fitz.open(folder/'canvas.pdf') as pdf:
        for n,(file,kind) in enumerate(boards(slug)):
            p=pdf[n]; s=p.get_text()
            assert 'Proof Sprint by Pragati Sinha | Free to use | proofsprint.com' in s and any(h in s for h in ('WHAT IT MEANS','QUESTIONS TO ASK','WHAT TO LOOK FOR')) and 'not for resale' not in s,(slug,kind,s[-100:])
            assert any(l.get('uri')=='https://proofsprint.com/' for l in p.get_links()),(slug,kind,'footer link missing')
            if len(pdf)>1:
                with fitz.open() as sheet:
                    sheet.insert_pdf(pdf,from_page=n,to_page=n)
                    sheet.set_metadata({'title':name+' | '+kind,'author':'Pragati Sinha | Proof Sprint'})
                    sheet.save(folder/(file+'-sheet.pdf'),garbage=4,deflate=True)
            pix=p.get_pixmap(matrix=fitz.Matrix(8/3,8/3))
            pix.set_dpi(192,192);pix.save(folder/(file+'.png'))
    print(name,flush=True)
if __name__=='__main__':
    for slug in sys.argv[1:] or sorted(d.name for d in (ROOT/'tools').iterdir() if d.is_dir()):
        render(slug)
