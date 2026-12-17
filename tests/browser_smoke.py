"""Exercise the published interface at phone and desktop sizes."""
from functools import partial
from http.server import SimpleHTTPRequestHandler,ThreadingHTTPServer
from pathlib import Path
import os,threading
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
def exercise(page,url):
    errors=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.add_init_script("Object.defineProperty(navigator,'globalPrivacyControl',{get:()=>true})")
    page.goto(url,wait_until='domcontentloaded',timeout=90000)
    page.locator('#work').wait_for(timeout=45000)
    assert page.title() and page.locator('link[rel=canonical]').count()==1
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    assert 'Commodore 64' in page.inner_text('#feature')
    page.fill('#find','5150')
    assert page.locator('#feature a[href*="pcpressibm5150.pdf"]').count()==1
    assert 'Internet Archive' in page.inner_text('#feature')
    page.fill('#find','C64')
    assert page.inner_text('#count') == '1 machine'
    assert 'Commodore 64' in page.inner_text('#feature')
    page.fill('#find','Commodore 64')
    page.click('#feature button')
    assert '1,985.04' in page.inner_text('#bill')
    page.fill('#budget','100')
    assert 'over budget' in page.inner_text('#bill')
    page.select_option('#market','CAD')
    page.click('#canada')
    assert '149' in page.inner_text('#feature')
    page.click('#compare')
    assert page.locator('#shelf button').count()==2
    assert '1,099' in page.inner_text('#feature')
    page.locator('#shelf button').last.click()
    assert '399' in page.inner_text('#feature')
    page.fill('#find','mini')
    assert '629' in page.inner_text('#feature')
    page.click('#feature button')
    assert 'CAD' in page.inner_text('#bill')
    page.fill('#find','nonexistent product')
    assert 'No matching' in page.inner_text('#feature')
    page.fill('#find','mini')
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    before=page.inner_text("#feature")
    page.click('#share')
    assert '#' in page.url
    page.reload(wait_until='domcontentloaded',timeout=90000)
    page.locator('#work').wait_for(timeout=45000)
    assert page.inner_text("#feature")==before
    assert not errors,errors
if __name__=='__main__':
    live=os.environ.get('LIVE_URL')
    server=ThreadingHTTPServer(('127.0.0.1',0),partial(SimpleHTTPRequestHandler,directory=str(ROOT/'dist')))
    threading.Thread(target=server.serve_forever,daemon=True).start()
    with sync_playwright() as p:
        proxy={'server':os.environ['HTTPS_PROXY']} if live and 'HTTPS_PROXY' in os.environ else None
        browser=p.chromium.launch(proxy=proxy)
        for width in (1280,320):
            page=browser.new_page(viewport=dict(width=width,height=880),ignore_https_errors=bool(live and proxy))
            exercise(page,live or f'http://127.0.0.1:{server.server_port}/')
            print('Passed',width,flush=True)
            page.close()
        browser.close()
    server.shutdown()
