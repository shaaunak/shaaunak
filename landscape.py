"""Paint the separate sky, terrain, water and foreground layers. No network assets."""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from pathlib import Path
import random, math
folder=Path('data/art')
def reset():
    global rand,r
    rand=np.random.default_rng(73)
    r=random.Random(74)
def noise(w,h,sx,sy=None):
    a=rand.normal(size=(int(h/(sy or sx))+2,int(w/sx)+2)).astype('float32')
    return np.array(Image.fromarray(a).resize((w,h),Image.Resampling.BICUBIC))
def ramp(x,colors):
    return np.stack([np.interp(x,np.linspace(0,1,len(colors)),c) for c in zip(*colors)],axis=-1)
def image(a):
    return Image.fromarray(np.uint8(a.clip(0,255)))
def save(im,name,quality=87):
    im.save(folder/(name+'.webp'),quality=quality,method=5)
def backdrop():
    reset()
    w,h=2000,1000
    y,x=np.mgrid[0:h,0:w]
    d=np.hypot(x-1520,y-328)
    clouds=sum(noise(w,h,s*5,s)*s**.44 for s in (2,6,15,45,120))/11
    t=y/680+.017*clouds
    sky=ramp(t,[(4,10,30),(8,23,46),(13,54,77),(30,123,142),(238,158,132),(255,177,96)])
    sky+=np.maximum(clouds-.15,0)[:,:,None]*np.minimum(1,y/590)[:,:,None]*[24,15,19]
    sky+=np.exp(-d[:,:,None]/216)*[255,87,40]
    sky+=np.exp(-abs(d[:,:,None]-179)/42)*[98,34,5]
    sky*=1-(np.exp(-((x-280)/595)**2-((y-340)/330)**2)*.67)[:,:,None]
    sky+=rand.normal(0,2.5,(h,w,1))
    im=image(sky)
    dr=ImageDraw.Draw(im)
    for i in range(1350):
        a,b=r.randrange(w),r.randrange(480)
        l=r.choice([1,1,1,1,2])
        if r.random()<(1-b/600):
            dr.ellipse((a,b,a+l,b+l),r.choice(['#3b8194','#7fb6c4','#fffac1','#7691ad']))
    save(im.crop((0,0,2000,670)),'sky',83)
    sun=image(ramp((y[:360,:360]/360),[(255,244,164),(255,182,93),(255,78,80)])+rand.normal(0,4,(360,360,1)))
    sun.putalpha(image((np.hypot(x[:360,:360]-180,y[:360,:360]-180)<180)*255))
    save(sun,'sun')
    im.paste(sun,(1340,148),sun)
    # Each range is a perspective projection of a ridged height field. The snow
    # line depends on elevation and surface slope. Occlusion comes from drawing
    # depth slices back to front.
    terrain=Image.new('RGBA',(w,h))
    for n,anchors in enumerate([
        [469,520,558,570,566,510,422,486,457,317,395,254,326,472,317,360,189,352],
        [535,557,633,580,622,568,511,450,520,340,428,251,117,301,372,467,409,317],
        [349,485,514,606,638,651,629,578,563,608,484,553,477,399,459,296,393,251]]):
        z=620
        ridge=np.interp(np.arange(w),np.linspace(0,w,len(anchors)),anchors)
        X=np.arange(w)[None,:]
        Z=np.arange(z)[:,None]
        bumps=sum(abs(noise(w,z,k,k*1.5))*k**.87 for k in (150,80,39,18,9,4,2))
        field=ridge+Z*.83+.88*bumps-72
        field+=12*np.sin(X/47+Z/131)+10*np.cos(X/33-Z/55)
        dz,dx=np.gradient(field)
        light=(dx*.92-dz*.25)/(np.sqrt(dx**2+dz**2+1))
        light*=(1 if n==1 else -1)
        snow=field+48*abs(dx)+noise(w,z,10)*12<530-36*n
        light=np.clip(light*.5+.5,0,1)
        rocks=ramp(light,[(7,19,43),(16,43,69),(28,66,86),(109,82,98),(231,133,88)])
        ice=ramp(light,[(24,54,99),(44,106,145),(131,185,193),(255,206,143),(255,251,205)])
        col=np.where(snow[:,:,None],ice,rocks)
        mist=np.clip((field-320)/410,0,1)*(.8-n*.30)+(.2 if n==0 else 0)
        col=col*(1-mist[:,:,None])+mist[:,:,None]*([242,146,122] if n==0 else [45,127,146])
        if n==2:col*=.59
        out=np.zeros((h,w,4),np.uint8)
        for j in range(z-1,-1,-1):
            yy=field[j].astype(int)
            for k in range(6):
                ok=(yy+k<703)&(yy+k>=0)
                out[yy[ok]+k,X[0,ok],:3]=col[j,ok]
                out[yy[ok]+k,X[0,ok],3]=255
        terrain.alpha_composite(Image.fromarray(out))
    dr=ImageDraw.Draw(terrain)
    for i in range(3600):
        a=r.randrange(w)
        b=700-int(103*abs(math.cos(a/720))**4+30*math.sin(a/76)+23*math.cos(a/277)+r.randrange(12))
        b=min(b,699)
        dr.line((a,b,a,703),'#103448',2)
        dr.polygon([(a-4,b+5),(a,b-r.randrange(3,20)),(a+4,b+5)],'#103448')
    # Warm settlement lights on both sides of the valley.
    for cx in [182,435,553,1450,1538,1790]:
        for _ in range(88):
            a=int(r.gauss(cx,56)); b=int(689-9*math.sin(a/63)-r.expovariate(.09))
            dr.rectangle((a,b,a+r.randrange(1,6),b+r.randrange(1,4)),r.choice(['#ffd78a','#ff9268','#eb7051','#ffb147']))
    combined=Image.alpha_composite(im.convert('RGBA'),terrain)
    ref=np.array(combined)[:,:,:3].astype(float)
    yy,xx=np.mgrid[:297,:w]
    wind=noise(w,297,46,2)+noise(w,297,117,3)
    row=(702-yy*1.66+wind*(yy*.17+5)).astype(int).clip(0,702)
    lake=ref[row,(xx+wind*13).astype(int).clip(0,w-1)]*.63
    lake+=np.exp(-((xx-1520+wind*35)/92)**2)[:,:,None]*[115,53,16]
    lake+=np.clip(1-yy/290,0,1)[:,:,None]*[0,33,42]
    lake+=wind[:,:,None]*[4,10,12]
    terrain.paste(image(lake),(0,703))
    save(terrain.crop((0,0,w,h)),'range',88)
    front=Image.new('RGBA',(w,520))
    draw=ImageDraw.Draw(front)
    for i in range(150):
        a=r.randrange(w)
        base=563-145*abs(math.cos(a/630))**6+25*math.sin(a/88)
        size=(.15+abs(math.cos(a/630))**10)*r.uniform(60,385)
        if a>1600:size*=.67
        b=base-size
        c=r.choice(['#041524','#061526','#071628','#07111f'])
        draw.line((a,b,a,560),c,max(1,int(size/47)))
        for j in range(1,90):
            f=j/90
            length=size*(f**.62)*r.uniform(.05,.21)
            side=(-1)**j
            t=b+size*f
            draw.polygon([(a,t-size*.09),(a+length*side,t+length*.4),(a,t)],c)
            for k in range(4):
                px=a+length*side*k/4
                draw.line((px,t+length*.1,px+length*side*.25,t+length*r.uniform(.24,.49)),c,2)
    draw.polygon([(0,375),(245,498),(545,520),(1300,525),(1750,490),(2000,394),(2000,520),(0,520)],"#061424")
    save(front,'pines',90)
if __name__=='__main__':backdrop()

def lights():
    reset()
    w,h=2900,490
    y,x=np.mgrid[:h,:w]
    curve=155+92*np.sin(x/350)+33*np.sin(x/116)+50*np.cos(x/217)
    u=x+84*np.sin(x/150)+.32*y
    ripple= .65+.25*np.sin(u/9)+.11*np.cos(u/2)+.27*np.sin(u/31)
    a=(y-curve)
    glow=np.exp(-abs(a)/np.where(a>0,21,93))*.72+np.exp(-abs(a)/67)*.25
    intensity=glow*np.clip(ripple,.12,1)*np.maximum(0,1-(y/470)**6)
    rgb=ramp(.5+.4*np.sin(x/410)+.08*np.sin(x/64),[(40,116,255),(17,232,222),(84,255,165),(246,255,151)])
    im=image(rgb)
    im.putalpha(image(intensity*221))
    save(im.resize((1850,260),Image.Resampling.LANCZOS),'aurora',83)
if __name__=='__main__':lights()

def mars():
    reset()
    w,h=880,880
    y,x=np.mgrid[-1:1:880j,-1:1:880j]
    z=np.sqrt(np.maximum(0,1-x*x-y*y))
    field=sum(noise(w,h,k*1.6,k)*k**.42 for k in (2,4,8,18,40,90,180))/14
    for i in range(210):
        a,b=r.randrange(w),r.randrange(h)
        radius=int(2+r.random()**5*43)
        ymin,ymax=max(0,b-radius*2),b+2*radius
        xmin,xmax=max(0,a-radius*2),a+2*radius
        xx,yy=np.meshgrid(np.arange(xmin,min(w,xmax)),np.arange(ymin,min(h,ymax)))
        d=np.hypot(xx-a,yy-b)/radius
        field[ymin:ymax,xmin:xmax]+=(np.exp(-((d-1)*6)**2)-np.exp(-d*d*2))*.46
    dy,dx=np.gradient(field)
    tone=np.clip(.52+field*.32+(dy+dx)*.6+rand.normal(0,.045,x.shape),0,1)
    rgb=ramp(tone,[(79,22,28),(151,47,28),(222,88,40),(255,153,76),(255,211,139)])
    m=image(rgb)
    m.putalpha(image((z>0)*255))
    save(m,'mars',82)
    rgb=np.zeros((880,880,4))
    a=np.clip(.12-x*.78-y*.7+z*.1,0,1)
    rgb[:,:,:3]=np.where((a>.8)[:,:,None],[255,219,135],[17,6,22])
    rgb[:,:,3]=np.where(a>.8,(a-.8)*2,np.maximum(0,1-a/.8)**1.4)*250
    rgb[z==0]=0
    save(image(rgb),'shadow',90)

def city():
    reset()
    im=Image.new('RGB',(1560,780),'#092f31')
    d=ImageDraw.Draw(im)
    for q in range(-25,40):
        for sign in (-1,1):
            d.line((0,46*q,1560,46*q+sign*780),'#1f5d54',3)
    for row in range(-1,22):
        for col in range(-2,20):
            x=col*92+46*(row%2)
            y=row*46
            if r.random()<.13:continue
            height=int(8+r.random()**3*165)
            if 5<col<14 and row>10:height=int(height*.42)
            size=r.randrange(21,40)
            t=y-height
            c=r.choice(['#276259','#225751','#348071','#396e60'])
            d.polygon([(x-size,t),(x,t+size//2),(x,y+size//2),(x-size,y)],'#102b32')
            d.polygon([(x+size,t),(x,t+size//2),(x,y+size//2),(x+size,y)],'#194343')
            d.polygon([(x-size,t),(x,t-size//2),(x+size,t),(x,t+size//2)],c,outline='#61ae92')
            for j in range(7,height-2,10):
                for i in range(-size+5,size-4,7):
                    if r.random()>.48:continue
                    ty=t+j+(size-abs(i))//2
                    d.line((x+i,ty,x+i+3,ty),r.choice(['#93c6a5','#568979','#fdd98d']),2)
    save(im,'city',90)

if __name__=='__main__':
    mars()
    city()
