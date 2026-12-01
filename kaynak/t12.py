from playwright.sync_api import sync_playwright
import http.server, threading, functools
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8803),functools.partial(Q,directory='/home/claude/np-repo')); threading.Thread(target=srv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':390,'height':844}); pg.add_init_script('window.__test=1'); err=[]; pg.on('pageerror',lambda e:err.append(str(e)))
    pg.goto('http://127.0.0.1:8803/index.html'); pg.wait_for_timeout(300)
    bugun=pg.locator('.ad').nth(1).inner_text()
    pg.evaluate("gun=isNaN(+'h')?'h':+'h';ciz()"); pg.wait_for_timeout(300)
    print('gün kartı', pg.locator('.gunk').count(), '| bugün ana aynı mı:', pg.locator('.gunk .ana').first.inner_text()==bugun)
    once=pg.locator('.gunk .ana').nth(3).inner_text(); pg.click('[data-hdegis="3"]'); pg.wait_for_timeout(200)
    print('değişti:', once, '→', pg.locator('.gunk .ana').nth(3).inner_text(), '| sekme hâlâ hafta:', pg.locator('.gunk').count()==7)
    al=pg.locator('.alis .ad2').all_inner_texts(); print('liste', len(al), al[:25])
    print('evde var:', pg.locator('p.soluk').last.inner_text()[:200])
    pg.locator('.alis input').first.check(); pg.wait_for_timeout(100); print('işaret kaydı:', pg.evaluate("D.alisIsaret"))
    pg.screenshot(path='ekran-hafta.png', full_page=True)
    print('hata',err); b.close()
srv.shutdown()
