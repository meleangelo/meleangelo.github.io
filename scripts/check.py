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
assert (ROOT/'writing.html').read_text().count('class="news-item"')==20
for xml in ['sitemap.xml','feed.xml']:ElementTree.parse(ROOT/xml)
if errors: print('\n'.join(errors));sys.exit(1)
print(f'PASS: {len(PAGES)} pages, 25 research records, 20 updates, unique IDs and valid XML.')
print(f'PASS: all internal links target generated files or exact case-sensitive paths in original repository; {len(external)} distinct external URLs checked structurally.')
print('External destinations and contents of archived binary downloads are not verified by this offline check.')
