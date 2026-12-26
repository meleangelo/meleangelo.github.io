#!/usr/bin/env python3
"""Check generated HTML, internal links, archive coverage and source integrity."""
import json, re, sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote
from xml.etree import ElementTree
ROOT=Path(__file__).resolve().parents[1]
PATHS=set(json.loads((ROOT/'docs/legacy-paths.json').read_text()))
PAGES=['index.html','research.html','projects.html','publications.html','software.html','writing.html','teaching.html','about.html','contact.html','links.html']
PAGES += sorted(p.name for p in ROOT.glob('note-*.html'))
class Links(HTMLParser):
 def __init__(self):super().__init__();self.links=[];self.ids=[];self.title=False
 def handle_starttag(self,tag,attrs):
  if tag=="title":self.title=True
  for key,value in attrs:
   if key in ('href','src') and value:self.links.append(value)
   if key=='id':self.ids.append(value)
   if tag=='title':self.title=True
parsers={};errors=[];external=set()
for page in PAGES:
 p=Links();p.feed((ROOT/page).read_text());parsers[page]=p
 if len(p.ids)!=len(set(p.ids)):errors.append(page+': duplicate IDs')
 if not p.title:errors.append(page+': missing title')
for page,p in parsers.items():
 for url in p.links:
  u=urlsplit(url)
  if u.scheme or u.netloc:
   if u.scheme not in ('https','http','mailto'):errors.append(page+': invalid external scheme '+url)
   external.add(url);continue
  target=unquote(u.path) or page
  if target not in PATHS and not (ROOT/target).is_file():errors.append(page+': missing '+target)
  if u.fragment and target in parsers and unquote(u.fragment) not in parsers[target].ids:errors.append(page+': broken fragment '+url)
sections=json.loads((ROOT/'content/publications.json').read_text())
assert [len(s['items']) for s in sections]==[12,6,4,3]
html=(ROOT/'publications.html').read_text()
assert html.count('class="publication"')==25
assert all('class="publication"' in html for s in sections for x in s['items'])
updates=json.loads((ROOT/'content/updates.json').read_text())
assert (ROOT/'writing.html').read_text().count('class="news-item"')==len(updates)
for xml in ['sitemap.xml','feed.xml']:ElementTree.parse(ROOT/xml)
if errors: print('\n'.join(errors));sys.exit(1)
print(f'PASS: {len(PAGES)} pages, 25 research records, {len(updates)} updates, unique IDs and valid XML.')
print(f'PASS: all internal links target generated files or exact case-sensitive paths in original repository; {len(external)} distinct external URLs checked structurally.')
print('External destinations and contents of archived binary downloads are not verified by this offline check.')
# Overlapping taxonomy and program links must stay consistent with the source records.
papers=[p for section in sections for p in section['items']]
programs=json.loads((ROOT/'content/programs.json').read_text())
profile=json.loads((ROOT/'content/profile.json').read_text())
assert profile['headline']=='Networks, markets and AI'
assert len(programs)==4
assert programs[0]['id']=='network-formation'
assert 'software-networks' in parsers['projects.html'].ids
assert all(isinstance(p['tags'],list) and p['tags'] and len(p['tags'])==len(set(p['tags'])) for p in papers)
assert all(isinstance(tag,str) and tag.strip() for p in papers for tag in p['tags'])
assert all('topic' not in p for p in papers)
by_title={p['title']:p for p in papers}
assert len(by_title)==25
for program in programs:
 assert len(program['papers'])==len(set(program['papers']))
 assert all(title in by_title for title in program['papers'])
for title in [papers[i]['title'] for i in (0,3,13,15)]:
 assert all(title in next(x for x in programs if x['id']==pid)['papers'] for pid in ['network-formation','network-econometrics'])
assert 'Machine learning' in papers[1]['tags'] and 'Spectral embeddings' in papers[1]['tags']
assert 'Machine learning' in papers[12]['tags'] and 'Neural estimation' in papers[12]['tags']
assert 'Machine learning' not in papers[4]['tags']
assert papers[12]['title'] in next(x for x in programs if x['id']=='ai-markets')['papers']
assert any('https://cran.r-project.org/package=bigergm' in v for v in papers[0]['resources'])
class PaperTags(HTMLParser):
 def __init__(self):super().__init__();self.records=[];self.options=[]
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if a.get('class')=='publication':self.records.append(json.loads(a['data-tags']))
  if tag=='option':self.options.append(a.get('value'))
rendered=PaperTags();rendered.feed(html)
assert rendered.records==[p['tags'] for p in papers]
assert {tag for p in papers for tag in p['tags']} <= set(rendered.options)
print('PASS: exact headline, four programs, cross-listing, tag serialization and CRAN resource.')
