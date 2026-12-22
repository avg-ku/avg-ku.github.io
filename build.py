#!/usr/bin/env python3
"""Build the static lab website from content.json. No packages required."""
from pathlib import Path
import base64, html, json

ROOT=Path(__file__).resolve().parent
data=json.loads((ROOT/'content.json').read_text(encoding='utf-8'))
lab=data['lab']
logo_uri='data:image/jpeg;base64,'+base64.b64encode((ROOT/'assets/brand/avg-logo.jpg').read_bytes()).decode('ascii')
E=lambda v:html.escape(str(v),quote=True)
nav=[('index.html','Home'),('research.html','Research'),('publications.html','Publications'),('people.html','People'),('news.html','News'),('join.html','Join us')]
def link(url,text,cls=''):
    return f'<a href="{E(url)}"'+(f' class="{E(cls)}"' if cls else '')+f'>{E(text)}</a>'
def links(items):
    if not items:return ''
    return '<div class="links">'+''.join(link(url,name) for name,url in items.items())+'</div>'
def button(url,label,secondary=False):
    return f'<a class="button{" secondary" if secondary else ""}" href="{E(url)}">{E(label)} <span class="arrow" aria-hidden="true">↗</span></a>'
def brand():
    return f'<a href="index.html" class="brand" aria-label="Autonomous Vision Group home"><img class="brand-mark" src="{logo_uri}" alt="AVG logo" width="52" height="52" loading="eager" fetchpriority="high"><span class="brand-text">Autonomous Vision Group<small>Koç University · KUIS AI</small></span></a>'
def base(file,title,desc,body):
    n=''.join(f'<a href="{p}"'+(' class="nav-join"' if p=='join.html' else '')+(' aria-current="page"' if p==file else '')+f'>{name}</a>' for p,name in nav)
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="{E(desc)}"><meta name="theme-color" content="#102e31"><title>{E(title)} | Autonomous Vision Group</title><link rel="stylesheet" href="assets/style.css"><link rel="icon" href="assets/brand/avg-logo.jpg" type="image/jpeg"><script defer src="assets/app.js"></script></head>
<body><a class="skip" href="#content">Skip to content</a><header class="site-header"><div class="container header-inner">{brand()}<button class="menu-toggle" type="button" aria-controls="main-nav" aria-expanded="false">Menu</button><nav class="nav" id="main-nav" aria-label="Main navigation">{n}</nav></div></header>
<main id="content">{body}</main>
<footer class="site-footer"><div class="container"><div class="footer-grid"><div><p class="footer-name">{E(lab['name'])}</p><p class="footer-location">Department of Computer Engineering · KUIS AI Center<br>Koç University, Istanbul, Türkiye<br>{link('mailto:'+lab['email'],lab['email'])}</p></div><div class="footer-links">{link(lab['scholar'],'Google Scholar')}{link(lab['dblp'],'DBLP')}{link(lab['github'],'KUIS-AI GitHub')}{link(lab['instagram'],'Instagram')}{link(lab['x'],'X')}{link(lab['university'],'Koç University')}</div></div><div class="footer-bottom">© Autonomous Vision Group</div></div></footer>
</body></html>'''
def save(file,title,desc,body):
    (ROOT/file).write_text(base(file,title,desc,body),encoding='utf-8')
def sectionhead(title,subtitle='',url=None,label=None):
    return f'<div class="section-head"><div><h2>{E(title)}</h2>'+ (f'<p>{E(subtitle)}</p>' if subtitle else '')+'</div>'+ (f'<a class="text-link" href="{E(url)}">{E(label)} <span aria-hidden="true">→</span></a>' if url else '')+'</div>'
def intro(title,desc,external=None):
    return f'<div class="page-intro"><h1>{E(title)}</h1><p>{E(desc)}</p>{links(external or {})}</div>'
# Minimal, readable character-based symbols; descriptive topic headings identify them.
symbols={'perception':'◎','world-models':'▦','reliability':'◈'}
def topic(t):
    return f'<a class="topic-card" href="research.html?topic={E(t["slug"])}"><span class="icon" aria-hidden="true">{symbols[t["slug"]]}</span><h3>{E(t["name"])}</h3><p>{E(t["description"])}</p><div class="examples">{E(t["examples"])}</div></a>'
def project(p):
    if p.get('image'):
        mediaClass=' media-photo' if p['name'] in ('Track-On','PRE-ACT / PRE-ACT+') else ''
        if p.get('animation'):
            animation=f' data-still="{E(p["image"])}" data-animation="{E(p["animation"])}"'
            play='<button type="button" class="play" aria-pressed="false">▶ Play demo</button>'
        else:animation=play=''
        media=f'<div class="project-media{mediaClass}"><img src="{E(p["image"])}" alt="{E(p["alt"])}" loading="lazy"{animation}>{play}</div>'
    else:
        media=f'<div class="project-media media-none"><div class="no-image-title">{E(p["name"])}</div></div>'
    return f'<article class="project-card" data-project-topic="{E(p["topic"])}" id="{E(p["name"].lower().split()[0].replace("/",""))}">{media}<div class="project-content"><p class="venue">{E(p["venue"])}</p><h3>{E(p["name"])}: {E(p["title"])}</h3><p class="description">{E(p["description"])}</p>{links(p["links"])}</div></article>'
def news(n):
    return f'<article class="news-item"><time>{E(n["date"])}</time><div><h3><a href="{E(n["link"])}">{E(n["title"])}<span class="external" aria-hidden="true">↗</span></a></h3><p>{E(n["description"])}</p></div></article>'
def grant():
    return '''<div class="grant"><div><p class="grant-kicker">ERC Starting Grant · 2023–2028</p><h2>ENSURE</h2><p>ENabling Self-Driving in Uncertain Real Environments. We study how autonomous systems can reason about uncertainty, anticipate consequences and drive more safely in complex situations.</p></div><a href="https://ufukavrupa.org.tr/en/success-stories/fatma-guney-i-erc-2023-starting-grant-i-ensure-i-enabling-self-driving-uncertain">About the project ↗</a></div>'''
def event_card(event):
    return f'<a class="event-card" href="{E(event["url"])}"><img src="{E(event["image"])}" alt="{E(event["title"])}" loading="lazy"><div class="event-caption"><div class="event-title"><strong>{E(event["title"])}</strong></div> <div class="event-date">{E(event["date"])}</div></div></a>'
def life_home():
    event=data['events'][0]
    return f'<section class="section">{sectionhead("Life at AVG","Research, conferences and time together.","people.html#life","Photo gallery")}<div class="life-feature">{event_card(event)}<div class="life-copy"><h3>Research is a team effort.</h3><p>Meet the people behind the work and see what we are up to beyond the lab.</p><div class="button-row">{button("people.html","Meet the team")}{button(lab["instagram"],"Instagram",True)}</div></div></div></section>'
def life_gallery():
    return f'<section class="life-gallery" id="life">{sectionhead("Life at AVG",url=lab["instagram"],label="Instagram")}<div class="event-grid">{"".join(event_card(e) for e in data["events"])}</div></section>'
def alumnus(a):
    name=link(a["website"],a["name"]) if a.get("website") else E(a["name"])
    position=f'<div class="alumni-position">{E(a["role"])} · {E(a["institution"])}</div>' if a.get("role") else ''
    return f'<li><div class="alumni-name"><strong>{name}</strong></div> {position}</li>'
hero_visual='''<div class="hero-visual" aria-label="Selected research demonstrations"><a class="hero-tile main" href="research.html#track-on"><img src="assets/projects/track-on.webp" alt="Track-On point trajectories overlaid on a mountain biker"><div class="tile-label"><strong>Track-On</strong><span>Online point tracking</span></div></a><a class="hero-tile recon" href="research.html#warprf"><img src="assets/projects/warprf-truck.jpg" alt="A 3D reconstruction of a vehicle from WarpRF"><div class="tile-label"><strong>WarpRF</strong><span>3D reconstruction</span></div></a><a class="hero-tile" href="research.html#pre-act"><img src="assets/projects/preact.webp" alt="A driving scene and risk curve from PRE-ACT"><div class="tile-label"><strong>PRE-ACT</strong><span>Risk anticipation</span></div></a></div>'''
home=f'''<div class="container"><section class="hero"><div class="hero-grid"><div><p class="eyebrow">Koç University · KUIS AI Center</p><h1>Autonomous <br>Vision Group</h1><p class="intro">We develop computer vision and machine learning methods that help autonomous systems perceive, predict and act in dynamic, uncertain environments.</p><div class="button-row">{button("research.html","Explore our research")}{button("join.html","Join the group",True)}</div></div>{hero_visual}</div></section>
<div class="affiliation-bar"><strong>Led by Prof. Fatma Güney</strong><span class="aff-divider" aria-hidden="true"></span><span>Computer Engineering, Koç University</span><span class="aff-divider" aria-hidden="true"></span><a href="people.html">Meet the team →</a></div>
<section class="section">{sectionhead("Our research", "From visual understanding to reliable autonomous behavior.")}<div class="topic-grid">{''.join(topic(t) for t in data['topics'])}</div></section>
<section class="section">{sectionhead("Selected work","Recent research and open-source projects.","research.html","All projects")}<div class="project-grid">{''.join(project(p) for p in [data['projects'][0],data['projects'][1],data['projects'][2]])}</div></section>
{life_home()}
<section class="section">{sectionhead("Latest news",url="news.html",label="All news")}<div class="news-list">{''.join(news(n) for n in data['news'][:5])}</div></section>
<section class="section">{grant()}</section></div>'''
save('index.html','Home','Autonomous Vision Group at Koç University: computer vision and machine learning for autonomous driving, robotics, 3D perception and reliability.',home)
research=f'''<div class="container">{intro("Research","We build vision and learning methods that help autonomous agents understand the world, model its dynamics, and act reliably.")}<div class="page-body"><div class="topic-grid">{''.join(topic(t) for t in data["topics"])}</div><h2 class="subheading">Projects</h2><div class="filterbar" aria-label="Filter projects"><button type="button" data-project-filter="all" aria-pressed="true">All projects</button>{''.join(f'<button type="button" data-project-filter="{E(t["slug"])}" aria-pressed="false">{E(t["name"])}</button>' for t in data["topics"])}</div><div class="project-grid">{''.join(project(p) for p in data["projects"])}</div><section class="section">{grant()}</section></div></div>'''
save('research.html','Research','Research directions and projects from the Autonomous Vision Group.',research)
def paper(p):
    authors=E(p['authors']).replace('Fatma Güney','<strong>Fatma Güney</strong>')
    href=next(iter(p["links"].values()))
    thumb=f'<a class="paper-thumb" href="{E(href)}" aria-label="View {E(p["title"])}"><img src="{E(p["thumbnail"])}" alt="Research figure or demonstration from {E(p["title"])}" loading="lazy"></a>' if p.get("thumbnail") else ''
    return f'<article class="paper" data-year="{p["year"]}" data-topic="{E(p["topic"])}">{thumb}<div class="paper-detail"><div class="paper-venue">{E(p["venue"])}</div><h3>{E(p["title"])}</h3><p class="authors">{authors}</p>{links(p["links"])}</div></article>'
years=sorted({p['year'] for p in data["publications"]},reverse=True)
year_options=''.join(f'<option value="{y}">{y}</option>' for y in years)
topic_options=''.join(f'<option value="{E(t["slug"])}">{E(t["name"])}</option>' for t in data["topics"])
pub_sections=''.join(f'<section class="year-section"><h2 class="pub-year">{y}</h2>'+''.join(paper(p) for p in data['publications'] if p['year']==y)+'</section>' for y in years)
pubs=f'''<div class="container">{intro("Publications","Selected publications and preprints by the group. See Google Scholar and DBLP for the complete publication record.",{"Google Scholar":lab["scholar"],"DBLP":lab["dblp"]})}<div class="page-body"><div class="pub-toolbar"><label class="search-field" for="pub-search">Search papers<input id="pub-search" type="search" placeholder="Title, author, venue…" autocomplete="off"></label><label for="pub-year">Year<select id="pub-year"><option value="all">All years</option>{year_options}</select></label><label for="pub-topic">Research area<select id="pub-topic"><option value="all">All topics</option>{topic_options}</select></label></div><p class="pub-count" id="pub-count" aria-live="polite">{len(data["publications"])} publications</p>{pub_sections}<div class="empty-state" id="pub-empty" hidden>No publications match these filters.</div></div></div>'''
save('publications.html','Publications','Search and filter selected academic publications by the Autonomous Vision Group.',pubs)
def avatar(p):
    if p.get('photo'):
        return f'<div class="avatar"><img src="{E(p["photo"])}" alt="Portrait of {E(p["name"])}" loading="lazy"></div>'
    return f'<div class="avatar" aria-hidden="true">{E("".join(x[0] for x in p["name"].split()))}</div>'
pi=data["people"][0]
def person(p):
    f=p.get('focus','')
    return f'<article class="person">{avatar(p)}<div><h3>{E(p["name"])}</h3><p class="person-role">{E(p["role"])}</p>'+ (f'<p class="focus">{E(f)}</p>' if f else '')+links(p.get("links",{}))+'</div></article>'
people=f'''<div class="container">{intro("People","Our group brings together researchers with interests in perception, learning, autonomous driving and robotics.")}<div class="page-body"><article class="people-pi">{avatar(pi)}<div><h2>{E(pi["name"])}</h2><p class="person-role">{E(pi["role"])}</p><p class="bio">{E(pi["bio"])}</p>{links(pi["links"])}</div></article><h2 class="subheading">Group members</h2><div class="people-grid">{''.join(person(p) for p in data["people"][1:])}</div><h2 class="subheading">Alumni</h2><ul class="alumni-list">{''.join(alumnus(n) for n in data["alumni"])}</ul>{life_gallery()}<div class="button-row" style="margin-top:35px">{button("join.html","Join us")}</div></div></div>'''
save('people.html','People','Meet the principal investigator, students, group members and alumni.',people)
news_page=f'''<div class="container">{intro("News","Updates from the Autonomous Vision Group: papers, releases, grants and research milestones.")}<div class="page-body"><div class="news-list">{''.join(news(n) for n in data["news"])}</div></div></div>'''
save('news.html','News','Announcements and milestones from the Autonomous Vision Group.',news_page)
join=f'''<div class="container">{intro("Join us","We welcome curious researchers who want to develop new methods in computer vision, machine learning, autonomous driving and robotics.")}<div class="page-body join-grid"><div><article class="content-card"><h2>Graduate research</h2><p>Interested in pursuing an MSc or PhD at Koç University? Explore our current research directions and recent publications first. If our interests align, please get in touch and tell us what excites you about the research.</p><p>In your email, it is helpful to include:</p><ul><li>A brief introduction and your research interests.</li><li>Your CV and academic background.</li><li>Relevant project, code or publication links, if available.</li><li>What you would like to work on and why.</li></ul>{button("mailto:"+lab["email"]+"?subject=Graduate%20research%20in%20AVG","Email Fatma Güney")}</article><article class="content-card"><h2>Internships and collaborations</h2><p>We are also interested in working with motivated students and academic or industrial collaborators on shared research questions. Please describe your interests and your proposed timeframe when contacting us.</p>{button("mailto:"+lab["email"]+"?subject=AVG%20research%20collaboration","Get in touch",True)}</article></div><aside class="contact-card"><h2>Find the group</h2><p>Department of Computer Engineering<br>KUIS AI Center<br>Koç University<br>Istanbul, Türkiye</p>{link("mailto:"+lab["email"],lab["email"])}<p style="margin-top:20px">Learn about our work and the university.</p><div>{link("research.html","Research projects →")}</div><div style="margin-top:10px">{link(lab["university"],"Koç University ↗")}</div></aside></div></div>'''
save('join.html','Join us','Graduate research, internships, and collaborations with the Autonomous Vision Group.',join)
print('Generated',len(nav),'pages.')
