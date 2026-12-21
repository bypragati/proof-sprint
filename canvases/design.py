"""Shared Proof Sprint canvas drawing primitives. Dimensions use reference pixels."""
from pathlib import Path
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics as metrics
from reportlab.pdfbase.ttfonts import TTFont
import fitz, math
HERE=Path(__file__).resolve().parent
for face,name in [('R','400Regular'),('B','700Bold'),('I','400Regular_Italic')]:
    metrics.registerFont(TTFont(face,str(HERE/'fonts'/('Inter_'+name+'.ttf'))))
ink='#303432'; dark='#425D4E'; sage='#718577'; muted='#526258'; paper='#FFFFFF'
soft='#EDF2ED'; mid='#C8D8CA'; border='#A0B4A5'; faint='#D6DFD7'
rust='#B76A46'; peach='#FCF1EA'; rustink='#944E2F'
def length(s,size,f='R',track=0):
    return metrics.stringWidth(s,f,size)+max(0,len(s)-1)*track
def wrap(s,w,size,f='R'):
    lines=[]
    for part in s.split('\n'):
        a=''
        for word in part.split():
            b=(a+' '+word).strip()
            if a and length(b,size,f)>w: lines.append(a);a=word
            else: a=b
        lines.append(a)
    return lines
class Board:
    def __init__(self,path,width,height,name):
        self.w,self.h=width,height
        self.path=path
        self.c=c=Canvas(str(path),pagesize=(width*.75,height*.75),invariant=1,initialFontName='R')
        c.setAuthor('Pragati Sinha | Proof Sprint'); c.setTitle(name);c.scale(.75,.75)
        c.setLineCap(1);c.setLineJoin(1)
        self.rect(0,0,width,height,paper)
    def text(self,x,y,s,size=17,f='R',color=ink,align='left',track=0):
        assert size>=12 and '—' not in s,s
        wid=length(s,size,f,track)
        x-=wid*{'left':0,'center':.5,'right':1}[align]
        assert x>=0 and x+wid<=self.w+.1 and 0<=y<=self.h-size,(s,x,y,wid)
        c=self.c;c.setFillColor(HexColor(color));o=c.beginText(x,self.h-y-size*.79)
        o.setFont(f,size);o.setCharSpace(track);o.textOut(s);o.setCharSpace(0);c.drawText(o)
    def para(self,x,y,s,w,size=17,lead=24,f='R',color=ink):
        for l in wrap(s,w,size,f):
            assert length(l,size,f)<=w+.5,l
            self.text(x,y,l,size,f,color);y+=lead
        return y
    def line(self,x,y,x2,y2,color=border,t=1.3):
        c=self.c;c.setLineWidth(t);c.setStrokeColor(HexColor(color));c.line(x,self.h-y,x2,self.h-y2)
    def style(self,fill,edge,t):
        c=self.c;c.setLineWidth(t)
        if fill:c.setFillColor(HexColor(fill))
        if edge:c.setStrokeColor(HexColor(edge))
        return dict(fill=int(bool(fill)),stroke=int(bool(edge)))
    def rect(self,x,y,w,h,fill=None,r=0,edge=None,t=1):
        self.c.roundRect(x,self.h-y-h,w,h,r,**self.style(fill,edge,t))
    def dot(self,x,y,r,fill=None,edge=None,t=1.2):
        self.c.circle(x,self.h-y,r,**self.style(fill,edge,t))
    def num(self,x,y,n,r=16,fill=dark,size=16):
        self.dot(x,y,r,fill);self.text(x,y-size*.48,str(n),size,'B',paper,'center')
    def cap(self,x,y,s,color=dark,align='left',size=14):
        self.text(x,y,s.upper(),size,'B',color,align,1.55)
    def intro(self,title,question,version=''):
        self.cap(48,48,'Proof Sprint')
        if version:
            self.line(202,48,202,61,border,1.3);self.cap(217,48,version,muted,size=12.7)
        self.text(46,86,title,44,'B')
        return self.para(48,151,question,350,21,29)
    def box(self,x,y,w,heading,body,accent=False,size=17,lead=24):
        h=wrap(body,w-42,size)
        self.rect(x,y,w,65+len(h)*lead,peach if accent else soft,13)
        self.cap(x+21,y+20,heading,rustink if accent else dark)
        self.para(x+21,y+49,body,w-42,size,lead)
        return y+65+len(h)*lead
    def step(self,x,y,n,title,body,w=322):
        self.num(x-sep+16,y+10,n);self.text(x,y,title,20,'B')
        return self.para(x,y+34,body,w,17,24)
    def field(self,x,y,w,label,answer=''):
        self.rect(x,y,w,96,paper,13,sage,1.6)
        self.cap(x+22,y+18,label)
        if answer:
            assert length(answer,20,'B')<=w-44
            self.text(x+22,y+50,answer,20,'B')
        else:self.line(x+22,y+73,x+w-22,y+73,border,1)
    def reading_key(self,x,heading='What it means'):
        self.cap(x,48,heading)
    def finish(self,name,kind):
        a=self.h-57
        self.line(48,a,self.w-48,a,faint,1.2)
        prefix='Proof Sprint by Pragati Sinha | Free to use | '
        url='proofsprint.com'
        self.text(48,a+19,prefix+url,13,'R',muted)
        start=48+length(prefix,13)
        self.c.linkURL('https://proofsprint.com/',(start,self.h-a-36,start+length(url,13),self.h-a-15),relative=1,thickness=0)
        self.text(self.w-48,a+19,name+'   /   '+kind,13,'B',muted,'right')
        self.c.showPage();self.c.save()
        with fitz.open(self.path) as doc:
            pix=doc[0].get_pixmap(matrix=fitz.Matrix(8/3,8/3),alpha=False)
            assert (pix.width,pix.height)==(self.w*2,self.h*2)
            pix.set_dpi(192,192);pix.save(self.path.with_suffix('.png'))
sep=47
def export(name,versions,draw,w,h):
    folder=HERE.parent/name.replace(' ','-');folder.mkdir(exist_ok=True)
    pack=fitz.open()
    for i,kind in enumerate(versions):
        path=folder/(name.replace(' ','-')+'-'+kind.replace(' ','-')+'.pdf')
        b=Board(path,w,h,name+' | '+kind);draw(b,i);b.finish(name,kind)
        with fitz.open(path) as d: pack.insert_pdf(d)
    pack.set_toc([[1,s,i+1] for i,s in enumerate(versions)])
    pack.set_metadata({'title':name,'author':'Pragati Sinha | Proof Sprint'})
    pack.save(folder/(name.replace(' ','-')+'.pdf'),garbage=4,deflate=True)
