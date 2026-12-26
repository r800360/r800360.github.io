"""Build with Python 3.10+. Only reviewed, public inputs belong in this repository."""
import json, re, pathlib, html
from urllib.parse import urlsplit
D=pathlib.Path(__file__).resolve().parent
out=D/'docs'
projects=json.loads((D/'projects.json').read_text(encoding='utf8'))
E=lambda s:html.escape(str(s),quote=True)
BASE='https://r800360.github.io'
github='https://github.com/r800360'
linkedin='https://www.linkedin.com/in/rohanvsachdeva/'
site=next(p for p in projects if p['source']==github+'/r800360.github.io')
def icon(body,cl=''):
 return f'<svg class="{cl}" aria-hidden="true" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linejoin="round" stroke-linecap="round" stroke-width="1.8">{body}</svg>'
arr=icon('<path d="M4 12h15m-6-6 6 6-6 6"/>')
ext=icon('<path d="M5 19 19 5M6 5h13v13"/>')
download=icon('<path d="M12 3v12m-5-5 5 5 5-5M4 16v4h16v-4"/>')
gh=icon('<path d="M9 21v-3.5c-3 .9-3.4-.4-4.4-1.8M15 21v-4c0-1-.2-1.3-.7-2 3.4-.3 6.5-1.6 6.5-6a4.8 4.8 0 0 0-1.4-3.4c.2-.7.3-1.8-.2-3.3-1.4 0-2.9.9-3.8 1.5a14 14 0 0 0-6.8 0C7.5 3 6 2.3 4.8 2.3c-.5 1.5-.4 2.6-.2 3.3A4.8 4.8 0 0 0 3.2 9c0 4.4 3.1 5.7 6.5 6-.5.7-.7 1-.7 2"/>')
li=icon('<rect x="3" y="3" width="18" height="18" rx="2"/><path stroke-width="2.2" d="M7.4 10.8V17m0-10v.1m4.1 10v-6.3m0 2.2c0-3 5.2-3.5 5.2.4V17"/>')
theme=icon('<path d="M20.7 14A9 9 0 0 1 10 3.3 9 9 0 1 0 20.7 14Z"/>','moon')+icon('<circle cx="12" cy="12" r="4"/><path d="M12 2v2m0 16v2M2 12h2m16 0h2M5 5l1.5 1.5M17.5 17.5 19 19M5 19l1.5-1.5M17.5 6.5 19 5"/>','sun')
def href(s):
 if not re.fullmatch(r'https://[a-zA-Z0-9.-]+\.[a-zA-Z]+(?:/[\w./~%+-]*)?',s) or '..' in s:raise ValueError('Only HTTPS URLs without embedded credentials, query or fragment are accepted.')
 return E(s)
def host(l):
 s=l['status']
 label=l['label'] or l['host']
 return f'''<a class="host" title="{E(l["host"])} · {E(l.get("checked") or "No check")} UTC" href="{href(l["url"])}">{E(label)} <span class="tag {'good' if s=='Live' else ''}">{E(s)}</span></a>'''
def hosts(p):return ''.join(map(host,p['links']))
def contact():
 return f'<div class="links"><a href="/rohan-sachdeva.pdf" download>{download} Résumé</a><a href="{github}">{gh} GitHub</a><a href="{linkedin}">{li} LinkedIn</a></div>'
urls=[]
def page(path,title,desc,content,tab='',private=False):
 target=out/path
 target.mkdir(exist_ok=True,parents=True)
 link=BASE+'/'+(path+'/' if path else '')
 if not private:urls.append(link)
 title=(title+' · Rohan Sachdeva' if title else 'Rohan Sachdeva · Software Engineer')
 nav=''.join('<a href="/'+s.lower()+'/"'+(' aria-current="page"' if tab==s else '')+'>'+s+'</a>' for s in ['Projects','Writing','About'])
 profile={'@context':'https://schema.org','@type':'Person','name':'Rohan Sachdeva','jobTitle':'Software Engineer','url':BASE+'/','sameAs':[github,linkedin],'image':BASE+'/assets/rohan.webp','alumniOf':{'@type':'CollegeOrUniversity','name':'University of California San Diego'}}
 meta='<meta name="robots" content="noindex,nofollow,noarchive">' if private else f'<link rel="canonical" href="{link}"><meta property="og:url" content="{link}">'
 if not path:meta+='<script type="application/ld+json">'+json.dumps(profile)+'</script>'
 csp="default-src 'none'; script-src 'self'; style-src 'self'; img-src 'self' data:; font-src 'self'; connect-src 'self' https://identitytoolkit.googleapis.com https://firestore.googleapis.com; base-uri 'none'; form-action 'none'; object-src 'none'"
 (target/'index.html').write_text(f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="{csp}"><meta name="referrer" content="no-referrer">
<title>{E(title)}</title><meta name="description" content="{E(desc)}">{meta}
<meta property="og:title" content="{E(title)}"><meta property="og:type" content="website"><meta property="og:description" content="{E(desc)}"><meta property="og:image" content="{BASE}/assets/rohan.webp">
<link rel="icon" href="/assets/icon.svg" type="image/svg+xml"><link rel="preload" href="/assets/dm-sans.woff2" as="font" type="font/woff2" crossorigin>
<script src="/site.js"></script><link rel="stylesheet" href="/style.css"></head>
<body><a class="skip" href="#main">Skip to content</a><header><div class="bar">
<a href="/" aria-label="RS. Rohan Sachdeva home" class="brand">RS<span>.</span></a><nav aria-label="Main">{nav}<button class="theme" aria-label="Switch color theme">{theme}</button></nav></div></header>
<main id="main">{content}</main><footer><div class="foot"><span>© Rohan Sachdeva</span>
<div class="row"><a href="{github}">GitHub</a><a href="{linkedin}">LinkedIn</a><a href="/projects/#this-website">Site status</a><a href="#main">Back to top ↑</a></div></div></footer></body></html>''',encoding='utf8')
def intro(title,desc):
 return f'<section class="intro"><h1>{E(title)}</h1><p class="lede">{E(desc)}</p></section>'
def heading(s,link,label):
 return f'<div class="heading"><h2>{s}</h2><a class="all" href="/{link}/">{label} {arr}</a></div>'
def slug(t):return re.sub('[^a-z0-9]+','-',t.lower()).strip('-')
notes=[
 ('cache-latency','Performance','How long does a memory load take?','CacheScope'),
 ('gaussians','Graphics','What fits inside a Gaussian splat?','Gaussian image compression'),
 ('reward','Hardware','The fastest adder was skipping work','Chip-RL'),
 ('retrieval','Search','When better search puts the right answer second','Meeting search & NLP')]
def note_list():
 return ''.join(f'<article class="note"><span>{cat}</span><a href="/writing/{k}/">{E(t)}</a><span class="go">{arr}</span></article>' for k,cat,t,_ in notes)
def feature(t,img,dest):
 p=next((r for r in projects if r['title']==t),None)
 if not p:return ''
 return f'''<article class="card"><img alt="" width="620" height="360" src="/assets/{img}">
 <h3><a href="{dest}">{E(t)}<span class="go">{ext}</span></a></h3><p>{E(p['summary'])}</p><span class="stack">{E(p['language'])}</span></article>'''
cards=feature('CacheScope','cache.svg','/writing/cache-latency/')+feature('Gaussian image compression','gaussian.webp','/writing/gaussians/')+feature('Chip-RL','chip.svg','/writing/reward/')
page('','','Rohan Sachdeva, software engineer. C++ performance, image compression, verified hardware and robotics projects, with runnable demos and engineering notes.',f'''
<section class="hero"><div><p class="eyebrow">Software engineer</p><h1>Rohan Sachdeva</h1>
<p class="lede">I build tools in C++ and Python to see how systems behave, from a single CPU cache miss to a quadcopter in flight.</p>{contact()}</div>
<img class="portrait" src="/assets/rohan.webp" alt="Rohan Sachdeva" width="600" height="777" fetchpriority="high"></section>
<section class="block">{heading('Selected work','projects','All projects')}<div class="cards">{cards}</div></section>
<section class="block">{heading('Writing','writing','All notes')}{note_list()}</section>
<section class="block">{heading('About me','about','Background')}<p class="lede">I studied computer science and mathematics at UC San Diego. My work has taken me from student flight hardware to data infrastructure at Dexcom and machine learning for particle physics.</p>
<p class="links"><a href="{linkedin}">Get in touch {ext}</a></p></section>''')
def project(p):
 cat=E(p['category']);lang=E(p['language']);t=E(p['title'])
 source=f'<a class="source" href="{href(p["source"])}">{gh} Source {ext}</a>' if p['source'] else ''
 return f'''<article class="project" id="{slug(p['title'])}" data-category="{cat}" data-platforms="{E(" ".join(l["host"] for l in p["links"]))}"><div><span class="stack">{cat}</span>
<h2>{t}</h2><span class="meta">{lang}</span></div><div><p>{E(p['summary'])}</p><div class="group">{source}{hosts(p)}</div></div></article>'''
options=''.join(f'<option>{E(s)}</option>' for s in sorted({p['category'] for p in projects}))
date=max([l.get('checked','') for p in projects for l in p['links']]+[''])
page('projects','Projects','Browse software, hardware, robotics, experiments and interactive demos by Rohan Sachdeva.',
 intro('Projects','From high school experiments in microgravity to the tools I build today. Search by topic, language or project name.')+
 f'''<noscript>All projects are listed below. Enable JavaScript to use the filters.</noscript><div class="tools"><input id="search" type="search" aria-label="Search projects" placeholder="Search projects or technologies">
 <select id="area" aria-label="Filter by field"><option value="">All fields</option>{options}</select>
 <button id="demo" class="filter" aria-pressed="false">Live demos</button><button id="reset" hidden>Reset</button></div>
 <p id="count" aria-live="polite">{len(projects)} projects</p><p id="empty" hidden>No matches. Try a different term or reset the filters.</p>'''+
 ''.join(project(p) for p in projects)+f'<p class="meta">Latest link check {E(date)} UTC. Live means the address returned a successful response. Some demos have their own sign-in or usage limits.</p>','Projects')
page('writing','Writing','Engineering notes on repeatability, circuit verification and search evaluation.',intro('Writing','Short engineering notes about experiments that changed how I interpreted a result.')+note_list(),'Writing')
page('about','About','Software engineering, research and education at UC San Diego, Dexcom, Voyager Laboratories and the Duarte Lab.',f'''
<article class="story"><h1>About me</h1><p>I’m Rohan, a software engineer with a background in computer science and mathematics. I like problems where I can make a small change and watch what happens. Sometimes that means padding two counters onto separate cache lines. Sometimes it means flipping a sign in a flight controller.</p>
<p>My first experiments involved pumps, cameras and microgravity. Since then I’ve worked on data pipelines, chip design and robots. I still like to leave a runnable experiment behind so someone else can question the result.</p>{contact()}
<section><h2>Experience</h2>
<h3>Dexcom · Software development intern</h3><small>Data Services · Summer 2025</small>
<p>I worked on a Java and Spring Boot tool that helped support engineers trace missing data across a streaming pipeline. My part included BigQuery and Bigtable lookups and tests for recovering stalled jobs.</p>
<h3>Voyager Laboratories · Co-founder and software engineer</h3><small>2025</small>
<p>I built a visual workflow editor in TypeScript. Separating the runner from the editor made it possible to validate dependencies and see exactly where a workflow failed.</p>
<h3>UC San Diego · Duarte Lab</h3><small>Machine learning research · From 2023</small>
<p>I benchmarked anomaly detectors for particle physics. The practical question was how many signals a model could catch at a tightly limited false-positive rate.</p>
<h3>Triton Engineering Student Council</h3><small>Software developer and VP Internal · 2023–2026</small>
<p>I worked on event registration, account recovery and a <a href="https://github.com/UCSDTESC/tesc-knowledge-index">search tool</a> that helps incoming officers find earlier event plans.</p></section>
<section><h2>Education</h2><p>University of California San Diego<br>M.S. in Computer Science, 2026<br>B.S. in Computer Science and Mathematics, 2025</p></section>
<section><h2>Open source</h2><p>Two patches I’ve submitted address <a href="https://github.com/opencv/opencv/pull/31606">OpenCV’s Android camera lifecycle</a> and <a href="https://github.com/AcademySoftwareFoundation/MaterialX/pull/3005">color transforms in MaterialX</a>. The discussions show how each problem was reproduced and what changed in review.</p></section>
<section><h2>Off the clock</h2><p>I like logic puzzles and listening closely to music. Both have turned into projects, from a <a href="/projects/#choco-banana">grid solver</a> to a <a href="/projects/#segment-looper">little tool for looping a few seconds of a recording</a>.</p><a class="action" href="{linkedin}">Contact me on LinkedIn {ext}</a></section></article>''','About')
for key,cat,title,related in notes:
 body=(D/'writing'/f'{key}.html').read_text(encoding='utf8')
 p=next((r for r in projects if r['title']==related),None)
 end=f'<div class="group"><a href="{href(p["source"])}">Source {ext}</a>{hosts(p)}</div>' if p and p['source'] else ''
 page('writing/'+key,title,title+' A field note by Rohan Sachdeva.',f'<article class="story"><p class="eyebrow">{cat} · {E(related)}</p><h1>{E(title)}</h1>{body}{end}<section><a href="/writing/">← All notes</a></section></article>','Writing')
page('invited','Selected work','A selection shared by Rohan Sachdeva.','''<div class="story"><h1>Selected work</h1><noscript>Enable JavaScript to verify your invitation.</noscript><p id="message" role="status">Checking invitation…</p>
<form hidden id="access"><label for="email">Invited email</label><div class="row"><input type="email" autocomplete="email" id="email" required maxlength="254"><button class="action" id="send">Continue</button></div></form>
<button hidden id="leave" class="filter">Sign out</button><section id="shared"></section>
<a href="/projects/">Browse public projects →</a></div><script src="/access.js"></script>''',private=True)
(out/'sitemap.xml').write_text('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join('<url><loc>'+u+'</loc></url>' for u in urls)+'</urlset>',encoding='utf8')
(out/'robots.txt').write_text('User-agent: *\nAllow: /\nDisallow: /invited/\nSitemap: '+BASE+'/sitemap.xml\n')
(out/'.nojekyll').touch()
