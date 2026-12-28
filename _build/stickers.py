import base64,math,io,sys,os
from PIL import Image
from playwright.sync_api import sync_playwright
def f(p): return base64.b64encode(open('node_modules/@fontsource/'+p,'rb').read()).decode()
FONTS=''.join(f"@font-face{{font-family:{n};src:url(data:font/woff2;base64,{f(p)})}}" for n,p in
 [('Lil','lilita-one/files/lilita-one-latin-400-normal.woff2'),('Pac','pacifico/files/pacifico-latin-400-normal.woff2'),('Bow','bowlby-one/files/bowlby-one-latin-400-normal.woff2')])
G,C,Y,K,W,P,B='#0b7a5b','#ff6b4a','#ffc93c','#1d2b28','#ffffff','#f7a8c4','#3c6df0'
N=16;S=500
sin=lambda t,k=1,p=0: math.sin(2*math.pi*(k*t+p))
def text(x,y,s,size,font,fill,out=K,ow=12,extra=''):
    return f'<text x="{x}" y="{y}" text-anchor="middle" font-family="{font}" font-size="{size}" fill="{fill}" stroke="{out}" stroke-width="{ow}" stroke-linejoin="round" paint-order="stroke" {extra}>{s}</text>'
def g(inner,tx=0,ty=0,r=0,sc=1,cx=250,cy=250):
    return f'<g transform="translate({tx} {ty}) rotate({r} {cx} {cy}) translate({cx} {cy}) scale({sc}) translate({-cx} {-cy})">{inner}</g>'
def tag(y,fill=K,bg=W): # small site line on a pill
    return f'<rect x="138" y="{y-23}" width="224" height="33" rx="16.5" fill="{bg}"/><text x="250" y="{y}" text-anchor="middle" font-family="Lil" font-size="22" letter-spacing=".5" fill="{fill}">shopphotokit.net</text>'
def star(cx,cy,R,r,n,fill,rot=0,sw=8,st=K):
    p=' '.join(f"{cx+(R if i%2==0 else r)*math.cos(math.pi*i/n+rot):.1f},{cy+(R if i%2==0 else r)*math.sin(math.pi*i/n+rot):.1f}" for i in range(2*n))
    return f'<polygon points="{p}" fill="{fill}" stroke="{st}" stroke-width="{sw}" stroke-linejoin="round"/>'
def spark(x,y,s,fill=Y): 
    s=max(s,.01);return f'<path transform="translate({x} {y}) scale({s})" d="M0-30C4-8 8-4 30 0C8 4 4 8 0 30C-4 8-8 4-30 0C-8-4-4-8 0-30Z" fill="{fill}" stroke="{K}" stroke-width="5" stroke-linejoin="round"/>'
def heart(x,y,s,fill=C,sw=8):
    return f'<path transform="translate({x} {y}) scale({s})" d="M0 45C-70 0-55-50-25-50C-10-50 0-38 0-28C0-38 10-50 25-50C55-50 70 0 0 45Z" fill="{fill}" stroke="{K}" stroke-width="{sw/s}" stroke-linejoin="round"/>'
def box(cx,cy,w,h,lid=0,fill='#d9a066'):
    x,y=cx-w/2,cy-h/2
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{fill}" stroke="{K}" stroke-width="9"/><rect x="{cx-24}" y="{y}" width="48" height="{h}" fill="#f0cf9b" stroke="{K}" stroke-width="6"/>'
            f'<g transform="translate(0 {-lid})"><rect x="{x-14}" y="{y-38}" width="{w+28}" height="46" rx="8" fill="#e8b67c" stroke="{K}" stroke-width="9"/></g>')
pulse=lambda t,a=.05,k=1:1+a*sin(t,k)
D={}
def st(name): 
    def d(fn): D[name]=fn; return fn
    return d
@st('new-in-shop')
def _(t): return star(250,235,215,180,14,Y,2*math.pi*t/14)+g(text(250,205,'NEW',120,'Bow',W,ow=20)+text(250,292,'in shop',76,'Pac',C,W,0)+tag(358),r=3*sin(t),cy=235)
@st('just-listed')
def _(t): return g(f'<path d="M60 150H400L460 250L400 350H60Z" fill="{G}" stroke="{K}" stroke-width="12" stroke-linejoin="round"/><circle cx="410" cy="250" r="17" fill="{W}" stroke="{K}" stroke-width="8"/>'+text(222,232,'JUST',86,'Lil',Y,ow=0)+text(222,316,'LISTED',86,'Lil',W,ow=0),r=6*sin(t),cx=440)+tag(405)
@st('handmade')
def _(t): return g(heart(250,150,2*pulse(t,.08,2)/1.0),0,0)+text(250,310,'Handmade',104,'Pac',W,K,24)+tag(385)
@st('small-biz')
def _(t):
    aw=''.join(f'<path d="M{90+i*64} 130h64v70a32 32 0 0 1-64 0z" fill="{[C,W][i%2]}" stroke="{K}" stroke-width="8"/>' for i in range(5))
    return g(aw,ty=5*sin(t))+f'<rect x="106" y="238" width="288" height="152" rx="10" fill="{Y}" stroke="{K}" stroke-width="10"/>'+text(250,306,'SMALL',62,'Bow',G,ow=0)+text(250,372,'BIZ',66,'Bow',K,ow=0)+tag(430)
@st('order-packed')
def _(t): return g(box(250,190,210,150,lid=max(0,46*sin(t)))+heart(250,195,.55),0,10)+text(250,350,'ORDER PACKED',66,'Lil',Y,ow=18)+tag(405)
@st('shipped')
def _(t):
    dx=14*sin(t);l=''.join(f'<path d="M{30+i*12} {190+i*38}h{60+20*sin(t,2,i/3):.0f}" stroke="{C}" stroke-width="12" stroke-linecap="round"/>' for i in range(3))
    return l+g(box(285,215,170,120),tx=dx,ty=-6*abs(sin(t)))+text(250,372,'Shipped!',96,'Pac',W,K,22)+tag(462)
@st('sold-out')
def _(t): 
    k=1.25-.25*min(1,t*5) if t<.2 else 1
    return g(f'<rect x="40" y="165" width="420" height="160" rx="18" fill="{W}" stroke="{C}" stroke-width="16"/>'+text(250,272,'SOLD OUT',70,'Bow',C,ow=0),r=-9,sc=k*.93)+tag(410)
@st('back-in-stock')
def _(t): 
    a=t*360;ar=''.join(f'<g transform="rotate({a+i*180:.1f} 250 235)"><path d="M250 45A190 190 0 0 1 428 168" fill="none" stroke="{K}" stroke-width="40" stroke-linecap="round"/><path d="M250 45A190 190 0 0 1 428 168" fill="none" stroke="{B}" stroke-width="22" stroke-linecap="round"/><path d="M392 172L446 214L462 146Z" fill="{B}" stroke="{K}" stroke-width="9" stroke-linejoin="round"/></g>' for i in range(2))
    return ar+text(250,220,'BACK',100,'Lil',Y,ow=20)+text(250,298,'in stock',74,'Lil',W,ow=18)+tag(470)
@st('new-arrivals')
def _(t): return text(250,190,'New',120,'Pac',Y,K,24)+text(250,300,'ARRIVALS',94,'Lil',W,ow=20)+''.join(spark(x,y,max(.05,.9+.6*sin(t,1,p))) for x,y,p in[(80,130,0),(425,110,.33),(410,365,.66),(75,350,.5)])+tag(375)
@st('sale')
def _(t): return star(250,235,220,165,12,C if t%.5<.25 else P,0,10)+g(text(250,275,'SALE',128,'Bow',W,ow=22),sc=pulse(t,.05,2),cy=235)+tag(335)
@st('thank-you')
def _(t): return ''.join(heart(100+i*100,120-14*sin(t,1,i/4),.62,[C,Y,P,G][i]) for i in range(4))+g(text(250,270,'Thank you',100,'Pac',W,K,24)+text(250,345,'for your order',52,'Lil',Y,ow=16),r=1.5*sin(t))+tag(405)
@st('last-one')
def _(t): 
    h=g(f'<path d="M250 235V135" stroke="{K}" stroke-width="13" stroke-linecap="round"/>',r=t*360,cy=235-55+0) 
    c=f'<circle cx="250" cy="150" r="92" fill="{W}" stroke="{K}" stroke-width="13"/><g transform="rotate({t*360:.1f} 250 150)"><path d="M250 150V86" stroke="{C}" stroke-width="12" stroke-linecap="round"/></g><path d="M250 150H292" stroke="{K}" stroke-width="12" stroke-linecap="round"/><circle cx="250" cy="150" r="10" fill="{K}"/>'
    return g(c,tx=4*sin(t,4))+text(250,345,'LAST ONE!',94,'Lil',C,W,22)+tag(405)
@st('coming-soon')
def _(t): return g(text(250,195,'Coming',112,'Pac',P,K,24)+text(250,300,'SOON',108,'Bow',W,ow=22))+''.join(f'<circle cx="{190+i*60}" cy="{350-18*max(0,sin(t,1,-i/6)):.1f}" r="17" fill="{Y}" stroke="{K}" stroke-width="8"/>' for i in range(3))+tag(420)
@st('made-to-order')
def _(t): 
    s=f'<g transform="rotate({-20*abs(sin(t)):.1f} 250 135)"><path d="M250 135L385 95" stroke="{K}" stroke-width="22" stroke-linecap="round"/><path d="M250 135L385 95" stroke="#cfd8d6" stroke-width="9" stroke-linecap="round"/><circle cx="190" cy="155" r="33" fill="none" stroke="{K}" stroke-width="24"/><circle cx="190" cy="155" r="33" fill="none" stroke="{C}" stroke-width="11"/><path d="M222 144L250 135" stroke="{K}" stroke-width="18"/></g>'
    s2=s.replace('rotate(-','rotate(').replace('cy="155"','cy="115"').replace('385 95','385 175').replace('222 144','222 126')
    return s+s2+text(250,285,'MADE',98,'Lil',W,ow=20)+text(250,360,'to order',70,'Pac',Y,K,20)+tag(425)
@st('restocked')
def _(t):
    o=''
    for i,(x,y) in enumerate([(170,215),(330,215),(250,122)]):
        q=min(1,max(0,(t*1.6-i*.3)/.22)); dy=-(1-q)*(y+60)
        o+=f'<g transform="translate(0 {dy:.0f})"><rect x="{x-72}" y="{y-42}" width="144" height="88" rx="8" fill="#e0a970" stroke="{K}" stroke-width="9"/><path d="M{x} {y-42}v30" stroke="{K}" stroke-width="22"/><path d="M{x} {y-40}v26" stroke="#f0cf9b" stroke-width="11"/></g>'
    return o+text(250,348,'RESTOCKED',84,'Lil',Y,ow=20)+tag(405)
@st('link-in-bio')
def _(t): return g(f'<rect x="45" y="170" width="410" height="125" rx="62" fill="{B}" stroke="{K}" stroke-width="12"/>'+text(250,254,'link in bio',74,'Lil',W,ow=0),sc=pulse(t,.03,1),cy=232)+g(f'<path d="M250 70V120M222 98L250 70L278 98" fill="none" stroke="{K}" stroke-width="30" stroke-linecap="round" stroke-linejoin="round"/><path d="M250 70V120M222 98L250 70L278 98" fill="none" stroke="{Y}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>',ty=12*sin(t,2))+tag(350)
def main():
    os.makedirs('out',exist_ok=True);only=sys.argv[1:]
    with sync_playwright() as p:
        b=p.chromium.launch();pg=b.new_page(viewport=dict(width=S,height=S))
        pg.set_content(f'<style>{FONTS}body{{margin:0;background:transparent}}</style><div id=a></div><span style="font-family:Lil">a</span><span style="font-family:Pac">a</span><span style="font-family:Bow">a</span>');pg.evaluate('document.fonts.ready')
        pg.evaluate("document.querySelectorAll('span').forEach(e=>e.remove())")
        for n,fn in D.items():
            if only and n not in only: continue
            fr=[]
            for i in range(N):
                pg.evaluate('s=>document.getElementById("a").innerHTML=s',f'<svg width="{S}" height="{S}" viewBox="0 0 500 500" style="display:block">{fn(i/N)}</svg>')
                fr.append(Image.open(io.BytesIO(pg.screenshot(omit_background=True))).convert('RGBA'))
            # crop to common bbox
            bb=[im.getchannel('A').point(lambda a:255 if a>127 else 0).getbbox() for im in fr]
            bb=(max(0,min(x[0] for x in bb)-12),max(0,min(x[1] for x in bb)-12),min(S,max(x[2] for x in bb)+12),min(S,max(x[3] for x in bb)+12))
            fr=[im.crop(bb) for im in fr]
            sheet=Image.new('RGB',(fr[0].width,fr[0].height*4));[sheet.paste(fr[k*4].convert('RGB'),(0,k*fr[0].height)) for k in range(4)]
            pal=sheet.quantize(63,method=Image.Quantize.MEDIANCUT,dither=0)
            out=[]
            for im in fr:
                q=im.convert('RGB').quantize(palette=pal,dither=0);px=Image.new('P',im.size,63);pl=pal.getpalette()[:189]+[0,0,0];px.putpalette(pl)
                px.paste(q,mask=im.getchannel('A').point(lambda a:255 if a>127 else 0));out.append(px)
            out[0].save(f'out/{n}.gif',save_all=True,append_images=out[1:],duration=80,loop=0,transparency=63,disposal=2,optimize=False)
            a=fr[0].getchannel('A').histogram();tr=sum(a[:128])/(fr[0].width*fr[0].height)
            print(n,fr[0].size,f'{tr:.0%} clear',os.path.getsize(f'out/{n}.gif')//1024,'KB')
        b.close()
main()
