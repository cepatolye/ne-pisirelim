from playwright.sync_api import sync_playwright
import http.server, threading, functools, collections
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8801),functools.partial(Q,directory='/home/claude/np-repo')); threading.Thread(target=srv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':390,'height':844}); err=[]; pg.on('pageerror',lambda e:err.append(str(e)))
    pg.goto('http://127.0.0.1:8801/index.html'); pg.wait_for_timeout(400)
    print('kurulum açıldı:', pg.locator('#kTamam').count())
    pg.screenshot(path='ekran-kurulum.png')
    pg.select_option('#kKisi','3'); pg.select_option('#kYore','Ege'); pg.click('[data-yemez="balik"]'); pg.click('[data-yemez="patlican"]'); pg.click('#kTamam'); pg.wait_for_timeout(300)
    print('D:', pg.evaluate("({kisi:D.kisi,yore:D.yore,yemez:D.yemez,kurulum:D.kurulum})"), '| başlık:', pg.locator('#tarih').inner_text())
    r=pg.evaluate("""()=>{gun=0;D.menuler={};const out=[];const t0=bugun();for(let i=0;i<365;i++){const m=menuAl(gunEkle(t0,i));for(const k of ['corba','ana','yan','salata','tatli']){const y=yemek(m[k]);if(y)out.push(y);}}return {yasak:out.filter(y=>yenmez(y)).length, ege:out.filter(y=>(y.b||[]).includes('Ege')).length, top:out.length};}""")
    print('bugün/yarın 1 yıl:', r)
    pg.reload(); pg.wait_for_timeout(300); print('ikinci açılışta kurulum yok:', pg.locator('#kTamam').count()==0)
    pg.click('#ayarBtn'); pg.wait_for_timeout(200); print('ayarlarda seçili:', pg.locator('.pencere [data-yemez].secili').count())
    print('hata',err); b.close()
srv.shutdown()
