from playwright.sync_api import sync_playwright
import http.server, threading, functools, json, collections
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8798),functools.partial(Q,directory='/home/claude/np-repo')); threading.Thread(target=srv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(); pg.add_init_script('window.__test=1'); err=[]; pg.on('pageerror',lambda e:err.append(str(e)))
    pg.goto('http://127.0.0.1:8798/index.html'); pg.wait_for_timeout(300)
    q="""()=>{gun=0;D.menuler={};const out=[];const t0=bugun();for(let i=0;i<365;i++){const m=menuAl(gunEkle(t0,i));out.push(yemek(m.ana));}return {farkli:new Set(out.map(y=>y.id)).size, genel:out.filter(y=>bayrak(y,'genel')||bayrak(y,'saray')).length, olmaz:out.filter(y=>bayrak(y,'olmaz')).length, kd:out.filter(y=>bayrak(y,'karadeniz')).length};}"""
    print('başkası:', pg.evaluate(q))
    ilk=pg.evaluate("YEMEKLER.filter(y=>y.f.includes('olmaz0')).map(y=>y.id)")
    st={'surum':2,'kisi':5,'menuler':{},'modlar':{},'yasakli':ilk,'oy':{},'ekli':[],'misafirGunler':[],'saglikli':{}}
    pg.evaluate(f"localStorage.setItem('nePisirelim.v1', JSON.stringify({json.dumps(st)}))"); pg.reload(); pg.wait_for_timeout(300)
    print('kardeş:', pg.evaluate(q))
    # ayardan geçiş
    pg.click('#ayarBtn'); pg.select_option('#menuTur','0'); pg.wait_for_timeout(200)
    print('kardeş → genel:', pg.evaluate("({kisitli:D.kisitli,yasak:D.yasakli.length})"))
    pg.click('#ayarBtn'); pg.select_option('#menuTur','1'); pg.wait_for_timeout(200)
    print('geri → bizim ev:', pg.evaluate("({kisitli:D.kisitli,yasak:D.yasakli.length})"))
    print('hata',err); b.close()
srv.shutdown()
