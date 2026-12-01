from playwright.sync_api import sync_playwright
import http.server, threading, functools, json
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8799),functools.partial(Q,directory='/home/claude/np-repo')); threading.Thread(target=srv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(); pg.add_init_script('window.__test=1'); err=[]; pg.on('pageerror',lambda e:err.append(str(e)))
    pg.goto('http://127.0.0.1:8799/index.html'); pg.wait_for_timeout(300)
    pg.click('#ayarBtn'); print('başkası seçeneği görüyor mu:', pg.locator('#menuTur').count())
    pg.evaluate("localStorage.clear()"); pg.goto('http://127.0.0.1:8799/index.html?ev=bizim'); pg.wait_for_timeout(300)
    print('gizli link:', pg.evaluate("({kisitli:D.kisitli,yasak:D.yasakli.length,kisi:D.kisi,adres:location.search})"))
    pg.click('#ayarBtn'); print('aile seçeneği görüyor mu:', pg.locator('#menuTur').count())
    pg.select_option('#menuTur','0'); pg.wait_for_timeout(200); pg.click('#ayarBtn')
    print('genele geçince seçenek duruyor mu:', pg.locator('#menuTur').count())
    print('hata',err); b.close()
srv.shutdown()
