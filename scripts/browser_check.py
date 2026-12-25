#!/usr/bin/env python3
"""Browser QA, optional dependency: pip install playwright; install Chromium."""
import subprocess, time, pathlib, sys, os
from playwright.sync_api import sync_playwright
ROOT=pathlib.Path(__file__).resolve().parents[1]
server=subprocess.Popen([sys.executable,'-m','http.server','8765','--bind','127.0.0.1'],cwd=ROOT,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
time.sleep(.5)
try:
 with sync_playwright() as p:
  kwargs={'executable_path':os.environ['CHROMIUM_PATH']} if 'CHROMIUM_PATH' in os.environ else {}
  browser=p.chromium.launch(**kwargs,args=['--no-sandbox'])
  errors=[]
  for name,w,h in [('desktop',1440,1050),('tablet',768,1024),('mobile',390,844)]:
   page=browser.new_page(viewport={'width':w,'height':h},device_scale_factor=1,color_scheme='light')
   page.on('pageerror',lambda err: errors.append(str(err)))
   base='http://127.0.0.1:8765/'
   for path in ['index.html','research.html','projects.html','publications.html','software.html','writing.html','teaching.html','about.html','contact.html','links.html']:
    response=page.goto(base+path)
    assert response.status==200, (path,response.status)
    page.wait_for_load_state('networkidle')
    assert page.evaluate('document.documentElement.scrollWidth <= window.innerWidth'),(name,path,'horizontal overflow')
    assert page.locator('h1').count()==1,(name,path)
    if name=='desktop' and path=='index.html':
      assert page.locator('img').first.evaluate('el => el.complete && el.naturalWidth > 0')
    if path=='index.html':page.screenshot(path=str(ROOT/f'docs/preview/home-{name}.jpg'),type='jpeg',quality=85,full_page=True)
    if name=='desktop' and path in ['publications.html','research.html','projects.html','software.html','writing.html','teaching.html','about.html','contact.html']:
      page.screenshot(path=str(ROOT/f'docs/preview/{path[:-5]}-desktop.jpg'),type='jpeg',quality=85,full_page=False)
   page.goto(base+'publications.html')
   assert page.locator('.publication:visible').count()==25
   page.locator('#paper-search').fill('software dependency networks')
   assert page.locator('.publication:visible').count()>=1
   page.locator('#status-filter').select_option('Published')
   assert page.locator('.publication:visible').count()==1
   page.locator('#reset-filters').click()
   assert page.locator('.publication:visible').count()==25
   page.locator('#year-filter').select_option('2023')
   assert page.locator('.publication:visible').count()==4
   page.locator('#reset-filters').click()
   page.locator('#topic-filter').select_option('Network econometrics')
   assert page.locator('.publication:visible').count()>0
   page.locator('#paper-search').fill('abcdefghijklmno')
   assert page.locator('#empty-results').is_visible()
   page.locator('#reset-filters').click()
   if name=='mobile':
    page.locator('.nav-toggle').click(); assert page.locator('#nav').is_visible()
    page.keyboard.press('Escape'); assert not page.locator('#nav').is_visible()
   page.locator('.theme-toggle').click(); assert page.locator('html').get_attribute('data-theme')=='dark'
   page.goto(base+'index.html'); assert page.locator('html').get_attribute('data-theme')=='dark'
   if name=='desktop':page.screenshot(path=str(ROOT/'docs/preview/home-dark.jpg'),type='jpeg',quality=85,full_page=False)
   page.close()
  browser.close()
  assert not errors, errors
 print('PASS: all 10 pages at desktop/tablet/mobile; filters, responsive menu, persistent theme; no Javascript errors or horizontal overflow.')
finally:
 server.terminate();server.wait()
