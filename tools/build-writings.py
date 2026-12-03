import html, os, sys, re
E = lambda t: html.escape(t, quote=True)
ROOT = sys.argv[1]
# newest first. body: ("p", text) paragraph, ("h", text) heading
POSTS = [
 dict(slug="scalevirtual-for-the-agency-world",
   title="scalevirtual for the agency world",
   date="2026-12", shown="December 2026",
   desc="Layoffs are everywhere. Why the teams that grow next will pair AI agents with skilled people who know how to run them.",
   body=[("p","Layoffs everywhere. Here's what I think comes next."),
         ("p","The market will soon be full of available talent, but not all of it will be A-level, and finding top talent for the next generation of tools and companies will get harder. Generic VA agencies will fade. The teams that grow will be the ones that combine AI agents with skilled humans who manage them."),
         ("p","So I thought: what if I train and build an A-level team around me that is useful to other companies? Instead of a one-off hire, they get an army of AI agents plus skilled people who actually know how to manage those agents and workflows. That is the bet I made when I started scalevirtual."),
         ("p","It is also about helping people who have been laid off and are now starting their own businesses. They don't need a big team. They need leverage.")]),
 dict(slug="business-lessons-from-this-year",
   title="Business lessons from this year",
   date="2026-12", shown="December 2026",
   desc="After a while in business you start to see patterns, and the hardest part is turning down the small things that would make money.",
   body=[("p","When you have been in business for a while, you start to see patterns."),
         ("p","Small opportunities keep appearing around you. You know that if you took them, they would make money. That is exactly why you shouldn't do it."),
         ("p","Diluted focus grows nothing, and the primary business that makes you the most money will never grow.")]),
 dict(slug="key-lessons-from-being-a-founder",
   title="Key lessons I've learned from being a founder",
   date="2024-06-17", shown="June 17, 2024",
   desc="Four lessons from starting a first business at sixteen: hire only when it is essential, stay humble, play your own game, and never stop networking.",
   body=[("p","I started my first business at the age of 16, in 2021, and these are a few lessons I learned over the years."),
         ("h","1. Hire only when it is essential"),
         ("p","You might feel tempted to hire more people, carried along by the excitement of setting up a business and watching it grow. Keep your team small when you first get going. A small team is easier to manage and easier to talk to."),
         ("h","2. Do it without flexing"),
         ("p","Do not flex your success in the early stages, or try to show everyone that you are better than them. You are one among thousands sitting behind a desk, trying to be successful. Everyone now understands how to use the technology they handle every day to start a business, and entrepreneurship is becoming common. Humility is what will carry you through."),
         ("h","3. Play your own game"),
         ("p","Most books and most advice are useless. Do not take other people's opinions, or what you read in books, as fact. Most gurus want to make a living selling their advice and their beliefs. Pick the right teachers. Find what comes to you naturally, build on it, and evolve as you go."),
         ("h","4. Never stop networking"),
         ("p","Connecting with new people leads directly to more sales. Most of your sales in the early days will come from people you already know: friends, colleagues, people you have worked with. Show up well, be social, and guard your reputation, so that people want to make deals with you.")]),
]
ICON = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='6' fill='%23000'/%3E"
        "%3Ctext x='16' y='16' font-family='Helvetica,Arial,sans-serif' font-size='15' font-weight='600' fill='%23fff' text-anchor='middle' dominant-baseline='central' letter-spacing='-.5'%3EJM%3C/text%3E%3C/svg%3E")
FONT = "@font-face{font-family:Inter;font-style:normal;font-weight:400 600;font-display:swap;src:url(/assets/fonts/inter.woff2) format('woff2')}"
NAV = """nav{display:flex;align-items:center;gap:22px}
nav a{color:#fff;text-decoration:underline;text-decoration-color:#4a4a4a;text-underline-offset:5px;font-size:16px;white-space:nowrap;transition:color .18s ease,text-decoration-color .18s ease}
nav a:hover,nav a[aria-current]{color:#fff;text-decoration-color:#fff}"""
def head(title, desc, url, extra_og="", preload=""):
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta name="author" content="Jasim Mohammed">
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">
<meta name="theme-color" content="#000000">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:site_name" content="Jasim Mohammed">{extra_og}
<meta name="twitter:card" content="summary">
<meta name="twitter:title" content="{E(title)}">
<meta name="twitter:description" content="{E(desc)}">
<link rel="icon" href="{ICON}">
<link rel="preload" href="/assets/fonts/inter.woff2" as="font" type="font/woff2" crossorigin>{preload}"""

# ---------- list page ----------
groups=[]
for p in POSTS:
    y=p["date"][:4]
    if not groups or groups[-1][0]!=y: groups.append((y,[]))
    groups[-1][1].append(p)
items = "\n".join(
  f'<li class="yr">\n<p class="dt"><time datetime="{y}">{y}</time></p>\n<ul>\n'
  + "\n".join(f'<li><a href="/writings/{q["slug"]}">{E(q["title"])}</a></li>' for q in ps)
  + '\n</ul>\n</li>' for y,ps in groups)
list_html = head("Writings | Jasim Mohammed",
  "Writings by Jasim Mohammed on building and running businesses.",
  "https://jasimmohammed.co/writings", '\n<meta property="og:type" content="website">',
  '\n<link rel="preload" href="/assets/img/writings-wide-900.ff850d6a.webp" as="image" type="image/webp" media="(max-width:900px)" imagesrcset="/assets/img/writings-wide-600.7849da6e.webp 600w, /assets/img/writings-wide-900.ff850d6a.webp 900w, /assets/img/writings-wide-1200.9003e530.webp 1200w" imagesizes="100vw" fetchpriority="high">'
  '\n<link rel="preload" href="/assets/img/writings-tall-1200.9408d66e.webp" as="image" type="image/webp" media="(min-width:901px)" imagesrcset="/assets/img/writings-tall-800.271f7b90.webp 800w, /assets/img/writings-tall-1200.9408d66e.webp 1200w, /assets/img/writings-tall-1600.d325f5ce.webp 1600w" imagesizes="56vw" fetchpriority="high">') + f"""
<style>
{FONT}
@view-transition{{navigation:auto}}
::view-transition-group(root),::view-transition-old(root),::view-transition-new(root){{animation:none}}
::view-transition-image-pair(photo){{isolation:auto}}
::view-transition-old(photo){{animation:none;opacity:1}}
::view-transition-new(photo){{animation:vtup .42s cubic-bezier(.6,0,.2,1)}}
::view-transition-group(photo),::view-transition-group(side){{animation-duration:.42s}}
::view-transition-old(side){{animation:vtout .16s ease forwards}}
::view-transition-new(side){{animation:vtin .3s ease .13s backwards}}
@keyframes vtup{{from{{transform:translateY(100%)}}}}
@keyframes vtout{{to{{opacity:0}}}}
@keyframes vtin{{from{{opacity:0}}}}
@media (prefers-reduced-motion:reduce){{::view-transition-new(photo),::view-transition-old(side),::view-transition-new(side){{animation:none}}}}
*{{box-sizing:border-box}}
html{{-webkit-text-size-adjust:100%;height:100%;overflow:hidden}}
body{{margin:0;height:100%;overflow:hidden;overscroll-behavior:none;background:#000000;color:#ededed;font:18px/28px Inter,sans-serif;-webkit-font-smoothing:antialiased}}
::selection{{background:#ededed;color:#000000}}
a{{color:inherit}}
.story{{position:relative;height:100vh;height:100svh;overflow:hidden}}
.scene{{position:relative;height:100%;display:grid;grid-template-columns:minmax(0,min(calc(min(46vw,640px) + 128px),calc(100vw - 460px))) minmax(0,1fr);overflow:hidden}}
.imgs{{position:relative;margin:0;overflow:hidden;background:#000;view-transition-name:photo}}
.im{{position:absolute;inset:0;margin:0;background:#000;transform:translateY(100%);transition:transform .42s linear;backface-visibility:hidden}}
.im.on{{transform:none}}
.im img{{display:block;width:100%;height:100%;object-fit:cover;object-position:50% 30%}}
.side{{display:flex;flex-direction:column;min-width:0;padding:56px 64px 48px;view-transition-name:side}}
.hd{{display:flex;align-items:center;justify-content:space-between;gap:20px;flex:0 0 auto}}
.id{{display:flex;align-items:center;gap:26px;flex:0 1 auto;min-width:0;text-decoration:none;color:inherit}}
.id b{{font-size:32px;line-height:38px;font-weight:600;color:#fff;letter-spacing:-.01em}}
{NAV}
.steps{{position:relative;flex:1;display:flex;align-items:flex-end;min-height:0}}
.list{{margin:0;padding:0;list-style:none;width:100%;max-width:500px;max-height:100%;overflow-y:auto;opacity:0;transform:translateY(8px);transition:opacity .3s ease .12s,transform .3s ease .12s}}
.on .list,.list.on{{opacity:1;transform:none}}
.list>li{{padding:24px 0;border-bottom:1px solid #1d1d1d}}
.list>li:last-child{{border-bottom:0}}
.list ul{{margin:0;padding:0;list-style:none}}
.list ul li+li{{margin-top:14px}}
.dt{{color:#8f8f8f;font-size:14px;line-height:20px;margin:0 0 10px;font-variant-numeric:tabular-nums}}
.list a{{display:inline-block;font-size:21px;line-height:29px;font-weight:600;color:#fff;letter-spacing:-.01em;text-decoration:underline;text-decoration-color:transparent;text-underline-offset:5px;text-decoration-thickness:1px;transition:text-decoration-color .18s ease}}
.list a:hover{{text-decoration-color:#fff}}
@media (prefers-reduced-motion:reduce){{.im,.list{{transition:none}}}}
@media (max-width:900px){{
body{{font-size:16px;line-height:25px}}
.scene{{grid-template-columns:1fr;grid-template-rows:var(--rh,clamp(34svh,calc(100svh - 400px),56svh)) 1fr}}
.side{{padding:20px 20px 18px}}
.id b{{font-size:22px;line-height:28px}}
nav a{{font-size:15px}}
.steps{{margin-top:22px;align-items:flex-start}}
.dt{{font-size:13px}}
.list>li{{padding:20px 0}}
.list a{{font-size:19px;line-height:27px}}
}}
</style>
</head>
<body>
<div class="story">
<div class="scene">
<div class="imgs">
<figure class="im" id="ph"><picture>
<source media="(max-width:900px)" srcset="/assets/img/writings-wide-600.7849da6e.webp 600w, /assets/img/writings-wide-900.ff850d6a.webp 900w, /assets/img/writings-wide-1200.9003e530.webp 1200w" sizes="100vw">
<img src="/assets/img/writings-tall-1200.9408d66e.webp" srcset="/assets/img/writings-tall-800.271f7b90.webp 800w, /assets/img/writings-tall-1200.9408d66e.webp 1200w, /assets/img/writings-tall-1600.d325f5ce.webp 1600w" sizes="56vw" alt="Jasim Mohammed in silhouette on a hilltop at dusk" width="1200" height="1412" fetchpriority="high">
</picture></figure>
</div>
<div class="side">
<header class="hd">
<a class="id" href="/"><b>Jasim Mohammed</b></a>
<nav aria-label="Primary"><a href="/writings" aria-current="page">Writings</a></nav>
</header>
<main class="steps">
<ul class="list" id="ls">
{items}
</ul>
</main>
</div>
</div>
</div>
<script>
(function(){{
var ph=document.getElementById('ph'),ls=document.getElementById('ls'),story=document.querySelector('.story'),
 side=document.querySelector('.side'),wide=matchMedia('(min-width:901px)');
/* phones: the photo takes whatever height the list does not need, as on the home page */
function fit(){{if(wide.matches){{story.style.removeProperty('--rh');return}}
 var cs=getComputedStyle(side),hd=side.querySelector('.hd'),
  base=parseFloat(cs.paddingTop)+parseFloat(cs.paddingBottom)+hd.offsetHeight+28,
  vh=story.clientHeight,most=ls.scrollHeight;
 story.style.setProperty('--rh',Math.round(Math.max(vh*.26,Math.min(vh-base-most,vh*.62)))+'px')}}
addEventListener('resize',fit);fit();
var vt=window.CSS&&CSS.supports&&CSS.supports('selector(::view-transition)');
if(vt){{ph.style.transition='none';ls.style.transition='none';ph.classList.add('on');ls.classList.add('on');
 requestAnimationFrame(function(){{ph.style.transition='';ls.style.transition=''}});}}
else requestAnimationFrame(function(){{requestAnimationFrame(function(){{ph.classList.add('on');ls.classList.add('on')}})}});
}})();
</script>
</body>
</html>
"""
open(os.path.join(ROOT,'writings','index.html'),'w',encoding='utf-8').write(list_html)

# ---------- article pages ----------
for p in POSTS:
    url=f'https://jasimmohammed.co/writings/{p["slug"]}'
    body="\n".join(f'<h2>{E(t)}</h2>' if k=='h' else
                   (f'<p class="lead">{E(t)}</p>' if (k=='p' and t==p["body"][0][1]) else f'<p>{E(t)}</p>')
                   for k,t in p["body"])
    art = head(f'{p["title"]} | Jasim Mohammed', p["desc"], url,
      f'\n<meta property="og:type" content="article">\n<meta property="article:published_time" content="{p["date"]}">\n<meta property="article:author" content="Jasim Mohammed">') + f"""
<style>
{FONT}
@view-transition{{navigation:auto}}
::view-transition-group(root),::view-transition-old(root),::view-transition-new(root){{animation:none}}
::view-transition-image-pair(photo){{isolation:auto}}
::view-transition-old(photo){{animation:none;opacity:1}}
::view-transition-new(photo){{animation:vtup .42s cubic-bezier(.6,0,.2,1)}}
::view-transition-group(photo),::view-transition-group(side){{animation-duration:.42s}}
::view-transition-old(side){{animation:vtout .16s ease forwards}}
::view-transition-new(side){{animation:vtin .3s ease .13s backwards}}
@keyframes vtup{{from{{transform:translateY(100%)}}}}
@keyframes vtout{{to{{opacity:0}}}}
@keyframes vtin{{from{{opacity:0}}}}
@media (prefers-reduced-motion:reduce){{::view-transition-new(photo),::view-transition-old(side),::view-transition-new(side){{animation:none}}}}
*{{box-sizing:border-box}}
html{{-webkit-text-size-adjust:100%}}
body{{margin:0;background:#000000;color:#cfcfcf;font:18px/31px Inter,sans-serif;-webkit-font-smoothing:antialiased}}
::selection{{background:#ededed;color:#000000}}
.w{{max-width:680px;margin:0 auto;padding:0 24px}}
.hd{{display:flex;align-items:center;justify-content:space-between;gap:20px;padding-top:48px}}
.id{{display:flex;align-items:center;gap:26px;min-width:0;text-decoration:none;color:inherit}}
.id b{{font-size:24px;line-height:32px;font-weight:600;color:#fff;letter-spacing:-.01em}}
{NAV}
article.w{{padding:124px 24px 96px}}
h1{{font-size:34px;line-height:43px;font-weight:600;color:#fff;margin:0 0 16px;letter-spacing:-.015em}}
.dt{{color:#8f8f8f;font-size:13px;line-height:20px;margin:0 0 44px}}
h2{{font-size:20px;line-height:29px;font-weight:600;color:#fff;margin:44px 0 14px;letter-spacing:-.01em}}
p{{margin:0 0 22px}}
.lead{{color:#ededed}}
a.in{{color:#fff;text-decoration:underline;text-decoration-color:#4a4a4a;text-underline-offset:4px;transition:text-decoration-color .18s ease}}
a.in:hover{{text-decoration-color:#fff}}
.end{{margin-top:64px;padding-top:28px;border-top:1px solid #1d1d1d;font-size:15px;line-height:24px;color:#8f8f8f}}
@media (max-width:640px){{
body{{font-size:17px;line-height:29px}}
.hd{{padding-top:36px;gap:16px}}
.id b{{font-size:20px;line-height:27px}}
nav a{{font-size:15px}}
article.w{{padding:76px 24px 72px}}
h1{{font-size:27px;line-height:35px;margin-bottom:12px}}
.dt{{margin-bottom:34px}}
h2{{font-size:18px;line-height:26px;margin:36px 0 12px}}
}}
</style>
<script type="application/ld+json">
{{
  "@context": "https://schema.org",
  "@type": "BlogPosting",
  "headline": {html.dumps if False else '"'+p["title"].replace('"','\\"')+'"'},
  "datePublished": "{p["date"]}",
  "description": "{E(p["desc"])}",
  "author": {{"@type": "Person", "name": "Jasim Mohammed", "url": "https://jasimmohammed.co/"}},
  "mainEntityOfPage": "{url}",
  "publisher": {{"@type": "Person", "name": "Jasim Mohammed"}}
}}
</script>
</head>
<body>
<header class="hd w">
<a class="id" href="/"><b>Jasim Mohammed</b></a>
<nav aria-label="Primary"><a href="/writings">Writings</a></nav>
</header>
<article class="w">
<h1>{E(p["title"])}</h1>
<p class="dt"><time datetime="{p["date"]}">{p["date"][:4]}</time></p>
{body}
<p class="end">Written by Jasim Mohammed. More on <a class="in" href="https://www.linkedin.com/in/jasimmohammedco" rel="me">LinkedIn</a>, or go back to <a class="in" href="/writings">Writings</a>.</p>
</article>
</body>
</html>
"""
    d=os.path.join(ROOT,'writings',p["slug"]); os.makedirs(d,exist_ok=True)
    open(os.path.join(d,'index.html'),'w',encoding='utf-8').write(art)

# ---------- sitemap ----------
urls=['  <url>\n    <loc>https://jasimmohammed.co/</loc>\n    <changefreq>monthly</changefreq>\n    <priority>1.0</priority>\n  </url>',
      '  <url>\n    <loc>https://jasimmohammed.co/writings</loc>\n    <changefreq>monthly</changefreq>\n    <priority>0.8</priority>\n  </url>']
for p in POSTS:
    urls.append(f'  <url>\n    <loc>https://jasimmohammed.co/writings/{p["slug"]}</loc>\n    <lastmod>{p["date"]}</lastmod>\n    <changefreq>yearly</changefreq>\n    <priority>0.7</priority>\n  </url>')
open(os.path.join(ROOT,'sitemap.xml'),'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+"\n".join(urls)+'\n</urlset>\n')
print('wrote', len(POSTS), 'writings')
