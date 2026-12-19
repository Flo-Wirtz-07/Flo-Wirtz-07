"""Draw a tiny penalty shootout using only SVG shapes and CSS animation."""
from html import escape
from random import Random
from pathlib import Path

INK = '#23182c'
SUN = '#ffbb54'
GOLD = '#ffce70'
HAIR = '#ffe59a'
SHADE = '#e98337'
RUST = '#ab4c2d'
MILK = '#fff4cc'
SNOW = '#fffdf2'
BLUE = '#2777ea'

def path(d, color, attr=''):
    return f'<path fill="{color}" d="{d}"{attr}/>'

def box(x,y,w,h,c,attr=''):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}"{attr}/>'

def group(s,attr=''):
    return f'<g {attr}>{s}</g>'

def xy(x,y,s,scale=1):
    return group(s,f'transform="translate({x} {y}) scale({scale})"')

def mirror(s):
    return s+group(s,'transform="scale(-1 1)"')

def between(seq,t):
    if t <= seq[0][0]:
        return seq[0][1:]
    for a,b in zip(seq,seq[1:]):
        if a[0]<=t<=b[0]:
            k=(t-a[0])/(b[0]-a[0])
            return [round(x+(y-x)*k,5) for x,y in zip(a[1:],b[1:])]
    return seq[-1][1:]

class Film:
    """The same keyframes drive both the SVG and still-frame previews."""
    def __init__(self, t=None, duration=9):
        self.time=t
        self.still=0
        self.duration=duration
        self.css=[]

    def animate(self, drawing, seq, field, value):
        state=between(seq,self.still if self.time is None else self.time)
        first=value(*state)
        if self.time is not None:
            attr=f'{field}="{first.replace("px","").replace("deg","")}"'
            return group(drawing,attr)
        ident=f'f{len(self.css)}'
        keys=''.join(f'{p:.4f}%{{{field}:{value(*v)}}}' for p,*v in seq)
        self.css.append(f'@keyframes {ident}{{{keys}}}.{ident}{{{field}:{first};animation:{ident} {self.duration}s linear infinite}}')
        return group(drawing,f'class="{ident}" {field}="{first.replace("px","").replace("deg","")}"')

    def move(self, drawing, seq):
        return self.animate(drawing,seq,'transform',lambda x,y:f'translate({x}px,{y}px)')

    def spin(self, drawing, seq):
        return self.animate(drawing,seq,'transform',lambda a:f'rotate({a}deg)')

    def size(self, drawing, seq):
        return self.animate(drawing,seq,'transform',lambda k:f'scale({k})')

    def show(self, drawing, seq):
        return self.animate(drawing,seq,'opacity',str)

    def svg(self,w,h,title,parts):
        style=''.join(self.css)+'@media(prefers-reduced-motion: reduce){*{animation:none!important}}'
        return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img">'
                f'<title>{escape(title)}</title><style>{style}</style>{parts}</svg>\n')

def head(f, happy=False):
    # right half of the face, mirrored around the muzzle
    h=mirror(path('M0 -42H6V-41H10V-40H12V-39H14V-37H16V-34H17V-29H18V-24H19V-20H18V-17H16V-15H14V-13H10V-12H6V-11H0Z',INK))
    h+=mirror(path('M0 -40H6V-39H10V-38H12V-37H13V-35H14V-31H15V-25H16V-22H17V-20H16V-18H14V-16H12V-15H9V-14H5V-13H0Z',SUN))
    h+=mirror(path('M0 -40H6V-39H9V-38H11V-36H13V-32H14V-22H12V-20H10V-18H0Z',GOLD))
    h+=mirror(path('M0 -40H6V-39H10V-38H12V-36H10V-37H6V-38H3V-37H0Z',HAIR))
    h+=path('M-6 -38V-40H-8V-42H-7V-43H-3V-42H-1V-44H4V-43H5V-41H7V-39Z',INK)
    h+=path('M-4 -37V-39H-5V-40H-3V-39H0V-41H1V-42H3V-39H5V-37Z',HAIR)
    h+=path('M-2 -38H4V-36H2V-35H0V-37H-2Z',GOLD)
    h+=mirror(path('M17 -22V-20H16V-18H14V-16H12V-15H9V-14H5V-13H0V-17H9V-18H12V-20H15V-22Z',SHADE))
    # Floppy ears
    e=path('M12 -38H17V-37H19V-35H21V-33H22V-30H23V-26H24V-19H23V-16H21V-15H17V-16H15V-18H14V-21H13V-29H12V-33H11V-36H12Z',INK)
    e+=path('M13 -36H17V-35H18V-34H19V-32H20V-30H21V-26H22V-20H21V-18H20V-17H18V-18H16V-21H15V-30H14V-33H13Z',RUST)
    e+=path('M13 -36H17V-35H18V-34H19V-32H20V-30H21V-26H22V-21H20V-20H18V-22H17V-26H16V-30H15V-33H13Z',SHADE)
    e+=path('M13 -36H17V-35H18V-34H19V-32H20V-29H19V-31H18V-32H17V-33H15V-34H13Z',SUN)
    h+=mirror(e)
    # White chin, freckles, warm cheeks
    h+=mirror(path('M0 -24H3V-23H5V-22H7V-21H9V-20H10V-17H9V-15H6V-14H0Z',MILK))
    h+=mirror(path('M9 -23H13V-22H14V-20H9Z','#f58c58'))
    h+=mirror(path('M10 -22H11V-21H10ZM12 -22H13V-21H12Z','#ffd18a'))
    h+=mirror(path('M5 -20H6V-19H5ZM7 -19H8V-18H7Z','#d88947'))
    # Eyebrows and blinking eyes
    h+=mirror(path('M5 -32H9V-31H10V-30H7V-31H5Z',RUST))
    eye=path('M5 -28H6V-29H9V-28H10V-24H9V-23H6V-24H5Z',INK)
    eye+=box(6,-28,2,2,SNOW)+box(8,-25,1,1,'#a96943')
    blink=path('M5 -25H6V-26H9V-25H10V-24H8V-25H7V-24H5Z',INK)
    seq=[(0,1),(17,1),(17.1,0),(18.7,0),(18.8,1),(45,1),(45.1,0),(46.6,0),(46.7,1),(74,1),(74.1,0),(75.6,0),(75.7,1),(100,1)]
    if happy:
        seq=[(0,1),(26,1),(26.1,0),(70,0),(70.1,1),(100,1)]
    h+=f.show(mirror(eye),seq)+f.show(mirror(blink),[(p,1-k) for p,k in seq])
    # Nose, mouth and panting tongue
    h+=path('M-3 -22H3V-20H2V-19H1V-18H-1V-19H-2V-20H-3Z',INK)+box(-2,-22,2,1,'#68455a')
    h+=path('M-5 -18H-3V-17H-1V-18H1V-17H3V-18H5V-16H4V-14H3V-12H2V-11H-2V-12H-3V-14H-4V-16H-5Z',INK)
    tongue=path('M-3 -16H3V-12H2V-11H-2V-12H-3Z',INK)+path('M-2 -16H2V-13H1V-12H-1V-13H-2Z','#ff7d83')+box(-2,-16,4,1,'#e54464')
    h+=f.move(tongue,[(i*5,0,i%2) for i in range(21)])
    return h

def keeper(f, saved=False):
    tail=path('M7 -7H13V-8H16V-10H18V-12H19V-14H24V-13H25V-8H24V-6H23V-4H21V-3H18V-2H7Z',INK)
    tail+=path('M9 -6H14V-7H17V-9H19V-11H20V-12H23V-8H22V-6H20V-5H17V-4H9Z',SUN)+path('M19 -9V-11H20V-12H23V-8H22V-7H21V-9Z',MILK)
    s=xy(11,-5,f.spin(xy(-11,5,tail),[(i*2.5,(-12,1,21,1)[i%4]) for i in range(41)]))
    s+=mirror(path('M0 -18H8V-16H11V-14H13V-12H15V-9H16V-4H15V-2H12V-1H0Z',INK))
    s+=mirror(path('M0 -16H7V-14H10V-13H11V-11H13V-8H14V-5H10V-3H0Z','#1843a8'))
    s+=mirror(path('M0 -14H6V-12H9V-10H11V-6H8V-5H0Z',BLUE))
    s+=mirror(path('M6 -13H10V-12H12V-10H10V-11H6Z','#bce2ff'))
    s+=mirror(path('M0 -12H7V-10H5V-9H3V-8H0Z','#163365'))
    s+=mirror(path('M0 -11H5V-10H3V-9H0Z','#fff3d2'))
    s+=path('M-2 -9H2V-6H1V-5H-1V-6H-2Z','#ea8540')+box(-1,-9,2,3,'#ffe879')
    paw=path('M5 -10H10V-9H12V-8H13V-6H14V-2H13V-1H11V0H5V-1H3V-3H2V-7H3V-9H5Z',INK)
    paw+=path('M5 -8H10V-7H11V-5H12V-3H11V-2H5V-3H4V-7H5Z',SUN)
    paw+=path('M5 -8H9V-7H11V-5H9V-4H4V-7H5Z',MILK)
    paw+=path('M6 -4H7V-2H6ZM9 -4H10V-2H9Z',RUST)
    s+=mirror(paw)
    s+=f.move(head(f,saved),[(i*10,0,i%2) for i in range(11)])
    return s

def football():
    b=path('M-3 -7H3V-6H5V-5H6V-3H7V3H6V5H5V6H3V7H-3V6H-5V5H-6V3H-7V-3H-6V-5H-5V-6H-3Z',INK)
    b+=path('M-3 -6H3V-5H5V-3H6V3H5V5H3V6H-3V5H-5V3H-6V-3H-5V-5H-3Z','#abc2e7')
    b+=path('M-3 -6H3V-5H4V-3H5V1H4V3H2V4H-3V3H-5V1H-6V-3H-5V-5H-3Z',SNOW)
    b+=path('M-2 -2H0V-3H1V-2H2V-1H3V1H2V2H-2ZM-2 -6H2V-5H1V-4H-1V-5H-2ZM-6 -3H-4V-2H-3V-1H-6ZM6 -3H4V-1H6ZM-5 3H-4V2H-3V3H-2V5H-4V4H-5ZM3 2H4V3H5V5H3Z',INK)
    return b

# Hand-drawn, variable-width screen lettering. Each integer encodes one column.
TINY = {
    'a':[32,84,84,84,120], 'b':[127,68,68,68,56], 'c':[56,68,68,68,40],
    'd':[56,68,68,68,127], 'e':[56,84,84,84,24], 'f':[4,126,5,1],
    'g':[24,164,164,164,124], 'h':[127,4,4,4,120], 'i':[68,125,64],
    'j':[64,128,132,125], 'k':[127,16,40,68], 'l':[65,127,64],
    'm':[124,4,120,4,120], 'n':[124,4,4,4,120], 'o':[56,68,68,68,56],
    'p':[252,36,36,36,24], 'q':[24,36,36,36,252], 'r':[124,8,4,4],
    's':[72,84,84,84,36], 't':[4,63,68,68], 'u':[60,64,64,64,124],
    'v':[28,32,64,32,28], 'w':[60,64,48,64,60], 'x':[68,40,16,40,68],
    'y':[28,160,160,160,124], 'z':[68,100,84,76,68], ' ':[0,0,0], '.':[96,96],
    '!':[95], '?':[2,1,81,9,6], "'":[3], '+':[8,8,62,8,8],
}
def speech(line):
    x=0
    ink=''
    for char in line:
        for val in TINY[char]:
            y=0
            while y<8:
                if val&(1<<y):
                    j=y
                    while val&(1<<y): y+=1
                    ink+=f'M{x} {j}h1v{y-j}h-1Z'
                else: y+=1
            x+=1
        x+=1
    r=(x-1)//2+6
    outer=path(f'M{-r} -8H{r}v1h2v2h1v10h-1v2h-2v1H-2v2h-2v2h-2v1h-4v-2h1v-3H{-r}v-1h-2v-2h-1V-5h1v-2h2Z',INK)
    inner=path(f'M{-r} -7H{r}v1h1v1h1v10h-1v1h-1v1H-3v2h-2v1h-1v1h-2V7H{-r}v-1h-1v-1h-1V-5h1v-1h1Z',SNOW)
    return xy(60,9,outer+inner+xy(-(x-1)/2,-3.5,path(ink,INK)),.84)

def star():
    return path('M0 -1h1v1h1v1h-1v1h-1V1h-1V0h1Z','#fff5be')

def stadium(f,day):
    # A 120 x 74 pitch. Stands, floodlights, layered clouds and a square net.
    rng=Random(17)
    palette=(['#79cfff','#86d5ff','#9bdfff','#b5e7ff','#daf6fc','#fff4d0']
             if day else ['#212056','#312e75','#55418f','#90579e','#d4769c','#ffae84'])
    s=''.join(box(0,y,120,43-y,c) for y,c in zip([0,8,14,20,26,32],palette))
    if day:
        s+=path('M10 5H16V6H18V8H19V13H18V15H16V16H10V15H8V13H7V8H8V6H10Z','#fff6ac')
    else:
        s+=path('M11 5H14V6H12V8H11V12H12V13H13V14H17V13H18V12H19V15H17V16H15V17H10V16H8V14H7V9H8V7H9V6H11Z','#ffefac')
    for i in range(32):
        x,y=rng.randrange(2,119),rng.randrange(2,25)
        if x<21 and y<17: continue
        mark=star() if i%4==0 else box(0,0,1,1,SNOW)
        s+=xy(x,y,f.show(mark,[(k*12.5,1 if (k+i)%2 else .18) for k in range(9)])) if i<12 else xy(x,y,mark)
    puff=path('M0 0h3v-1h4v-2h3v-1h6v2h2v1h4v1h4v1H0Z','#fff7e5' if day else '#ff9eba')
    clouds=xy(-6,23,puff)+xy(89,21,puff,.8)+xy(21,29,puff,.7)+xy(83,32,puff,1.2)
    s+=f.move(group(clouds,'opacity=".63"'),[(0,-3,0),(50,3,0),(100,-3,0)])
    # Hills and the upper stands.
    ridge=''
    for i in range(0,120,2):
        y=33+rng.randint(-1,2)+(i//2%11 if i%44<22 else 11-(i//2%11))//2
        ridge+=f'M{i} {y}h2V46h-2Z'
    s+=path(ridge,'#7caaba' if day else '#674280')
    s+=path('M0 32H7V34H14V36H21V38H30V40H90V38H99V36H106V34H113V32H120V53H0Z','#517b9b' if day else '#2b275a')
    s+=path('M0 37H6V39H14V41H24V43H96V41H106V39H114V37H120V52H0Z','#335379' if day else '#15183e')
    pixels=['']*5
    for y in range(36,51,2):
        for x in range(0,120,2):
            if y<36+min(8,min(x,120-x)//3) or rng.random()<.51: continue
            pixels[rng.randrange(5)]+=f'M{x} {y}h1v1h-1Z'
    for d,c in zip(pixels,['#fff1ac','#f59797','#7662bc','#76adda','#b8ffeb']):
        s+=path(d,c)
    # Floodlight gantries
    for x in (9,111):
        z=box(-1,0,2,16,'#252143')+box(0,0,1,16,'#666392')
        z+=box(-6,-4,12,7,'#27244b')+box(-5,-3,10,4,'#82b9fa')
        z+=''.join(box(i,j,2,1,'#ffffd5') for i in (-5,-2,1,4) for j in (-3,-1))
        z+=box(-7,-5,14,9,'#fffddb',' opacity=".12"')
        s+=xy(x,26,z)
    s+=box(0,51,120,23,'#1d956b' if day else '#11685d')
    s+=box(0,53,120,4,'#45bd70' if day else '#209865')
    s+=box(0,57,120,5,'#5dcf77' if day else '#37ad70')
    s+=box(0,62,120,6,'#42bd70' if day else '#198e66')
    s+=box(0,68,120,6,'#60cb75' if day else '#29a46b')
    for i in range(47):
        x,y=rng.randrange(120),rng.randrange(53,74)
        s+=box(x,y,2 if i%2 else 1,1,'#d7f57d' if i%3 else '#10354a',' opacity=".32"')
    s+=box(0,59,120,1,'#cff7b1',' opacity=".7"')
    s+=path('M19 61H15V64H10V67H5V70H0M101 61H105V64H110V67H115V70H120','none',' stroke="#edffda" opacity=".57"')
    # Goal
    s+=box(17,30,86,29,'#0e2349',' opacity=".28"')
    net=''.join(f'M{x} 31V59' for x in range(20,101,4))+''.join(f'M18 {y}H102' for y in range(34,59,4))
    s+=path(net,'none',' stroke="#d1e3ff" opacity=".42" stroke-width=".5"')
    s+=path('M14 61V27H106V61H101V32H19V61Z','#233452')
    s+=path('M15 60V28H105V60H102V31H18V60Z','#abcee3')
    s+=path('M15 59V28H105V59H103V30H17V59Z',SNOW)
    return s

def glint(f,x,y,delay=0):
    return xy(x,y,f.size(star(),[(0,.1),(delay+.1,.1),(delay+3,1.7),(delay+7,0),(100,0)]))

def art(f,day,shot=None,dive=None):
    s=stadium(f,day)
    shade=path('M-17 -1H-12V-2H12V-1H17V1H12V2H-12V1H-17Z','#09253a',' opacity=".56"')
    smallshade=path('M-6 0H-4V-1H4V0H6V1H4V2H-4V1H-6Z','#09253a',' opacity=".59"')
    dog=keeper(f,shot is not None and shot==dive)
    ball=football()
    if shot is None:
        s+=f.move(shade,[(0,60,64),(26,60,64),(35,73,64),(44,60,64),(100,60,64)])
        lean=[(0,0),(20,0),(24,-6),(34,17),(43,-4),(47,0),(100,0)]
        jump=[(0,60,43),(22,60,43),(26,60,45),(29,66,41),(33,72,40),(36,73,40),(41,64,43),(44,60,45),(47,60,43),(100,60,43)]
        s+=f.move(f.spin(xy(0,21,dog),lean),jump)
        s+=f.move(f.size(smallshade,[(0,1),(24,1),(30,.5),(34,.7),(44,.95),(62,1),(100,1)]),[(0,94,69),(24,94,69),(34,73,67),(44,60,66),(55,60,66),(66,94,69),(100,94,69)])
        toss=[(0,94,62),(24,94,62)]
        for n in range(1,21):
            u=n/20
            toss.append((24+10*u,round(94-21*u,2),round(62-15*u-4*11*u*(1-u),2)))
        toss.extend([(36,73,47),(41,64,50),(44,60,52),(47,60,50),(54,60,50)])
        for n in range(1,13):
            u=n/12
            toss.append((54+7*u,round(60+24*u,2),round(50+12*u*u,2)))
        toss.extend([(63,89,60),(65,92,62),(68,94,62),(100,94,62)])
        s+=f.move(f.spin(ball,[(0,0),(24,0),(34,-180),(54,-180),(61,-40),(68,0),(100,0)]),toss)
        s+=glint(f,87,43,32)+glint(f,95,36,33)+glint(f,48,46,42)
        copy=[('he pushes.',0,30),('i fetch.',30,60),('your turn!',60,86),('he pushes.',86,100)]
        for line,a,b in copy:
            seq=([(0,0),(a,0),(a+1,1)] if a else [(0,1)])+([(b-1,1),(b,0),(100,0)] if b<100 else [(100,1)])
            s+=f.show(speech(line),seq)
    else:
        s+=penalty(f,dog,ball,shade,smallshade,shot,dive)
    clip='<defs><clipPath id="screen"><path d="M2 0H118V1H119V2H120V72H119V73H118V74H2V73H1V72H0V2H1V1H2Z"/></clipPath></defs>'
    return clip+group(s,'clip-path="url(#screen)"')

def label(x,y,string,size,color,weight=400,tracking=0,align="start",mono=False):
    font='ui-monospace, SFMono-Regular, Consolas, Liberation Mono, monospace' if mono else 'Arial, Helvetica, Liberation Sans, sans-serif'
    return (f'<text x="{x}" y="{y}" text-anchor="{align}" font-family="{font}" font-size="{size}" font-weight="{weight}"'
            f' letter-spacing="{tracking}" fill="{color}">{escape(string)}</text>')

def profile(count,dates,day=False,mobile=False,t=None):
    f=Film(t)
    base='#fff9ed' if day else '#111927'
    edge='#eadfc6' if day else '#2b384b'
    ink='#17213a' if day else '#fff9e9'
    secondary='#4f5a73' if day else '#bcc8dc'
    gold='#a54915' if day else '#ffca6b'
    green='#007957' if day else '#63e4ac'
    w,h=(520,614) if mobile else (864,344)
    scene=box(1,1,w-2,h-2,base,f' rx="22" stroke="{edge}" stroke-width="2"')
    scene+=xy(20 if mobile else 24,20 if mobile else 24,art(f,day),4)
    width=444 if mobile else 294
    panel=xy(13,13,football(),2)
    panel+=label(40,19,'PENALTY CLUB',16,green,700,2.25,mono=True)
    panel+=label(0,82,"hey, i’m ",42,ink,700,-1.8).replace("</text>",f'<tspan fill="{gold}">bishal.</tspan></text>')
    if mobile:
        panel+=label(0,120,'Software engineer at Fidelity International',21,secondary)
        rule=148
    else:
        panel+=label(1,121,'Software engineer at',21,secondary)
        panel+=label(1,148,'Fidelity International',21,ink,700)
        rule=179
    panel+=box(0,rule,width,1,edge)
    lift=rule+40
    panel+=xy(0,lift-17,path('M7 0H15L9 8H16L3 22L6 12H0Z',green))
    panel+=label(25,lift,'KEEPER ENERGY',16 if mobile else 15,ink,700,1.35,mono=True)
    energy=min(100,2*count)
    panel+=label(width,lift,f'{energy}%',18,green,700,0,'end',True)
    cell=(width-9*6)//10
    for i in range(10):
        x=(cell+6)*i
        panel+=box(x,lift+15,cell,16,'#dce7dd' if day else '#2d3c4c',' rx="3"')
        fill=round(cell*max(0,min(1,energy/10-i)),2)
        if fill:
            panel+=box(x,lift+15,fill,16,'#14ae79' if day else green,' rx="2"')
    panel+=label(0,lift+62,f'{count} commit'+('s' if count!=1 else ''),19 if mobile else 17,ink,700)
    panel+=label(width,lift+62,dates,18 if mobile else 16,secondary,400,0,'end',True)
    scene+=xy(38 if mobile else 540,337 if mobile else 32,panel)
    title=f"Bishal Ray, software engineer at Fidelity International. My golden retriever guards the goal. {count} commits, {dates}. Keeper energy {energy}%."
    return f.svg(w,h,title,scene)

SIDES = ('left','centre','right')

def penalty(f,dog,ball,shade,smallshade,shot,dive):
    """A shot is -1, 0 or 1. Keep the ball in front for a save and behind for a goal."""
    saved=(shot==dive)
    dx=27*dive
    base=60+dx
    target=60+shot*32 if shot else 60-dive*6
    lateral=[(0,60,43),(10,60,43),(13,60,45),(17,60+.36*dx,41),(23,base,40),(29,base,42),(34,base,43),(85,base,43),(94,60,43),(100,60,43)]
    turn=[(0,0),(12,0),(22,dive*24),(29,dive*11),(34,0),(85,0),(89,-dive*9),(94,0),(100,0)]
    body=f.move(f.spin(xy(0,21,dog),turn),lateral)
    shadow=f.move(shade,[(0,60,64),(12,60,64),(23,base,64),(85,base,64),(94,60,64),(100,60,64)])
    if saved:
        trace=[(0,60,64),(11,60,64),(15,60+shot*11,55),(19,60+shot*22,50),(23,base-dive*2,47),
               (29,base-dive,49),(34,base,50),(85,base,50),(93,60,64),(100,60,64)]
    else:
        trace=[(0,60,64),(11,60,64),(15,60+shot*10,54),(19,60+shot*21,46),(23,target,41),
               (26,target,43),(30,target,51),(33,target,48),(36,target,51),(85,target,51),(93,60,64),(100,60,64)]
    scale=.95 if saved else .72
    kick=f.move(f.size(f.spin(ball,[(0,0),(11,0),(23,540),(30,720),(100,720)]),
                        [(0,1.22),(11,1.22),(23,scale),(85,scale),(93,1.22),(100,1.22)]),trace)
    s=shadow+f.show(xy(60,72,smallshade),[(0,1),(12,1),(19,0),(90,0),(94,1),(100,1)])
    s+=body+kick if saved else kick+body
    if saved:
        s+=glint(f,base-13,46,22)+glint(f,base+12,42,25)+glint(f,base+15,49,29)
    else:
        for i in range(20):
            x=3+(i*17)%114
            d=22+(i*11)%18
            strip=box(0,0,1+i%2,2,'#fce375' if i%2 else '#fd6b99')
            s+=f.show(f.move(strip,[(0,x,-2),(d,x,-2),(d+34,x+5,74),(100,x+5,74)]),
                      [(0,0),(d,0),(d+4,1),(d+25,1),(d+34,0),(100,0)])
    s+=f.show(speech(SIDES[shot+1]+'!'),[(0,1),(21,1),(22,0),(93,0),(95,1),(100,1)])
    s+=f.show(speech('saved!' if saved else 'goal!'),[(0,0),(22,0),(23,1),(90,1),(92,0),(100,0)])
    return s

def result(shot,dive,day=False,t=None):
    f=Film(t,5.5)
    f.still=40
    phrase='Saved!' if shot==dive else 'Goal!'
    return f.svg(480,296,f'Shot to the {SIDES[shot+1]}. {phrase}',xy(0,0,art(f,day,shot,dive),4))
