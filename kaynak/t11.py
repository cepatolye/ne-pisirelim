from playwright.sync_api import sync_playwright
import http.server, threading, functools, collections
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8802),functools.partial(Q,directory='/home/claude/np-repo')); threading.Thread(target=srv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':390,'height':844}); err=[]; pg.on('pageerror',lambda e:err.append(str(e)))
    pg.goto('http://127.0.0.1:8802/index.html'); pg.wait_for_timeout(300); pg.evaluate("document.querySelector('.perde')?.remove()")
    for tur in ['gun','kahvalti']:
        r=pg.evaluate(f"""()=>{{gun='k';D.kTur='{tur}';D.modlar={{}};const out=[];const t0=bugun();for(let i=0;i<60;i++){{const m=kAl(gunEkle(t0,i));out.push(Object.values(m).map(v=>yemek(v)));}}gun=0;return out;}}""")
        bos=sum(1 for d in r for y in d if y is None); ayni=sum(1 for d in r if len(set(y['id'] for y in d if y))<len(d))
        print(tur,'boş',bos,'aynı satır',ayni,'|',' · '.join(y['ad'] for y in r[0]))
    pg.evaluate("D.kTur='gun'"); pg.evaluate("gun=isNaN(+'k')?'k':+'k';ciz()"); pg.wait_for_timeout(200); pg.screenshot(path='ekran-gun.png', full_page=True)
    pg.click('[data-kdegis="gt1"]'); pg.wait_for_timeout(100); pg.locator('[data-tarif]').first.click(); pg.wait_for_timeout(200)
    print('tarif:', pg.locator('.tarif h2').inner_text()); pg.click('[data-kapat]')
    pg.click('[data-ktur="kahvalti"]'); pg.wait_for_timeout(200); pg.screenshot(path='ekran-kahvalti.png', full_page=True)
    print('wa metni:', pg.evaluate("menuMetni(bugun(), kAl(bugun()))").replace('\n',' / '))
    print('hata',err); b.close()
srv.shutdown()
