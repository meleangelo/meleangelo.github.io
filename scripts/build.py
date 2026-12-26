#!/usr/bin/env python3
"""Generate the static site into repository root. No external dependencies."""
from pathlib import Path
from html import escape
from html.parser import HTMLParser
import json, re, subprocess
from urllib.parse import urlparse, unquote
from xml.sax.saxutils import escape as xml_escape

ROOT=Path(__file__).resolve().parents[1]
CONTENT=ROOT/'content'
def data(name):return json.loads((CONTENT/(name+'.json')).read_text())
P=data('profile'); PROGRAMS=data('programs'); SECTIONS=data('publications'); SOFTWARE=data('software'); UPDATES=data('updates')
PAPERS=[dict(p,status=['Published','Working paper','In progress','Archive'][i]) for i,s in enumerate(SECTIONS) for p in s['items']]
def e(s):return escape(str(s),quote=True)
def slug(s):return re.sub(r'[^a-z0-9]+','-',s.lower()).strip('-')
def link(text,url,cls=''):return f'<a href="{e(url)}"'+(f' class="{e(cls)}"' if cls else '')+f'>{e(text)}</a>'
def md(s):
    """Small safe inline Markdown subset for migrated source content."""
    s=s.replace('\n',' ').strip()
    tokens=[]
    def take(m):
        url=m.group(2).strip()
        if not url or urlparse(url).scheme not in ('','http','https','mailto'):return m.group(1)
        tokens.append(link(m.group(1).replace('`',''),url))
        return f'%%LINK{len(tokens)-1}%%'
    s=re.sub(r'\[([^\]]+)\]\(([^)]+)\)',take,s)
    s=e(s)
    s=re.sub(r'\*\*([^*]+)\*\*',r'<strong>\1</strong>',s)
    s=re.sub(r'\*([^*]+)\*',r'<em>\1</em>',s)
    s=re.sub(r'`([^`]+)`',r'<code>\1</code>',s)
    s=s.replace('$n^2$','n<sup>2</sup>')
    for i,t in enumerate(tokens):s=s.replace(f'%%LINK{i}%%',t)
    return s

NAV=[('Research','research.html'),('Publications','publications.html'),('Software','software.html'),('Notes','writing.html'),('Teaching','teaching.html'),('About','about.html')]
PAGES={}
def layout(name,title,description,body):
    path='index.html' if name=='index' else name+'.html'
    nav=''.join(f'<a href="{url}"'+(' aria-current="page"' if path==url or (path=='projects.html' and url=='research.html') else '')+f'>{label}</a>' for label,url in NAV)
    PAGES[path]=f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="description" content="{e(description)}"><meta name="theme-color" content="#f7f5ef"><meta property="og:title" content="{e(title)} | Angelo Mele"><meta property="og:description" content="{e(description)}"><link rel="canonical" href="https://meleangelo.github.io/{'' if name=='index' else path}"><link rel="stylesheet" href="assets/site.css"><link rel="alternate" type="application/rss+xml" href="feed.xml" title="Research updates"><script src="assets/site.js" defer></script><title>{e(title)} | Angelo Mele</title></head>
<body><a class="skip" href="#main">Skip to content</a><header class="site-header"><div class="container header-inner"><a class="brand" href="index.html">Angelo Mele<span>.</span></a><button type="button" class="nav-toggle" aria-label="Toggle navigation" aria-expanded="false" aria-controls="nav">Menu</button><nav id="nav" aria-label="Main navigation">{nav}</nav><button type="button" class="theme-toggle" aria-label="Switch color theme" title="Switch color theme"><span aria-hidden="true">◐</span></button></div></header>
<main id="main">{body}</main><footer class="site-footer"><div class="container footer-inner"><div><a class="brand" href="index.html">Angelo Mele<span>.</span></a><p>Economist &amp; data scientist</p></div><div class="footer-links">{link('Email','mailto:'+P['email'])}{link('GitHub',P['github'])}{link('LinkedIn',P['linkedin'])}{link('Scholar search',P['scholar'])}{link('Academic CV',P['cv'])}{link('Contact','contact.html')}{link('Links','links.html')}</div></div></footer></body></html>'''
def header(kicker,title,desc='',extra=''):
    return f'<section class="container page-intro"><p class="kicker">{e(kicker)}</p><h1>{e(title)}</h1>'+ (f'<p class="lead">{e(desc)}</p>' if desc else '')+extra+'</section>'
def section_head(title,action='',href=''):
    return f'<div class="section-head"><h2>{e(title)}</h2>'+ (link(action,href,'text-link') if href else '')+'</div>'
def getpaper(title):
    return next((x for x in PAPERS if x['title']==title),None)
def paper_link(p):
    return link(p['title'], 'publications.html#'+slug(p['title']))
def program_card(x):
    return f'''<article class="program-card" id="{e(x['id'])}"><p class="kicker">{e(x['category'])}</p><h3>{link(x['title'],'projects.html#'+x['id'])}</h3><p>{e(x['description'])}</p>{link('Explore project →','projects.html#'+x['id'],'text-link')}</article>'''
def mini_paper(p):
    return f'<article class="mini-paper"><p class="meta">{e(p["year"] or p["status"])} · {e(" · ".join(p["tags"]))}</p><h3>{paper_link(p)}</h3><p>{md(p["details"])}</p></article>'
def news_list(items):
    return '<div class="news-list">'+''.join(f'<article class="news-item"><time>{e(a["date"])}</time><p>{md(a["text"])}</p></article>' for a in items)+'</div>'
feature=PROGRAMS[0]
sel=[getpaper(x) for x in ['A structural model of dense network formation','Spectral estimation of large stochastic blockmodels with discrete nodal covariates','A Strategic Model of Software Dependency Networks']]
intro=f'''<section class="hero container"><div class="hero-copy"><p class="kicker">Angelo Mele · Economist &amp; data scientist</p><h1>{e(P['headline'])}</h1><p class="lead">{e(P['intro'])}</p><div class="action-row">{link('Explore my research →','research.html','button primary')}{link('Academic CV ↗',P['cv'],'button secondary')}</div><div class="profile-links">{link('Google Scholar search',P['scholar'])}<span aria-hidden="true">/</span>{link('GitHub',P['github'])}<span aria-hidden="true">/</span>{link('LinkedIn',P['linkedin'])}</div></div><figure class="portrait"><img src="images/Angelo_Mele.jpg" width="380" height="540" alt="Portrait of Angelo Mele"><figcaption>Angelo Mele</figcaption></figure></section>'''
body=intro+f'''<section class="container section research-home">{section_head('Research programs','All research →','research.html')}<article class="feature"><div class="feature-copy"><p class="kicker">{e(feature['category'])}</p><h3>{link(feature['title'],'projects.html#'+feature['id'])}</h3><p>{e(feature['description'])}</p>{link('Explore project →','projects.html#'+feature['id'],'text-link')}</div><figure class="network-figure"><canvas class="network-canvas" width="480" height="250" role="img" aria-label="Illustration of software packages and the dependency links between them"></canvas><figcaption>Dependency network · conceptual illustration</figcaption></figure></article><div class="program-grid">{''.join(program_card(p) for p in PROGRAMS[1:])}</div></section>
<section class="container section">{section_head('Selected publications','Publication archive →','publications.html')}<div class="selected-papers">{''.join(mini_paper(p) for p in sel if p)}</div></section>
<section class="container section">{section_head('Research & career updates','All updates →','writing.html')}{news_list(UPDATES[:3])}</section>'''
layout('index',P['headline'],P['intro'],body)
layout('research','Research','Research programs spanning network economics, econometrics, pricing and AI.',
header('Research','Research programs','My work studies how interactions and incentives shape economic outcomes, using structural models and computational methods.')+f'<section class="container section"><div class="program-grid research-grid">{"".join(program_card(p) for p in PROGRAMS)}</div></section><section class="container section callout"><h2>Publications and working papers</h2><p>Browse the full research record, including replication files, software and prior work.</p>{link("Search publications →","publications.html","button primary")}</section>')
details=''
for x in PROGRAMS:
    related=[getpaper(t) for t in x['papers']]
    resources=''.join(f'<li>{paper_link(p)} <span class="meta">· {e(p["status"])}</span></li>' for p in related if p)
    resources+=''.join('<li>'+md(resource)+'</li>' for resource in x.get('resources',[]))
    details+=''.join(f'<span id="{e(alias)}"></span>' for alias in x.get('legacy_ids',[]))
    details+=f'<article class="project-detail" id="{e(x["id"])}"><p class="kicker">{e(x["category"])}</p><h2>{e(x["title"])}</h2><div class="detail-grid"><div><h3>Research questions</h3><p>{e(x["detail"])}</p></div><div><h3>{"Ongoing research & code" if x["id"]=="ai-markets" else "Related research" if resources else "Agenda"}</h3>'+ (f'<ul class="related">{resources}</ul>' if resources else '<p>Pricing and demand estimation; causal inference and experimentation; economic behavior in agent-based systems. Ongoing research.</p>')+'</div></div></article>'
layout('projects','Research projects','Detailed research programs and related papers.',
header('Research','Projects & research agenda','Explore research questions, methods, publications and software by program.')+f'<section class="container section project-list">{details}</section>')
def tag_list(p):
    return "".join(f'<span class="paper-tag">{e(tag)}</span>' for tag in p["tags"])
def paper_row(p):
    id=slug(p['title'])
    resources=''.join('<li>'+md(x)+'</li>' for x in p['resources'])
    main_link=link('Paper ↗',p['url'],'text-link') if p['url'] else ''
    if p.get('doi'):main_link+=' '+link('DOI ↗','https://doi.org/'+p['doi'],'text-link')
    if p.get('abstract'):resources+='<li><details><summary>Abstract</summary><p>'+e(p['abstract'])+'</p></details></li>'
    if p.get('bibtex'):resources+='<li><details><summary>BibTeX</summary><pre>'+e(p['bibtex'])+'</pre></details></li>'
    # Title includes full publication title; link primary paper when available.
    title=link(p['title'],p['url']) if p['url'] else e(p['title'])
    detail=md(p['details'])
    return f'<article id="{id}" class="publication" data-status="{e(p["status"])}" data-tags="{e(json.dumps(p["tags"]))}" data-year="{e(p["year"] or "")}" data-author="Angelo Mele"><p class="paper-label">{e(p["year"] or p["status"])}<span class="paper-tags">{tag_list(p)}</span></p><div><h3>{title}</h3><p>{detail}</p>'+ (f'<ul class="resources">{resources}</ul>' if resources else '')+f'<div class="paper-actions">{main_link}</div></div></article>'
statuses=['Published','Working paper','In progress','Archive']
topics=sorted({tag for x in PAPERS for tag in x['tags']});years=sorted({x['year'] for x in PAPERS if x['year']},reverse=True)
def options(vals):return ''.join(f'<option value="{e(x)}">{e(x)}</option>' for x in vals)
filters=f'''<form class="filters" role="search"><label>Search <input id="paper-search" type="search" placeholder="Title, author, keyword"></label><label>Status <select id="status-filter"><option value="">All statuses</option>{options(statuses)}</select></label><label>Tag <select id="topic-filter"><option value="">All tags</option>{options(topics)}</select></label><label>Year <select id="year-filter"><option value="">All years</option>{options(years)}</select></label><button type="button" id="reset-filters" class="button secondary">Reset</button></form><p class="result-count" id="result-count" aria-live="polite">{len(PAPERS)} entries</p>'''
sections=''.join(f'<section class="pub-section"><h2>{label}</h2>'+''.join(paper_row(p) for p in PAPERS if p['status']==status)+'</section>' for status,label in zip(statuses,['Publications','Working papers','Work in progress','Earlier work']))
layout('publications','Publications & working papers','Publications, working papers and replication resources.',header('Research archive','Publications & working papers','Search by title, author, tag, year or status. Papers can belong to multiple themes; selecting a tag matches any of a paper’s tags. Full-text and replication links are available where provided.')+f'<div class="container section publications">{filters}{sections}<p id="empty-results" hidden>No results match your filters.</p></div>')
software=''
for x in SOFTWARE:
    p=getpaper(x['related'])
    software+=f'<article class="software-row"><div><h2>{link(x["name"],x["url"])}</h2><p>{e(x["description"])}</p></div><div><p class="meta">Related publication</p><p>{paper_link(p) if p else e(x["related"])}</p>{link("Repository ↗",x["url"],"text-link")}</div></article>'
layout('software','Software','Open-source research software and replication packages.',header('Code','Software & replication','Open-source tools for econometric estimation and reproducible research.')+f'<section class="container section">{software}<div class="callout"><h2>More research code</h2><p>Additional repositories and experiments are available on GitHub.</p>{link("GitHub profile ↗",P["github"],"button primary")}</div></section>')
# Optional Markdown research notes rendered by Pandoc with native MathML.
notes=[]
for source in sorted((CONTENT/'notes').glob('*.md'),reverse=True):
    raw=source.read_text()
    first=raw.splitlines()[0]
    if not first.startswith('# '):raise ValueError(f'{source} must start with a level-one title')
    title=first[2:].strip()
    page='note-'+slug(source.stem)
    rendered=subprocess.run(['pandoc','--from=markdown-raw_html','--to=html5','--mathml','--shift-heading-level-by=1'],input='\n'.join(raw.splitlines()[1:]),text=True,capture_output=True,check=True).stdout
    notes.append((title,page+'.html'))
    layout(page,title,'Research note by Angelo Mele',header('Research note',title)+f'<article class="container section narrow note-body">{rendered}</article>')
notes_html=('<section class="container section narrow"><h2>Research notes</h2><ul class="related">'+''.join('<li>'+link(title,url)+'</li>' for title,url in notes)+'</ul></section>') if notes else ''
layout('writing','Notes & updates','Research announcements, talks and career updates.',header('Writing','Notes & updates','Research milestones, presentations and announcements.')+notes_html+f'<section class="container section narrow">{news_list(UPDATES)}</section>')
teaching=(ROOT/'teaching.Rmd').read_text().split('## ',1)[1]
teach=''
for part in re.split(r'\n## ',teaching):
    title,content=part.split('\n',1)
    teach+=f'<section class="teaching-section"><h2>{e(title)}</h2>'+''.join(f'<p>{md(x.strip())}</p>' for x in re.split(r'\n\s*\n',content) if x.strip())+'</section>'
layout('teaching','Teaching','Academic teaching experience and short courses.',header('Teaching archive','Teaching','Courses in econometrics, network science, economics, statistics and quantitative methods.')+f'<div class="container section narrow">{teach}</div>')
layout('about','About',P['intro'],header('About','Angelo Mele','Economist & data scientist')+f'<section class="container section about-grid"><figure class="portrait"><img src="images/Angelo_Mele.jpg" width="380" height="540" alt="Portrait of Angelo Mele"></figure><div><p class="lead">{e(P["intro"])}</p><p>{e(P["bio"])}</p><h2>Research interests</h2><ul class="related"><li>Economics of networks and strategic interactions</li><li>Structural econometrics and scalable statistical methods</li><li>Causal inference, experimentation and pricing</li><li>AI, economic agents and computational social science</li></ul><div class="action-row">{link("Academic CV ↗",P["cv"],"button primary")}{link("Contact","contact.html","button secondary")}</div></div></section>')
layout('contact','Contact','Contact Angelo Mele.',header('Contact','Get in touch','For research collaboration and professional inquiries.')+f'<section class="container section narrow contact"><h2>Email</h2><p>{link(P["email"],"mailto:"+P["email"])}</p><h2>Elsewhere</h2><p>{link("GitHub",P["github"])} · {link("LinkedIn",P["linkedin"])} · {link("Google Scholar search",P["scholar"])}</p></section>')
layout('links','Links','Academic seminar links.',header('Resources','Links')+'<section class="container section narrow"><h2>Seminars</h2><ul class="related"><li>'+link('Carey seminars','https://carey.jhu.edu/faculty-research/seminars-conferences/')+'</li><li>'+link('JHU Economics seminars','https://econ.jhu.edu/research-areas/seminars/')+'</li></ul></section>')
for path,html in PAGES.items():(ROOT/path).write_text(html+'\n')
(ROOT/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join('<url><loc>https://meleangelo.github.io/'+('' if x=='index.html' else x)+'</loc></url>' for x in PAGES)+'</urlset>\n')
# Undated source updates use a stable GUID and omit invented exact publication dates.
feed='<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0"><channel><title>Angelo Mele — Research &amp; career updates</title><link>https://meleangelo.github.io/writing.html</link><description>Updates from Angelo Mele</description>'
for i,x in enumerate(UPDATES):
  feed+='<item><title>'+xml_escape(x['date'])+'</title><link>https://meleangelo.github.io/writing.html</link><guid isPermaLink="false">amele-update-'+slug(x['date'])+'-'+str(i)+'</guid><description>'+xml_escape(re.sub(r'<[^>]+>','',md(x['text'])))+'</description></item>'
(ROOT/'feed.xml').write_text(feed+'</channel></rss>\n')
(ROOT/'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: https://meleangelo.github.io/sitemap.xml\n')
print('Built',len(PAGES),'pages;',len(PAPERS),'research entries;',len(UPDATES),'updates.')
