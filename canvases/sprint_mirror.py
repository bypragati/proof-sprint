"""Sprint Mirror. Diagram coordinates for each scene are in a 100 x 68 unit frame."""
from design import ink, paper, dark, sage, soft, mid, border, faint, muted, rust, rustink, peach, length
from reportlab.lib.colors import HexColor


def scene(b,i,x,y,scale=1):
    c=b.c
    c.saveState()
    c.translate(x-50*scale,b.h-y)
    c.scale(scale,-scale)
    def line(*pts,col=ink,t=2,fill=None):
        p=c.beginPath()
        p.moveTo(*pts[:2])
        for j in range(2,len(pts),2):p.lineTo(*pts[j:j+2])
        if fill:p.close()
        c.drawPath(p,**b.style(fill,col,t))
    def dot(x,y,r=3,f=ink,edge=None):
        c.circle(x,y,r,**b.style(f,edge,1.8))
    def box(x,y,w,h,f=soft,edge=dark,r=1):
        c.roundRect(x,y,w,h,r,**b.style(f,edge,1.9))
    def person(x,y,arms,legs,lean=0,size=1,color=ink):
        c.saveState()
        c.translate(x,y); c.scale(size,size)
        dot(0,0,5.4,color)
        line(0,10,lean,26,t=8,col=color)
        for arm in arms: line(0,10,*arm,t=4.3,col=color)
        for leg in legs: line(lean,25,*leg,t=5.4,col=color)
        c.restoreState()
    def briefcase(x,y):
        box(x+5,y-3,6,4,paper,dark)
        box(x,y,16,11,sage,dark,2)
        line(x+1,y+5,x+15,y+5,col=paper,t=1.2)
    def fire(x,y,s=1):
        c.saveState(); c.translate(x,y);c.scale(s,s)
        p=c.beginPath();p.moveTo(0,0)
        p.curveTo(-22,-2,-10,-17,-12,-22)
        p.curveTo(-9,-21,-6,-17,-6,-14)
        p.curveTo(1,-24,-5,-28,-1,-36)
        p.curveTo(13,-25,6,-17,10,-16)
        p.lineTo(14,-23);p.curveTo(21,-11,15,0,0,0)
        c.drawPath(p,**b.style(rust,None,1))
        line(-5,-1,-6,-9,-2,-6,1,-18,6,-6,4,-1,fill=peach,col=None)
        c.restoreState()
    def sign(x,y,d):
        line(x-12*d,y,x+12*d,y,x+17*d,y+4,x+12*d,y+8,x-12*d,y+8,col=dark,fill=mid)
    def wall(x):
        box(x,5,24,58,soft,sage,0)
        for j in range(6):
            y=5+9.6*j
            line(x,y,x+24,y,col=sage,t=1.3)
            for xx in ([7,19] if j%2 else [12]):line(x+xx,y,x+xx,y+9.6,col=sage,t=1.1)
    def climb(x,y):
        person(x,y,[(8,9,15,-3),(3,14,11,10)],[(7,25,9,34),(-4,35,-10,42)],-4,.76)
    if i in (18,19,20):
        # One traveler on the same journey: forward progress, waiting, and returning.
        line(5,61,95,61,col=sage,t=2.5)
        if i==18:
            person(31,16,[(-11,17,-7,25),(9,19,16,19)],[(-6,37,-13,46),(7,32,14,45)],-2,.94)
            briefcase(45,34)
            line(62,25,89,25,col=sage,t=3)
            line(82,18,89,25,82,32,col=sage,t=3)
        elif i==19:
            person(18,24,[(-6,14,-6,23),(8,15,15,17)],[(-5,37,-10,44),(4,35,8,44)],0,.78)
            briefcase(28,37)
            person(54,24,[(-7,14,-7,23),(7,14,7,23)],[(-5,44),(5,44)],0,.78, dark)
            box(76,39,15,22,mid,dark,2)
            line(77,40,90,40,col=dark,t=2)
            dot(57,10,9,paper,sage)
            line(57,4,57,10,62,14,col=dark,t=1.7)
            line(68,51,75,51,col=rust,t=2.5)
        else:
            # A barrier forces the traveler to return along the same path.
            person(48,21,[(-9,18,-15,18),(9,14,9,22)],[(-7,34,-14,43),(5,33,11,44)],-3,.84)
            briefcase(18,37)
            line(71,43,94,43,col=dark,t=3)
            line(74,43,74,60,col=dark,t=2.5);line(91,43,91,60,col=dark,t=2.5)
            line(73,44,80,36,87,44,94,36,col=rust,t=2.6)
            p=c.beginPath();p.moveTo(84,28);p.curveTo(84,8,60,4,38,9);p.lineTo(19,9)
            c.drawPath(p,**b.style(None,rust,3))
            line(25,2,18,9,25,16,col=rust,t=3)
    elif i==0:
        box(5,39,32,5,mid)
        for xx in [8,34]:line(xx,44,xx,60,col=dark,t=3)
        dot(22,20,10,paper,sage);line(22,13,22,20,28,20,col=dark)
        person(56,12,[(-11,17,-6,23),(9,19,18,18)],[(-6,36,-13,46),(6,33,12,46)],-2)
        briefcase(66,32)
        line(77,15,77,5,88,3,88,13,col=dark);dot(74,16,3,dark);dot(85,14,3,dark)
    elif i==1:
        # The elevator is already closing: a brief wait for the next one.
        box(46,12,44,50,mid,dark);box(51,17,34,45,paper,dark)
        dot(68,6,5,paper,sage);line(68,6,71,3,col=dark)
        person(68,25,[(-7,14,-7,23),(7,14,7,23)],[(-4,44),(4,44)],0,.73)
        box(51,17,8,45,mid,dark,0);box(77,17,8,45,mid,dark,0)
        line(55,37,58,37,col=dark,t=1.3);line(81,37,78,37,col=dark,t=1.3)
        person(26,22,[(9,13,16,10),(-10,11,-14,18)],[(-9,35,-16,43),(3,33,11,44)],-4,.84)
        briefcase(5,39);dot(43,30,2.5,rust)
        line(4,63,95,63,col=sage)
        line(7,17,16,17,col=sage,t=1.6);line(9,12,15,12,col=sage,t=1.6)
    elif i==2:
        # A departing taxi: the traveler is left far from the destination.
        line(47,63,65,8,col=sage,t=2);line(96,63,94,8,col=sage,t=2)
        # Rear of taxi, with roof sign, window, and tail lights.
        box(72,3,13,5,mid,dark,1)
        line(64,19,69,8,88,8,93,19,col=dark,fill=soft)
        box(62,18,33,16,mid,dark,3)
        box(70,11,17,8,paper,dark,1)
        box(65,22,6,4,rust,rust,1);box(86,22,6,4,rust,rust,1)
        box(76,27,6,3,paper,dark,1)
        box(66,33,6,5,dark,dark,1);box(86,33,6,5,dark,dark,1)
        line(71,41,68,48,col=sage,t=2);line(86,41,89,48,col=sage,t=2)
        person(29,19,[(-9,15,-10,26),(11,5,21,-11)],[(-4,43),(7,43)],1,.94)
        briefcase(10,43)
        line(15,15,10,12,col=rust);line(20,9,17,5,col=rust)
    elif i in (3,4,5):
        box(45,10,30,50,soft,dark,0)
        if i==3:
            line(75,10,91,3,91,65,75,60,col=dark,fill=mid)
            dot(86,36,2,dark)
            person(62,21,[(-8,17,-19,19),(8,15,9,23)],[(-5,44),(5,44)],0,.85,dark)
            person(28,22,[(9,15,20,20),(-12,14,-15,23)],[(-6,33,-13,43),(6,33,12,44)],-4,.86)
        else:
            box(45,10,30,50,mid,dark,0);dot(51,37,2.5,dark)
            if i==4:
                person(32,20,[(10,10,14,3),(-7,14,-7,23)],[(-12,34,-16,46),(1,36,6,46)],-5,.87)
                line(48,18,52,14,col=rust);line(50,22,56,21,col=rust)
            else:
                person(21,21,[(-6,14,-12,21),(9,14,15,18)],[(-4,34,-12,43),(9,34,15,43)],3,.9)
                line(31,16,36,14,col=sage);line(30,11,32,7,col=sage)
    elif i==6:
        fire(50,54,.84)
        line(37,59,62,55,col=dark,t=3);line(37,55,62,59,col=dark,t=3)
        for a in [1,-1]:
            c.saveState()
            if a==-1:c.translate(100,0);c.scale(-1,1)
            box(6,47,15,10,mid,sage)
            person(15,23,[(8,14,15,10)],[ (13,25,17,42)],0,.83)
            line(26,34,42,20,col=dark);dot(42,20,3,paper,dark)
            c.restoreState()
    elif i==7:
        fire(78,56,.72);fire(62,56,.38)
        line(40,34,70,43,col=sage);line(40,35,64,51,col=sage)
        person(25,17,[(8,17,15,17),(5,20,13,18)],[(-7,33,-13,43),(5,34,9,43)],-3)
        line(4,58,12,58,18,48,15,33,21,30,38,34,col=dark,t=3)
        box(37,31,7,5,dark,dark);line(19,14,32,14,col=dark,t=3)
        dot(84,18,5,mid);dot(78,10,7,mid)
    elif i==8:
        fire(64,58,1.05);fire(83,58,.76);fire(46,58,.58)
        dot(81,13,7,mid);dot(87,21,6,mid);dot(48,24,5,mid)
        person(18,19,[(-9,15,-12,7),(13,9,19,18)],[(1,32,-10,42),(16,35,27,30)],8,.9)
        line(4,59,96,59,col=sage)
    elif i==9:
        p=c.beginPath();p.moveTo(18,61);p.curveTo(20,36,87,33,56,5);p.curveTo(105,31,49,39,56,61)
        c.drawPath(p,**b.style(soft,sage,2))
        for xx,yy in [(39,55),(46,47),(57,41),(66,34),(70,26),(68,18),(63,12)]:
            dot(xx,yy,1.7,sage)
        person(30,15,[(11,19,12,22),(-7,14,-12,21)],[(-6,35,-5,46),(11,32,11,41)],2,.89)
    elif i==10:
        line(75,6,75,59,col=sage,t=3);sign(75,8,1);sign(75,19,-1)
        box(6,31,12,18,mid,dark,4)
        person(21,21,[(9,17,18,14)],[(-5,44),(6,44)],0,.85)
        line(31,30,40,28,42,36,33,38,col=sage,fill=paper)
        person(52,20,[(9,9,20,3),(-9,12,-9,22)],[(-4,45),(5,45)],0,.86)
    elif i==11:
        line(66,3,66,61,col=sage,t=3)
        for j in range(4):sign(66,7+j*11,(-1)**j)
        person(27,20,[(-9,3,-4,-4),(8,15,7,24)],[(-5,45),(5,45)],0,.87)
        c.saveState();c.scale(1,-1);c.setFillColor(HexColor(rustink));c.setFont('B',14);c.drawString(33,-15,'?');c.restoreState()
    elif i in (12,13,14):
        wall(65)
        if i==12:
            # Teammates boost and reach for one another at the same wall.
            climb(56,9);climb(42,28)
            person(19,30,[(10,8,23,1),(10,12,20,7)],[(-7,41),(11,41)],2,.77)
        elif i==13:
            # One person climbs alone while another stands apart.
            climb(56,17)
            person(18,25,[(-7,15,4,21),(8,15,-4,21)],[(-6,43),(6,43)],0,.86)
        else:
            # One teammate climbs while another pulls in the opposite direction.
            person(55,11,[(10,8,13,1),(10,15,13,12)],[(-8,32,-18,36),(8,32,11,42)],-3,.92)
            person(17,31,[(14,12,25,13),(12,14,25,15)],[(-9,35,-13,37),(12,35,19,37)],6,.83)
    elif i==15:
        box(35,7,56,39,soft,sage)
        for xx,yy in [(47,17),(62,17),(78,17),(47,34),(62,34),(78,34)]:
            dot(xx-3,yy-2,3,sage);dot(xx+3,yy-2,3,sage)
            dot(xx-2.5,yy+3,2,sage);dot(xx+2.5,yy+3,2,sage)
            line(xx,yy-3,xx,yy+4,col=dark,t=1.3)
        person(24,19,[(-7,13,-8,26),(15,10,29,5)],[(-5,45),(4,45)],0,.9)
    elif i==16:
        person(49,17,[(-12,16,-24,10),(12,15,22,12)],[(-5,45),(5,45)],0,.95)
        line(18,13,18,19,12,29,28,29,22,19,22,13,col=dark,fill=soft)
        line(16,25,24,25,col=sage,t=3);dot(18,8,1.6,rust);dot(23,4,2,sage)
        line(65,25,73,21,81,24,89,21,89,34,81,38,73,35,65,39,col=dark,fill=mid)
        line(77,24,77,35,col=sage)
        dot(46,17,2.2,paper);dot(52,17,2.2,paper)
    elif i==17:
        for j in range(3):
            yy=11+j*12
            line(29,yy,78,yy,col=sage)
            box([65,51,71][j]-2,yy-4,4,8,dark,dark)
            dot(87,yy,4,soft,dark)
        line(50,55,62,48,72,51,87,43,col=sage)
        for xx,yy in [(50,55),(62,48),(72,51),(87,43)]:dot(xx,yy,2.6,dark)
        person(26,21,[(12,11,29,3),(-8,16,-9,22)],[(-4,32,-10,45),(12,32,15,45)],4,.87)
    c.restoreState()

areas=[
    ('Backlog to Done','How smoothly work moved from backlog to completion',
     'Was the work clear and ready before we started? Could we finish it without delays or rework?', (0,1,2)),
    ('External Dependencies','How well we got what we needed from outside the team',
     'Did other teams know what we needed and when? Did their input or decisions arrive in time?', (3,4,5)),
    ('Sprint Pace','How manageable the pace of work felt throughout the sprint',
     'Did work arrive steadily? Was there room to handle surprises and still do the work well?', (6,7,8)),
    ('Team Dynamics','How we worked together within the team',
     'Could we ask for help and get it? Could we disagree or give feedback openly?', (12,13,14))
]

def draw(b,name,q):
    b.intro(name,q)
    end=b.box(48,233,340,'How it works','Each person picks the pictures that match how the sprint felt. Then the team talks about why.')
    y=end+37
    for n,(title,body) in enumerate([
        ('Reflect','Before you discuss, choose the picture in each area that best matches your own experience. Skip any area you like.'),
        ('Discuss','Ask people what their pictures meant to them. Where do you agree? Where do you differ? Explore what matters most right now.'),
        ('Decide','Record what you learned. If there’s a change within your control, try it. Not every insight needs an action.')
    ],1):
        y=b.step(95,y,n,title,body,295)+29
    assert y-29<=871,y
    x0=422
    b.cap(x0,48,'Sprints reviewed')
    b.line(x0+179,64,820,64,sage)
    b.text(1240,48,'Each person: one picture per area, or skip',15,'B',dark,'right')
    for i,(title,subtitle,_,images) in enumerate(areas):
        x=x0+416*(i%2); y=86+281*(i//2)
        b.rect(x,y,402,265,paper,12,border,1.3)
        b.rect(x,y+16,5,20,sage,2)
        b.text(x+17,y+15,title,20,'B',dark)
        end=b.para(x+17,y+45,subtitle,367,15.5,20,'R',muted)
        assert end<=y+86,(title,end)
        for j,scene_id in enumerate(images):
            cx=x+69+132*j
            scene(b,scene_id,cx,y+100,1.16)
            b.rect(cx-56,y+190,112,60,'#F3F6F3',7)
            if j<2:b.line(cx+66,y+96,cx+66,y+250,faint,1)
    b.cap(x0,652,'What we learned')
    b.line(x0+184,660,1240,660,faint)
    for i,title in enumerate(['What did we notice?','What might explain it?','What might we try, if anything?','Who will follow up, if needed?']):
        x=x0+(i%2)*416;y=684+90*(i//2)
        b.text(x,y,title,16,'B',dark)
        b.line(x,y+69,x+402,y+69,border,1)
    x=1277
    b.reading_key(x)
    end=b.para(x,87,'The same sprint can feel different to each person on the team. Pictures let people show that before they have to explain it. You can feel the difference between a campfire and a wildfire. The pictures aren’t ratings. Whoever chose one says what it means.',335,17,24)
    top=end+18
    b.cap(x,top,'Questions to ask')
    for i,(title,_,body,_) in enumerate(areas):
        y=top+32+101*i
        b.line(x,y+9,x+15,y+9,sage,3)
        b.text(x+26,y,title,17.5,'B')
        end=b.para(x+26,y+26,body,309,16,21)
        assert end<=y+92 and end<=728,(title,end)
    b.rect(x,738,335,125,peach,13)
    b.cap(x+20,755,'After the next sprint',rustink)
    b.para(x+20,783,'Bring this board back and compare. If you tried a change, did it help?',295,16,21)
    for dx,label in zip((27,108,186),('Yes','No','Partly')):
        b.dot(x+dx,840,7,paper,rustink,1.6)
        b.text(x+dx+15,832,label,16,'B',ink)
