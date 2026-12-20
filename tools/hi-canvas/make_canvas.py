from pathlib import Path
import os
import json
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

DATA=json.loads((ROOT/'canvas-data.json').read_text())
IS_HI=DATA['title']=='Hi Canvas'
def guide(c):
    line(c,24,18,41,18,SAGE,1.8);text(c,24,31,'TOOLS FOR THINKING',8.7,True,SAGE)
    text(c,24,56,DATA['title'],25,True);text(c,24,73,DATA['subtitle'],11,False,MUTED)
    line(c,24,89,768,89,SAGE,.8);line(c,316,109,316,487,LINE,.6)
    y=116
    for t,b in DATA['guide']:
        text(c,24,y,t,15,True);y=block(c,24,y+19,b,273,11,14.4)+13
    assert y<491,y
    text(c,338,116,'A way to work through it',16,True);y=144
    for n,(t,b) in enumerate(DATA['steps'],1):
        text(c,338,y,f'{n:02d}',11,True,SAGE);text(c,368,y,t,14,True);y=block(c,368,y+19,b,400,10.9,14.1)+12
    y=block(c,368,y+4,'Use short notes on the canvas. Add links or more detail in a shared document if you need more room.',400,10.3,13.2)
    assert y<491,y
    line(c,24,505,768,505,SAGE,.8)
    text(c,24,525,DATA['remember_title'],14,True)
    assert block(c,24,543,DATA['remember'],744,10.7,13.2)<578
    text(c,24,575,'Make it your own.',9.8,True)
    text(c,24+pdfmetrics.stringWidth('Make it your own.  ','InterBold',9.8),575,'Use the prompts to learn what matters in this role. Revisit the canvas as you learn.',9.8,color=MUTED)
    footer(c,'Guide | 1 of 3');c.showPage()

def measure(s,w,size,leading,bold=False):
    return len(wrap(s,w,size,bold))*leading

def draw_table(c,x,y,w,h,f,example):
    text(c,x,y+11,f['label'],9.7,True)
    yy=y+15; hh=12.5; rh=(h-15-hh-2)/f['rows']
    assert rh>=11.0,(f['label'],h,rh)
    cw=w*.46
    rect(c,x,yy,w,hh,PALE,LINE,.55)
    line(c,x+cw,yy,x+cw,yy+hh,LINE,.55)
    for i,t in enumerate(f['headers']):
        xx=x+4 if i==0 else x+cw+4
        assert width(t,8.6,True)<(cw if i==0 else w-cw)-8,(t,w)
        text(c,xx,yy+9,t,8.6,True,MUTED)
    yy+=hh
    for j in range(f['rows']):
        rect(c,x,yy,w,rh,WHITE,LINE,.55)
        line(c,x+cw,yy,x+cw,yy+rh,LINE,.55)
        if example:
            for i,t in enumerate(f['answers'][j]):
                xx=x+4 if i==0 else x+cw+4
                ww=(cw if i==0 else w-cw)-8
                ls=wrap(t,ww,8.8)
                assert len(ls)*10<=rh+0.1,(f['label'],t,rh)
                for k,l in enumerate(ls):text(c,xx,yy+9.1+10*k,l,8.8,False,INK)
        yy+=rh

def draw_field(c,x,y,w,h,f,example):
    text(c,x,y+10,f['label'],9.9,True)
    py=block(c,x,y+22,f['prompt'],w,8.9,10.6,False,MUTED)
    if example:
        py=block(c,x,py+2,f['answer'],w,9.6,11.2,False,INK)
        assert py-10.8<=y+h-2,(f['label'],py,y+h)
    # Short prompts with open space for notes, no mandatory form lines.

def panel(c,x,y,w,h,s,example):
    rect(c,x,y,w,h,WHITE,LINE,.75)
    # clear section boundary, minimal labels
    rect(c,x,y,w,3,SAGE,SAGE,.1)
    xx=x+8; ww=w-16
    yy=block(c,xx,y+17,s['title'],ww,12.1,13.8,True,INK)
    yy+=4 # Original section descriptions retained in data; headings and prompts carry the meaning.
    h_avail=y+h-5-yy
    fs=s['fields']
    # Allocate space for input according to the question and table rows.
    minima=[]
    for f in fs:
        if 'headers' in f:
            n=f['rows']; row_min=12.0
            for ar in f['answers']:
                for i,val in enumerate(ar):
                    aw=ww*(.46 if i==0 else .54)-8
                    row_min=max(row_min,10*len(wrap(val,aw,8.8))+1.5)
            minima.append(15+12.5+2+row_min*n)
        else:
            ls=len(wrap(f['prompt'],ww,8.9))
            ans=len(wrap(f['answer'],ww,9.6))
            minima.append(22+10.6*ls+2+11.2*ans-8)
    gaps=4*(len(fs)-1); rem=h_avail-gaps-sum(minima)
    assert rem>=-0.1,(s['title'],h_avail,fs,rem)
    # Give each question equal extra writing space above its minimum;
    # prioritize table cells when the panel contains only tables.
    for j,f in enumerate(fs):
        hh=minima[j]+rem/len(fs)
        (draw_table if 'headers' in f else draw_field)(c,xx,yy,ww,hh,f,example)
        yy+=hh
        if j<len(fs)-1:
            if not ('headers' in f and 'headers' in fs[j+1]):line(c,xx,yy+1,xx+ww,yy+1,LINE,.5)
            yy+=4
    assert yy<=y+h-4.9,(s['title'],yy,y+h)
def first_month(c,x,y,w,h,example):
    rect(c,x,y,w,h,WHITE,LINE,.75);rect(c,x,y,w,3,SAGE,SAGE,.1)
    text(c,x+8,y+17,'My first 30 days',12.1,True)
    text(c,x+8,y+31,'Choose a few concrete actions.',8.9,False,MUTED)
    yy=y+39; ph=(h-67)*.62/4
    for i in range(4):
        rect(c,x+9,yy+1,8,8,WHITE,SAGE,.7)
        if example:
            py=block(c,x+23,yy+8,DATA['plan'][i],w-31,9.5,11.2,False,INK)
            assert py-11<=yy+ph-1,(i,py,ph)
        line(c,x+23,yy+ph-1,x+w-8,yy+ph-1,LINE,.5)
        yy+=ph
    line(c,x+8,yy+7,x+w-8,yy+7,LINE,.6)
    text(c,x+8,yy+22,'My notes',11.1,True)
    if example: assert block(c,x+8,yy+36,DATA['notes'],w-16,9.6,11.2,False,INK)-11.2<y+h-5
def tool(c,example=False):
    text(c,24,34,DATA['title'],23,True);text(c,24,51,DATA['subtitle'],10.7,False,MUTED)
    for i,t in enumerate(DATA['instructions'],1):
        assert width(f'{i}. {t}',9.6,True)<240
        text(c,528,23+13*(i-1),f'{i}. {t}',9.6,True,INK)
    if example:text(c,768,62,'Illustrative example',8.3,False,TERR,'right')
    line(c,24,69,768,69,SAGE,.8)
    text(c,24,85,'Team / role / project',9.8,True)
    if example:text(c,140,85,DATA['role'],10.1)
    else:line(c,140,88,768,88,LINE,.7)
    # Six original areas, arranged for writing in two rows.
    xs=[24,275,526]; w=242; top=96
    # Both canvases use the same column and row alignment; Bye reserves a footer strip for reflection.
    top_h=236; bottom=339; bottom_h=235 if IS_HI else 196
    for i,s in enumerate(DATA['sections']):
        x=xs[i%3]
        y=top if i<3 else bottom; h=top_h if i<3 else bottom_h
        panel(c,x,y,w,h,s,example)
    if IS_HI:first_month(c,xs[2],bottom,w,bottom_h,example)
    else:
        y=542;h=32
        rect(c,24,y,744,h,WHITE,LINE,.75)
        text(c,32,y+13,'Final reflection',10.3,True)
        text(c,121,y+13,DATA['final_prompt'],9.2,False,MUTED)
        if example:
            assert width(DATA['final_answer'],9.4)<727
            text(c,32,y+25,DATA['final_answer'],9.4,False,INK)
    footer(c,'Worked example | 3 of 3' if example else 'Canvas | 2 of 3');c.showPage()

if __name__=='__main__':
    c=canvas.Canvas(str(ROOT/'canvas.pdf'),pagesize=(W,H))
    c.setTitle(DATA['title']+' Guide and Tool');c.setAuthor('Pragati Sinha | Proof Sprint')
    guide(c);tool(c);tool(c,True);c.save()
    with fitz.open(ROOT/'canvas.pdf') as d:
        for i,name in enumerate(['guide.png','canvas.png','example.png']):
            d[i].get_pixmap(matrix=fitz.Matrix(3.2,3.2),alpha=False).save(ROOT/name)
            d[i].get_pixmap(matrix=fitz.Matrix(1.4,1.4),alpha=False).save('/tmp/'+ROOT.name+'-'+str(i)+'.png')
