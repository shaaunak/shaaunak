"""Self-contained motion pieces for GitHub. All coordinates are SVG user units."""
import json,random,base64
from pathlib import Path
from html import escape
from math import sin,cos,pi,exp,sqrt
from datetime import date
paper='#f6fcf5'
black='#061928'
red='#ff8265'
mint='#72f8cd'
gold='#ffdb83'
letters=json.loads(Path('data/letters.json').read_text())

def svg(h,title,body,css):
    description={
        'Shaaunak Pitale — ML engineering and full stack':'An aurora moves over snowy mountains and a train crosses a lakeside viaduct.',
        'AeroPulse':'Air flows through a rotating turbine.',
        'AresAtlas':'A satellite follows an orbit around Mars.',
        'AgentBreak':'A chain of trials branches into different outcomes.',
        'ResQGrid':'Dispatch routes light up across a simulated city.',
        'PulseDesk AI':'Evidence streams converge on a citation.',
        'RhythmScope':'An illustrative ECG waveform scrolls across the grid.',
        'DNS Resolution Tracer':'Packets follow paths around a globe.',
        'Public repository languages and activity':'Repository count, contributions, active days, best streak and language counts.',
        'Daily GitHub contributions by week':'A train follows weekly columns of daily contributions.',
        'Vinyl and equalizer':'A silent spinning record and moving equalizer bars.'
    }[title]
    return f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 1000 {h}"><title>{escape(title)}</title><desc>{escape(description)}</desc><style>@media(prefers-color-scheme:dark){{svg{{background:#061928}}}}@media(prefers-reduced-motion:no-preference){{{css}}}</style>{body}</svg>'

def text(x,y,s,size,color=paper):
    return f'<text x="{x}" y="{y}" fill="{color}" font-family="monospace" font-weight="bold" font-size="{size}">{escape(s)}</text>'

def lettering(s,x,y,w,c):
    if s not in letters:return text(x,y,s,min(57,w*1.6/len(s)),c)
    width,d=letters[s]
    return f'<path fill="{c}" transform="translate({x} {y}) scale({w/width:.6f})" d="{d}"/>'

def bitmap(name,x,y,w,h,cls=''):
    src=base64.b64encode(Path(f'data/art/{name}.webp').read_bytes()).decode()
    return f'<image class="{cls}" x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="none" xlink:href="data:image/webp;base64,{src}"/>'

def path(d,c,w=1,extra=''):
    return f'<path fill="none" stroke="{c}" stroke-width="{w}" d="{d}" {extra}/>'

def dot(x,y,r,c,extra=''):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" {extra}/>'

def gradient(name,colors,radial=False):
    tag='radialGradient' if radial else 'linearGradient'
    return f'<{tag} id="{name}">'+''.join(f'<stop offset="{i/(len(colors)-1):.3f}" stop-color="{c[:7]}" stop-opacity="{int(c[7:] or "ff",16)/255:.2f}"/>' for i,c in enumerate(colors))+f'</{tag}>'

def train():
    b=''
    for j in range(6):
        x=-42*j
        b+=f'<g transform="translate({x} 0)"><rect width="41" height="11" rx="2" fill="#ffd2a3"/><path d="M0 9H41" stroke="#e74036" stroke-width="4"/><path d="M1 4H40" stroke="#2b2233" stroke-width="5"/><path d="M3 4H38" stroke="#ffdf8a" stroke-width="3.4" stroke-dasharray="3 2"/></g>'
    return b+'<path d="M40 0Q46 0 55 9L55 11H40Z" fill="#ff5845"/><path d="M42 2h3l5 4h-8z" fill="#122230"/>'+dot(53,8,2,'#ffffdf')

def hero():
    r=random.Random(41)
    b='<defs>'+gradient('shade',['#02172cba','#0714248a','#08132200'])+gradient('beam',['#ffe39298','#ffe39200'])+'</defs>'
    b+=bitmap('sky',0,0,1000,335)
    b+=bitmap('aurora',-220,-18,1450,245,'veil')
    b+=bitmap('sun',670,74,180,180,'solar')
    b+=path('M570 22l-77 41', 'url(#beam)',2,'class="meteor"')
    for j in range(26):
        x,y=r.randint(36,970),r.randint(6,135)
        b+=f'<g transform="translate({x} {y})"><path class="star" style="animation-delay:-{r.random()*4:.1f}s" fill="#fffbcf" d="M0-4L.8-.7 4 0 .8.7 0 4-.8.7-4 0-.8-.7Z"/></g>'
    b+=bitmap('range',-15,-5,1030,515,'range')
    for i in range(44):
        x,y=r.randrange(130,850),r.randrange(366,478)
        c=gold if abs(x-760)<70 or x<300 else '#7ceddf'
        b+=path(f'M{x} {y}h{r.randrange(3,30)}',c,.9,f'class="ripples" opacity=".3" style="animation-delay:-{i*.31:.2f}s"')
    b+='<rect width="604" height="350" fill="url(#shade)"/>'
    b+='<g class="name">'+lettering('Shaaunak',49,157,438,paper)+'</g>'
    b+='<g class="surname">'+lettering('Pitale',49,240,248,mint)+'</g>'
    b+=text(54,279,'ML ENGINEERING  /  FULL STACK',21,'#ffffff')
    b+='<g transform="translate(0 417)"><path d="M0 0H1000V10H0Z" fill="#031421"/>'
    for x in range(0,1060,96):
        b+=f'<path d="M{x} 6h96v80h-7V51a41 40 0 0 0 -82 0v35h-7Z" fill="#041523"/>'
    b+=path('M0 0H1000','#f49b6a',1.5)+'</g>'
    b+='<g transform="translate(0 405)"><g class="cross" transform="translate(550 0)">'+train()+'<path d="M54 8l110 -6v11z" fill="url(#beam)"/></g></g>'
    b+=bitmap('pines',-40,214,1080,286,'pines')
    b+='<g class="birds">'
    for x,y,s in [(535,151,1),(514,162,.7),(550,165,.81),(566,176,.54),(495,169,.48)]:
        b+=f'<g transform="translate({x} {y}) scale({s})"><path class="wing" style="animation-delay:-{s*2}s" fill="#081826" d="M-13-3Q-5-4 0 0Q4-4 13-3Q6-2 0 3Q-7-2-13-3"/></g>'
    b+='</g>'
    return svg(500,'Shaaunak Pitale — ML engineering and full stack',b,'''
    .veil{animation:skywind 10s ease-in-out infinite alternate;transform-origin:600px 0}
    @keyframes skywind{from{transform:translate(-195px,-30px) scaleY(1.18);opacity:.78}to{transform:translate(194px,16px) scaleY(.7);opacity:.98}}
    .solar{animation:dawn 14s ease-in-out infinite alternate}@keyframes dawn{from{transform:translate(18px,42px)}to{transform:translate(-22px,-28px)}}
    .range{animation:distance 16s ease-in-out infinite alternate}@keyframes distance{from{transform:translateX(-11px)}to{transform:translateX(11px)}}
    .pines{animation:near 16s ease-in-out infinite alternate}@keyframes near{from{transform:translateX(37px)}to{transform:translateX(-37px)}}
    .cross{animation:ride 15s linear -7s infinite}@keyframes ride{from{transform:translateX(-100px)}to{transform:translateX(1260px)}}
    .name,.surname{animation:lift 1.1s cubic-bezier(.16,1,.3,1) backwards}.surname{animation-delay:.12s}
    @keyframes lift{from{opacity:.1;transform:translateY(22px)}}
    .star{animation:spark 2.3s ease-in-out infinite alternate}@keyframes spark{from{opacity:.1;transform:scale(.2)}to{opacity:.9;transform:scale(1.4)}}
    .ripples{animation:ripple 3s ease-in-out infinite}@keyframes ripple{0%,100%{opacity:0}50%{opacity:.48;transform:translateX(20px)}}
    .meteor{animation:meteor 8s -1s linear infinite}@keyframes meteor{0%,29%,100%{opacity:0}12%{opacity:1}30%{transform:translate(-372px,198px)}}
    .birds{animation:soar 17s -7s linear infinite}@keyframes soar{from{transform:translate(520px,-110px)}to{transform:translate(-600px,124px)}}
    .wing{animation:flap .56s ease-in-out infinite alternate}@keyframes flap{to{transform:scaleY(-.8)}}
    ''')

def turbine():
    b=gradient('casing',['#a2dfeb','#345877','#0a2034','#2c5169','#afebf8'],True)
    b+=gradient('foil',['#152a40','#288cb7','#85f4fc','#efffff'])
    b+=gradient('nose',['#e4fafb','#76cadd','#305373','#051627'],True)
    b+=gradient('air',['#18dbfa00','#5ff5fa','#b4f4ff00'])
    b+='<g transform="translate(807 126) skewY(-7) scale(.8 1)">'
    for x in [168,141,128,101,70,41,16,0]:
        b+=dot(x,0,186,'url(#casing)','stroke="#0d3447" stroke-width="5"')
    b+=dot(0,0,170,'#061724','stroke="#67ffee" stroke-width="3"')
    b+='<g class="fan">'
    for j in range(27):
        b+=f'<path transform="rotate({j*360/27:.2f})" fill="url(#foil)" d="M0 -32 Q18 -90 -61 -153 L-28 -164Q30 -116 5 -32Z" stroke="#bef9ff" stroke-width=".6"/>'
    b+=dot(0,0,40,'url(#nose)')+path('M-4 0Q1 -9 8 -2T5 13Q-14 21 -21 2T-9 -28','#091e28',4)+'</g></g>'
    for i in range(13):
        d=f'M422 {20+i*18} Q555 {174-i*8} 678 {i*20}'
        b+=path(d,'url(#air)',1.5,'class="flow" style="animation-delay:-%.2fs"'%(i*.31))
    return b,'''.fan{animation:jet 5s linear infinite}@keyframes jet{to{transform:rotate(360deg)}}.flow{stroke-dasharray:70 240;animation:flow 1.5s linear infinite}@keyframes flow{to{stroke-dashoffset:-310}}'''

def planet():
    b=gradient('haze',['#ffa85a','#ff653988','#e5311700'],True)+dot(768,247,300,'url(#haze)')
    b+=dot(780,258,228,'#ffcb91')
    b+=bitmap('mars',554,32,452,452,'world')+bitmap('shadow',553,31,454,454)
    b+='<g transform="translate(752 128) rotate(-18)">'
    for i in (0,1):
        b+=f'<ellipse rx="{320-i*33}" ry="{54+i*33}" fill="none" stroke="#fff1b9" stroke-opacity=".64" stroke-dasharray="3 4"/>'
    b+='<g class="probe" transform="translate(106 51)"><path fill="#fff" d="M-10-7H9V7H-10Z"/><path stroke="#ffe090" d="M-35 0H35"/><path fill="#243756" stroke="#6df5ff" d="M-37-6H-14V6H-37ZM14 -6H37V6H14Z"/>'+dot(0,0,3,'#ff683d')+'</g></g>'
    css='.world{transform-origin:780px 258px;animation:planet 92s linear infinite}@keyframes planet{to{transform:rotate(360deg)}}.probe{animation:orbit 14s -4s linear infinite}@keyframes orbit{'
    for j in range(49):
        a=2*pi*j/48
        css+=f'{j*100/48:.2f}%{{transform:translate({320*cos(a):.1f}px,{54*sin(a):.1f}px) scale({.83+.27*sin(a):.2f})}}'
    return b,css+'}'

def dispatch():
    b=bitmap('city',358,-60,744,372,'streets')
    b+='<g class="streets">'
    for i,(route,x,y) in enumerate([('M440 212L618 123 688 158 852 76',852,76),('M584 -8L684 42 615 77 805 172 890 129 953 161',953,161),('M584 285L715 220 655 190 735 150',735,150)]):
        col=[gold,mint,'#ff8875'][i]
        b+=path(route,'#0c3836',7)+path(route,col,3)+path(route,'white',5,f'class="rescue" style="animation-delay:-{i*1.7}s"')
        b+=f'<g transform="translate({x} {y})">'+dot(0,0,12,col,'class="ping"')+dot(0,0,6,col,'stroke="white" stroke-width="2"')+'</g>'
    return b+'</g>','''.streets{animation:pan 10s ease-in-out infinite alternate}@keyframes pan{from{transform:translate(-50px,25px)}to{transform:translate(24px,-12px)}}
    .rescue{stroke-dasharray:21 500;animation:dispatch 3.8s linear infinite}@keyframes dispatch{to{stroke-dashoffset:-521}}
    .ping{animation:ping 2s infinite}@keyframes ping{from{opacity:.6;transform:scale(.4)}to{opacity:0;transform:scale(3.8)}}'''

def rhythm():
    b=''
    for j in range(0,1000,24):
        b+=path(f'M{j} 0v260','#702542',.7)
    for j in range(0,260,24):
        b+=path(f'M0 {j}h1000','#702542',.7)
    d='M0 127'+(' h46q20-28 34 0h12l8 16 12-106 14 160 11-70h20q20-42 45 0h48'*6)
    b+='<g class="beats">'
    for i in range(11):
        b+=path(d,['#fff7d1','#ff466a','#fd487a','#ff7948'][i%4],1.2 if i else 3,f'transform="translate({i*2} {i*4})" opacity="{1/(i*.55+1):.2f}"')
    b+=path(d,'#fffec2',5,'class="systole"')
    return b+'</g>','.beats{animation:beats 2.3s linear infinite}@keyframes beats{to{transform:translateX(-250px)}}.systole{stroke-dasharray:95 510;animation:systole 2s linear infinite}@keyframes systole{to{stroke-dashoffset:-605}}'

def network():
    b=gradient('fiber',['#7f5cff','#ee71f6','#ffc7dc','#57effa'])
    for j in range(27):
        y=j*12-28
        d=f'M415 {y}C632 {y} 667 {355-y*1.7} 782 127S905 {y} 1040 {y}'
        b+=path(d,'url(#fiber)',1.7,'opacity=".66"')
        b+=path(d,'white',2.8,f'class="fibers" style="animation-delay:-{j*.227:.2f}s"')
    b+='<g transform="translate(782 127)"><g class="geodesic">'
    for j in range(12):
        b+=f'<ellipse rx="102" ry="46" transform="rotate({j*15})" fill="none" stroke="#f2c2ff" stroke-width="1.4"/>'
        b+=dot(round(102*cos(j*pi/6)),round(102*sin(j*pi/6)),4,'#fff7fa')
    b+=dot(0,0,35,'#2b0c45','stroke="#fff8f0" stroke-width="2"')+text(-18,9,'[1]',22,'#fff8f0')
    return b+'</g></g>','.fibers{stroke-dasharray:24 894;animation:search 3.8s linear infinite}@keyframes search{to{stroke-dashoffset:-918}}.geodesic{animation:mesh 4s ease-in-out infinite alternate}@keyframes mesh{from{transform:scale(.72) rotate(-18deg)}to{transform:scale(1.15) rotate(18deg)}}'

def dns():
    b=gradient('earth',['#143a59','#125366','#10acac','#bdffee'],True)
    b+='<g transform="translate(785 141) rotate(-18)"><circle r="159" fill="url(#earth)"/>'
    b+='<g class="longitude">'
    r=random.Random(18)
    for i in range(1820):
        a,v=r.uniform(-pi,pi),r.uniform(-pi/2,pi/2)
        if sin(a*5+v*4)+sin(v*7)+cos(11*a-v*3)+.4*sin(32*a)<.2:continue
        b+=dot(round(158*sin(a)*cos(v)),round(158*sin(v)),1.7,'#9cf5d1')
    b+='</g>'
    for i in range(3):
        b+=f'<g transform="rotate({i*38-30})"><ellipse rx="230" ry="80" stroke="#afffd8" stroke-opacity=".6" fill="none"/><ellipse class="resolve" rx="230" ry="80" stroke="{[gold,paper,mint][i]}" stroke-width="6" stroke-linecap="round" style="animation-delay:-{i*1.7}s" fill="none" pathLength="100"/></g>'
    return b+'</g>','.longitude{animation:earth 55s linear infinite}@keyframes earth{to{transform:rotate(360deg)}}.resolve{stroke-dasharray:1 99;animation:query 5s linear infinite}@keyframes query{to{stroke-dashoffset:-100}}'

def reliability():
    """Branching trial paths, with animated marks tracing different outcomes."""
    b=gradient('trial',['#ffd694','#ff8753','#fc426b'])
    for j in range(8):
        y=16+32*j
        a=64+128*(j//4)
        mid=32+64*(j//2)
        d=f'M490 128C576 128 568 {a} 636 {a}S700 {mid} 758 {mid}S830 {y} 895 {y}H946'
        b+=path(d,'url(#trial)',2,'opacity=".78"')
        b+=path(d,'#fff6c1',4,f'class="trials" style="animation-delay:-{j*.36}s"')
        b+=dot(946,y,7,'#ffab68' if j%3 else '#ff586b')
    for x,n in [(636,2),(758,4)]:
        for j in range(n):
            y=(j+.5)*256/n
            b+=dot(x,y,11,'#471831','stroke="#ffb578" stroke-width="2"')+dot(x,y,4,'#fff2cb')
    return b,'.trials{stroke-dasharray:28 560;animation:trial 3.2s linear infinite}@keyframes trial{to{stroke-dashoffset:-588}}'

def project(slug,name):
    book={
    'agentbreak':(reliability,'#2b0e20','#78233a','#ffba78','AGENT RELIABILITY'),
    'aeropulse':(turbine,'#05223a','#087b9e','#7ae8ff','ENGINE PROGNOSTICS'),
    'aresatlas':(planet,'#280e20','#631d26','#ffab72','MARS NAVIGATION'),
    'ResQGrid':(dispatch,'#052626','#185144',gold,'DISASTER RESPONSE'),
    'rhythmscope':(rhythm,'#310d23','#63162e','#ff91a6','ECG CLASSIFICATION'),
    'pulsedesk-ai':(network,'#200d3d','#50207d','#ebb0ff','KNOWLEDGE RETRIEVAL'),
    'dns-resolution-tracer':(dns,'#032333','#054c52',mint,'NETWORKING')}
    fn,bg,end,accent,label=book[slug]
    piece,css=fn()
    uid=slug.replace('-','')
    b=gradient(uid+'bg',[bg,end])+gradient(uid+'edge',[bg,bg,bg+'fa',bg+'00'])
    b+=f'<rect width="1000" height="256" fill="url(#{uid}bg)"/>'
    r=random.Random(name)
    for _ in range(95):
        b+=dot(r.randrange(390,1000),r.randrange(256),r.choice([.6,1,1.3]),accent,'opacity=".55"')
    b+=piece+f'<rect width="655" height="256" fill="url(#{uid}edge)"/>'
    b+=text(38,72,label,21,accent)
    if slug=='dns-resolution-tracer':
        b+=lettering(name,34,151,535,paper)
    else:
        b+=lettering(name,34,157,min(len(name)*39,451),paper)
    b+=path('M40 202h55m-10-10 10 10-10 10',accent,3)
    b+=text(115,209,'VIEW SOURCE',18,accent)
    return svg(256,name,b,css)
def stats(index,days):
    from collections import Counter
    counts=Counter(v for v in index.values() if v)
    streak=best=0
    for n in days.values():
        streak=streak+1 if n else 0
        best=max(best,streak)
    b=f'<rect width="1000" height="230" fill="{black}"/>'
    for j,(v,k) in enumerate([(len(index),'Repositories'),(sum(days.values()),'Contributions'),(sum(n>0 for n in days.values()),'Active days'),(best,'Best streak (d)')]):
        b+=text(24+249*j,71,str(v),58,[mint,gold,red,'#bc9af9'][j])+text(24+249*j,109,k,22,'#bdc4ca')
    x=24
    for j,(lang,n) in enumerate(counts.most_common()):
        w=952*n/sum(counts.values())
        b+=f'<rect x="{x:.2f}" y="146" width="{max(1,w-3):.2f}" height="14" fill="{[mint,gold,red,"#af95ff","#46c7fa"][j%5]}"/>'
        x+=w
    b+='<path class="meter" d="M24 153H976" stroke="white" stroke-width="14" stroke-dasharray="30 980" opacity=".55"/>'
    b+=text(24,205,' · '.join(f'{lang} {n}' for lang,n in counts.most_common(5)),min(22,1500/max(1,len(' · '.join(f'{lang} {n}' for lang,n in counts.most_common(5))))),paper)
    return svg(230,'Public repository languages and activity',b,'.meter{animation:meter 6s linear infinite}@keyframes meter{to{stroke-dashoffset:-1010}}'),best,counts

def history(days):
    start=date.fromisoformat(min(days))
    offset=(start.weekday()+1)%7
    b=f'<rect width="1000" height="253" fill="{black}"/>'
    colors=['#18334a','#338593','#50ecce','#ffda76','#ff7952']
    flashes=""
    for i,(day,count) in enumerate(days.items()):
        week,row=divmod(i+offset,7)
        x=24+18*week
        if day.endswith('-01') and week<51:
            b+=text(x,30,date.fromisoformat(day).strftime('%b'),17,paper)
        c=colors[sum(count>=v for v in [1,3,5,8])]
        b+=f'<rect x="{x}" y="{43+18*row}" width="15" height="15" rx="3" fill="{c}"><title>{day} · {count}</title></rect>'
        if count:
            delay=(x+30)/88.75-4-16
            flashes+=f'<rect class="flash" x="{x}" y="{43+18*row}" width="15" height="15" rx="3" fill="white" opacity="0" style="animation-delay:{delay:.3f}s"/>'
    b+=flashes
    b+='<path d="M0 204H1000M0 208H1000" stroke="#939797" stroke-width="2"/>'
    b+='<g class="express" transform="translate(630 0)"><rect x="0" y="41" width="19" height="128" fill="white" opacity=".13"/>'
    b+='<g transform="translate(-70 186) scale(1.5)">'+train()+'</g></g>'
    b+=text(24,240,'SUN – SAT   /   ONE COLUMN PER WEEK',16,paper)
    for j,label in enumerate(['0','1–2','3–4','5–7','8+']):
        b+=f'<rect x="{605+j*77}" y="227" width="14" height="14" fill="{colors[j]}"/>'+text(625+j*77,240,label,16,paper)
    return svg(253,'Daily GitHub contributions by week',b,'.flash{animation:light 16s linear infinite}@keyframes light{0%{opacity:.9}5%,100%{opacity:0}}.express{animation:rail 16s linear -4s infinite}@keyframes rail{from{transform:translateX(-30px)}to{transform:translateX(1390px)}}')


def footer():
    b='<rect width="1000" height="90" fill="#061928"/>'
    for j in range(114):
        h=round(7+16*abs(sin(j*.36))+9*cos(j*.71))
        b+=path(f'M{10+j*8} {45-h}v{2*h}',[mint,gold,red,'#af95ff'][j//30],4,f'class="equalizer" style="animation-delay:-{j*.137:.3f}s;animation-duration:{1.3+.3*cos(j):.2f}s"')
    b+=text(944,55,'10',30,paper)
    b+='<g transform="translate(493 45)"><g class="wax">'+dot(0,0,44,'#080c1d','stroke="#9ce4e8"')+''.join(dot(0,0,i,'none','stroke="#344755" stroke-width=".8"') for i in range(17,43,3))+'<path d="M0 0L-16 -39 9 -42Z M0 0L16 39 -9 42Z" fill="white" opacity=".22"/>'+dot(0,0,15,red)+dot(0,0,3,black)+'</g></g>'
    return svg(90,'Vinyl and equalizer',b,'.wax{animation:vinyl 4s linear infinite}@keyframes vinyl{to{transform:rotate(360deg)}}.equalizer{transform-origin:0 45px;animation:mix 1s infinite alternate ease-in-out}@keyframes mix{from{transform:scaleY(.2)}to{transform:scaleY(1.24)}}')
