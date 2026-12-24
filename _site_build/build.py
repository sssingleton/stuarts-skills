"""Build skill pages + animated share images from index.html cards and content.json.
Run from _site_build/:  python3 build.py   (needs pillow, fonttools, brotli, ffmpeg, npm fonts)"""
import json, re, html, zipfile, subprocess, tempfile, math, pathlib, shutil
from PIL import Image, ImageDraw, ImageFont
from fontTools.ttLib import TTFont

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
SITE = "https://skills.stuartsingleton.com"
V = "v1"   # bump when a share image changes: chat apps cache by URL
C = json.loads((HERE/"content.json").read_text())
INDEX = (ROOT/"index.html").read_text()

ROOF = {"brain":"#7048a0","mind":"#3890f8","think":"#d83838","dev":"#40a038","music":"#c07038"}
CATNAME = {"brain":"Knowledge & Memory","mind":"Focus & Mind","think":"Thinking & Strategy","dev":"Development","music":"Music Industry"}

def cards():
    out = []
    for m in re.finditer(r'<article class="card (\w+)"[^>]*>(.*?)</article>', INDEX, re.S):
        cat, b = m.group(1), m.group(2)
        get = lambda p: re.search(p, b, re.S).group(1)
        out.append(dict(cat=cat, slug=get(r'class="slug">([^<]+)'), size=get(r'class="size">([^<]+)'),
            title=html.unescape(re.sub('<[^>]+>', '', get(r'<h3 class="card-title">(.*?)</h3>'))),
            desc=get(r'<p class="card-desc">(.*?)</p>'), files=get(r'class="files">([^<]+)'),
            tags=re.findall(r'class="tag">([^<]+)', b)))
    return out

# ───────────── share art (drawn at 300x158, scaled 4x) ─────────────
FONTDIR = pathlib.Path(tempfile.mkdtemp())
def ttf(name):
    src = HERE/"node_modules"/"@fontsource"/name/"files"/f"{name}-latin-400-normal.woff2"
    f = TTFont(src); f.flavor = None; p = FONTDIR/f"{name}.ttf"; f.save(p); return str(p)
P2, VT = ttf("press-start-2p"), ttf("vt323")
def font(p, s): return ImageFont.truetype(p, s)
INK="#183018"; W,H=300,158

def wrap(text, f, width):
    lines=[""]
    for word in text.split():
        t=(lines[-1]+" "+word).strip()
        if f.getlength(t)<=width or not lines[-1]: lines[-1]=t
        else: lines.append(word)
    return lines

def background():
    im=Image.new("RGB",(W,H)); d=ImageDraw.Draw(im); d.fontmode="1"
    for y in range(H):
        d.line([(0,y),(W,y)], fill="#8ec8f0" if y<55 else "#a8d8f4" if y<85 else "#bfe4f7" if y<105 else "#d9eec3")
    d.ellipse([-30,112,130,200],fill="#9dd07d"); d.ellipse([150,116,340,205],fill="#8ac46c")
    for i,x in enumerate(range(4,W,23)):
        h=(16,13,19)[i%3]; top=137-h
        d.rectangle([x+3,132,x+5,137],fill="#7a4a22")
        d.rectangle([x,top,x+8,132],fill="#206020"); d.rectangle([x,top,x+8,top+1],fill="#40a038")
    d.rectangle([0,138,W,H],fill="#a0d070")
    for x in range(0,W,12): d.rectangle([x,139,x+5,H],fill="#b8e088")
    d.line([(0,138),(W,138)],fill="#7fae5c")
    return im

PAL={"C":"#2c3e70","S":"#d8a070","E":INK,"R":"#c04848","B":"#2c3e70","K":INK}
HEAD=['.CCC.','.SSE.','.SSS.','RRRRR','.RRR.']
def kid(d,x,y,frame,flip=False):
    rows=HEAD+(['.B.B.','.K.K.'] if frame==0 else ['.B.B.','K...K'])
    for j,row in enumerate(rows):
        for i,ch in enumerate(row[::-1] if flip else row):
            if ch in PAL: d.rectangle([x+i*3,y+j*3,x+i*3+2,y+j*3+2],fill=PAL[ch])

def frame(bg, spec, i, N):
    im=bg.copy(); d=ImageDraw.Draw(im); d.fontmode="1"
    # sun + cloud
    p = 3 if (i//6)%2 else 2
    d.rectangle([270-p,8-p,283+p,21+p],fill="#fff3b8"); d.rectangle([270,8,283,21],fill="#ffe98a")
    cx=262+int(4*math.sin(2*math.pi*i/N))
    for r in ([cx,34,cx+18,39],[cx+4,30,cx+12,34],[cx+12,32,cx+22,39]): d.rectangle(r,fill="#ffffff")
    # plaque (bumps when the kid lands)
    bump={17:3,18:4,19:2,20:1}.get(i,0)
    x0,y0,x1,y1=8,23+bump,262,130+bump
    d.rectangle([x0+4,y0+6,x1+4,y1+6],fill="#54804a")
    d.rectangle([x0,y0,x1,y1+3],fill=INK); d.rectangle([x0+1,y0+1,x1-1,y1+1],fill="#c0b8b0")
    d.rectangle([x0+1,y0+1,x1-1,y1-2],fill="#e8e0d8")
    d.polygon([(x0,y0),(x0+10,y0-9),(x1-10,y0-9),(x1,y0)],fill=spec["roof"],outline=INK)
    d.text((x0+10,y0+7),spec["eyebrow"],font=font(P2,8),fill=spec["roof"])
    # title with a shine sweep
    f=font(P2,16); lines=wrap(spec["title"],f,x1-x0-12)
    size=16
    if len(lines)>2 or any(f.getlength(l)>x1-x0-12 for l in lines): size=8; f=font(P2,8); lines=wrap(spec["title"],f,x1-x0-12)
    ty=y0+19
    mask=Image.new("1",(W,H)); md=ImageDraw.Draw(mask); md.fontmode="1"
    for n,l in enumerate(lines): md.text((x0+10,ty+n*(size+4)),l,font=f,fill=1)
    im.paste(Image.new("RGB",(W,H),INK),(0,0),mask)
    if 24<=i<40:
        sx=x0+(i-24)*18
        band=Image.new("1",(W,H)); ImageDraw.Draw(band).polygon([(sx,0),(sx+16,0),(sx-8,H),(sx-24,H)],fill=1)
        from PIL import ImageChops
        im.paste(Image.new("RGB",(W,H),"#e8a020"),(0,0),ImageChops.logical_and(mask,band))
    ty+=len(lines)*(size+4)+1
    vf=font(VT,16)
    for n,l in enumerate(wrap(spec["tag"],vf,x1-x0-12)[:2]): d.text((x0+10,ty+n*13),l,font=vf,fill="#385838")
    # footer pill
    pf=font(P2,8); label=spec["foot"]; lw=int(pf.getlength(label))
    d.rectangle([x0+10,y1-16,x0+18+lw,y1-3],fill="#306830",outline=INK)
    d.text((x0+15,y1-13),label,font=pf,fill="#ffffff")
    # url
    u="skills.stuartsingleton.com"; uf=font(VT,16); uw=int(uf.getlength(u))
    d.rectangle([8,142,16+uw,155],fill=INK); d.text((12,141),u,font=uf,fill="#ffffff")
    # kid: waits on the path, leaps onto the roof, hops, leaps back down
    ground=137-21; roof=23-9-21
    home=(270,ground); spot=(222,roof)
    def arc(a,b,t,h): return (a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t - h*4*t*(1-t))
    air=True
    if i<8: x,y=home; air=False
    elif i<17: x,y=arc(home,spot,(i-8)/9,22)
    elif i<34: x,y=spot; y+=bump; air=False; y-= (0,4,6,4)[(i-24)%4] if 24<=i<32 else 0
    elif i<44: x,y=arc(spot,home,(i-34)/10,26)
    else: x,y=home; air=False
    kid(d,int(x),max(-2,int(y)),1 if air else 0, flip=8<=i<34)
    # sparkle burst + banner
    if 17<=i<30:
        r=(i-17)*4+6
        for k in range(10):
            a=k*math.pi/5; sx=int(214+r*1.5*math.cos(a)); sy=int(22+r*math.sin(a))
            c="#ffe98a" if k%2 else "#ffffff"
            d.rectangle([sx-2,sy,sx+2,sy],fill=c); d.rectangle([sx,sy-2,sx,sy+2],fill=c)
    if 19<=i<40:
        t=spec["banner"]; bw=int(pf.getlength(t))+10; by=max(2,12-(i-19))
        bx=196-bw
        d.rectangle([bx,by,bx+bw,by+13],fill="#ffe98a",outline=INK); d.text((bx+5,by+3),t,font=pf,fill=INK)
    return im

def share(spec, name):
    bg=background(); N=48
    frames=[frame(bg,spec,i,N).resize((1200,632),Image.NEAREST).crop((0,0,1200,630)) for i in range(N)]
    pal=frames[24].quantize(colors=64,dither=Image.NONE)
    q=[f.quantize(palette=pal,dither=Image.NONE).convert("RGB") for f in frames]
    out=ROOT/"og"; out.mkdir(exist_ok=True)
    q[0].save(out/f"{name}-{V}.png",save_all=True,append_images=q[1:],duration=85,loop=0)
    with tempfile.TemporaryDirectory() as t:
        for i,f in enumerate(frames): f.save(f"{t}/{i:03}.png")
        subprocess.run(["ffmpeg","-loglevel","error","-y","-stream_loop","1","-framerate","12","-i",f"{t}/%03d.png",
            "-c:v","libx264","-preset","slow","-crf","23","-pix_fmt","yuv420p","-movflags","+faststart",
            str(out/f"{name}-{V}.mp4")],check=True)

def meta(title, desc, url, name, alt):
    a=html.escape
    return f'''<title>{a(title)}</title>
<meta name="description" content="{a(desc)}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#58a048">
<meta property="og:site_name" content="Stuart's Skills">
<meta property="og:title" content="{a(title)}">
<meta property="og:description" content="{a(desc)}">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/og/{name}-{V}.png">
<meta property="og:image:type" content="image/png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{a(alt)}">
<meta property="og:video" content="{SITE}/og/{name}-{V}.mp4">
<meta property="og:video:secure_url" content="{SITE}/og/{name}-{V}.mp4">
<meta property="og:video:type" content="video/mp4">
<meta property="og:video:width" content="1200">
<meta property="og:video:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{a(title)}">
<meta name="twitter:description" content="{a(desc)}">
<meta name="twitter:image" content="{SITE}/og/{name}-{V}.png">
'''

ICON = re.search(r'<link rel="icon".*?</svg>">', INDEX).group(0)
FONTS = re.search(r'<link href="https://fonts.googleapis.com/css2[^>]+>', INDEX).group(0)

def page(s, x, others):
    a=html.escape
    with zipfile.ZipFile(ROOT/"downloads"/f"{s['slug']}.skill") as z:
        files=[n.split('/',1)[1] for n in z.namelist() if not n.endswith('/')]
    url=f"{SITE}/skills/{s['slug']}/"
    plain=html.unescape(x["tag"].rstrip("."))
    based=f'<section class="box"><h2>Based on</h2><p>{x["based"]}</p></section>' if x.get("based") else ""
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
{meta(f"{s['title']}: {x['tag']}", f"{plain}. A free skill for Claude.", url, s['slug'], f"Pixel-art card for the {s['title']} skill")}{ICON}
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
{FONTS}
<link rel="stylesheet" href="/skill.css">
</head>
<body class="{s['cat']}">
<header class="sky"><div class="wrap">
  <a class="back" href="/#{s['cat']}">◀ All skills</a>
  <div class="plaque">
    <div class="eyebrow">{a(CATNAME[s['cat']])}</div>
    <h1>{a(s['title'])}</h1>
    <p class="tagline">{a(x['tag'])}</p>
    <div class="actions">
      <a class="btn" href="/downloads/{s['slug']}.skill" download="{s['slug']}.skill">Install · {s['size']}</a>
      <button class="btn alt" id="share" type="button" data-title="{a(s['title'])}" data-url="{url}">Share this skill</button>
    </div>
  </div>
</div></header>
<main class="wrap">
  <section class="box"><h2>What it does</h2><p>{s['desc']}</p>
    <div class="tags">{''.join(f'<span class="tag">{t}</span>' for t in s['tags'])}</div></section>
  <section class="box"><h2>How it works</h2><p>{a(x['how'])}</p></section>
  <section class="box"><h2>Try saying</h2><ul class="say">{''.join(f'<li>{a(t)}</li>' for t in x['try'])}</ul></section>
  <section class="box"><h2>Install</h2><ol><li>Download the <code>.skill</code> file. Don't unzip it.</li><li>In Claude open <code>Customize</code> then <code>Skills</code>.</li><li>Click <code>+</code>, <code>Create skill</code>, <code>Upload a skill</code>, and pick the file.</li></ol>
    <p class="small">Greyed out? Rename it to <code>.zip</code>. No upload button? Turn on code execution in <code>Settings › Capabilities</code>.</p></section>
  <section class="box"><h2>In the box</h2><ul class="files">{''.join(f'<li>{a(f)}</li>' for f in files)}</ul></section>
  {based}
  <nav class="more"><h2>More like this</h2>{''.join(f'<a href="/skills/{o["slug"]}/">{a(o["title"])}</a>' for o in others)}</nav>
</main>
<footer>BUILT BY STUART · POWERED BY CLAUDE</footer>
<script>
document.getElementById('share').onclick=async function(){{
  var b=this,d={{title:b.dataset.title,url:b.dataset.url}};
  if(navigator.share){{try{{await navigator.share(d);return}}catch(e){{if(e.name==='AbortError')return}}}}
  try{{await navigator.clipboard.writeText(d.url);b.textContent='Link copied!'}}catch(e){{prompt('Copy this link',d.url)}}
}};
</script>
</body>
</html>
'''

def main():
    S=cards()
    assert len(S)==17 and {s['slug'] for s in S}==set(C), "cards and content.json differ"
    for s in S:
        x=C[s['slug']]
        d=ROOT/"skills"/s['slug']; d.mkdir(parents=True,exist_ok=True)
        near=[o for o in S if o['slug']!=s['slug']]
        near.sort(key=lambda o:o['cat']!=s['cat'])
        (d/"index.html").write_text(page(s,x,near[:3]))
        share(dict(roof=ROOF[s['cat']],eyebrow="A SKILL FOR CLAUDE",title=s['title'],tag=x['tag'],
                   foot=f"FREE · {s['size']}",banner="SKILL GET!"),s['slug'])
    share(dict(roof=ROOF["music"],eyebrow="SKILLS FOR CLAUDE",title="Stuart's Skills",
               tag=f"{len(S)} hand-built skills. Download one, drop it into Claude, done.",
               foot=f"{len(S)} SKILLS · FREE",banner=f"{len(S)} SKILLS!"),"home")

if __name__=="__main__": main()
