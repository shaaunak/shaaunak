"""Deterministic line studies, rendered with standard Python."""
from collections import Counter
from datetime import date
from html import escape
from math import sin, cos, exp, pi

CSS = """
svg{color:#191815;background:#faf9f6}
.paper{fill:#faf9f6}.accent{color:#ad4317}
@media(prefers-color-scheme:dark){
svg{color:#f6f3ed;background:#171715}.paper{fill:#171715}.accent{color:#ff9861}}
@media(prefers-reduced-motion:no-preference){
.draw{animation:trace 1.4s ease-out backwards;stroke-dasharray:1}
@keyframes trace{from{stroke-dashoffset:.66}to{stroke-dashoffset:0}}
.fade{animation:fade .85s ease-out backwards}
@keyframes fade{from{opacity:.82}to{opacity:1}}}
"""

def svg(h,title,desc,body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 {h}" role="img">'
            f'<title>{escape(title)}</title><desc>{escape(desc)}</desc><style>{CSS}</style>'
            f'<rect width="1000" height="{h}" class="paper"/>{body}</svg>')

def label(x,y,s,size,style='',weight=600):
    return (f'<text x="{x}" y="{y}" font-family="Arial,sans-serif" font-weight="{weight}" '
            f'font-size="{size}" fill="currentColor" class="{style}">{escape(str(s))}</text>')

def line(points,main=False):
    coords=' '.join(f'{x:.0f},{y:.0f}' for x,y in points)
    attrs='class="accent draw" stroke-width="4" pathLength="1"' if main else 'opacity=".52" stroke-width="1.4"'
    return f'<polyline points="{coords}" fill="none" stroke="currentColor" {attrs}/>'

def hero():
    b=label(35,62,'ML   /   FULL STACK',24,'accent')
    b+=label(28,161,'Shaaunak',100)+label(28,248,'Pitale',100)
    for i in range(30):
        pts=[]
        for x in range(518,1010,5):
            u=x+i*2
            peak=139*exp(-abs((u-810)/98))+66*exp(-abs((u-943)/42))
            pts.append((x,178+3.7*i-peak+7*sin(u/21)+3*sin(u/7+i*.2)))
        b+=line(pts,i==7)
    return svg(300,'Shaaunak Pitale','Machine learning and full-stack development. A contour traces a mountain ridge.',b)

def project(slug,name):
    labels={'aeropulse':'Engine life','aresatlas':'Terrain','ResQGrid':'Dispatch',
            'rhythmscope':'ECG','pulsedesk-ai':'Retrieval','dns-resolution-tracer':'DNS','agentbreak':'Reliability'}
    b=label(26,43,labels[slug].upper(),21,'accent')
    b+=label(24,109,name,49 if len(name)>14 else 65)
    for i in range(16):
        pts=[]
        for j in range(81):
            t=j/80
            x=580+420*t
            if slug=='aeropulse':
                a=i*pi/8+t*.7
                x=794+(21+151*t)*cos(a)
                y=74+(21+151*t)*sin(a)
            elif slug=='rhythmscope':
                u=t*2%1
                y=64+i*1.6-53*exp(-((u-.41)/.027)**2)+34*exp(-((u-.45)/.03)**2)-14*exp(-((u-.7)/.075)**2)
            elif slug=='aresatlas':
                y=50+i*5-31*sin(t*7+i*.12)**4+10*cos(t*14)
            elif slug=='agentbreak':
                x=607+22*i
                y=75+21*sin(i*.9)+(t-.5)*(32+35*cos(i*.49)**2)
            elif slug=='ResQGrid':
                y=32+i*6+23*sin(t*7+i*.2)
                y=round(y/14)*14
            elif slug=='pulsedesk-ai':
                y=74+(i-7.5)*8*cos(t*pi)
            else:
                x=786+(33+11*i)*cos(2*pi*t)
                y=74+(11+4*i)*sin(2*pi*t)-.25*(x-786)
            pts.append((x,y))
        b+=line(pts,i==6)
    return svg(148,name,labels[slug]+' — illustrative line study, not measured data.',b)

def stats(index,days):
    counts=Counter(v for v in index.values() if v)
    best=run=0
    for n in days.values():
        run=run+1 if n else 0
        best=max(best,run)
    b=''
    for j,(n,title) in enumerate([(len(index),'Repositories'),(sum(days.values()),'Contributions'),(sum(v>0 for v in days.values()),'Active days'),(best,'Best streak (days)')]):
        b+=label(22+244*j,78,n,65,'accent fade')+label(22+244*j,116,title,25)
    names='   /   '.join(f'{k} {n}' for k,n in counts.most_common(5))
    b+=label(22,175,names,min(24,1450/max(1,len(names))))
    return svg(208,'GitHub activity','Top primary languages by repository count. '+names,b),best,counts

def history(days):
    offset=(date.fromisoformat(min(days)).weekday()+1)%7
    b=''
    for i,(day,n) in enumerate(days.items()):
        week,row=divmod(i+offset,7)
        x=24+18*week
        if day.endswith('-01') and week<51:
            b+=label(x,27,date.fromisoformat(day).strftime('%b'),18)
        opacity=[.12,.32,.53,.77,1][sum(n>=v for v in [1,3,5,8])]
        cls='accent' if n else ''
        b+=f'<rect class="{cls}" x="{x}" y="{43+18*row}" width="15" height="15" fill="currentColor" opacity="{opacity}"><title>{day} · {n}</title></rect>'
    b+=line([(24,185),(975,185)],True)
    return svg(204,'Contributions by week','Sunday first. Count bands are zero, 1–2, 3–4, 5–7 and 8 or more.',b)
