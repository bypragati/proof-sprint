"""Side rails shared by the newer boards: what it is and how to use it on the left, what it means on the right."""
from design import *
def left(b,i,title,question,box,steps,using=None,gap=44):
    b.cap(48,48,'Proof Sprint')
    if i:b.line(202,48,202,61,border,1.3);b.cap(217,48,'Worked example',muted,size=12.6)
    y=b.para(46,86,title,366,44,49,'B')
    y=b.para(48,y+15,question,345,21,29)
    y=b.box(48,y+30,345,*box)
    for n,(t,body) in enumerate(steps,1):y=b.step(95,y+gap,n,t,body,298)
    if using:
        b.line(48,y+38,393,y+38,faint);b.cap(48,y+66,'Using this board')
        y=b.para(48,y+97,using,343,17,25)
    assert y<b.h-68,('left rail',y,b.h-68)
    return y
def right(b,heading,items,close=None,gap=36):
    x=b.w-393;b.reading_key(x,heading);y=100
    for name,body in items:
        b.line(x,y+9,x+18,y+9,sage,3);b.text(x+31,y,name,19,'B')
        y=b.para(x+31,y+33,body,314,17,24)+gap
    if close:y=b.box(x,y+6,345,*close,True)
    assert y<b.h-68,('right rail',y,b.h-68)
    return y
