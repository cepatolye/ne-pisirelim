from playwright.sync_api import sync_playwright
import http.server, threading, functools, json
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8797),functools.partial(Q,directory='/home/claude/np-repo')); threading.Thread(target=srv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(); pg.add_init_script('window.__test=1'); err=[]; pg.on('pageerror',lambda e:err.append(str(e)))
    pg.goto('http://127.0.0.1:8797/index.html'); pg.wait_for_timeout(300)
    ilk=pg.evaluate("YEMEKLER.filter(y=>y.f.includes('olmaz0')).map(y=>y.id)")
    for ad,yas in [('kardeş v2',ilk),('yeni kullanıcı v2',[]),('kardeş bir tanesini geri açmış',ilk[1:])]:
        st={'surum':2,'kisi':5,'menuler':{},'modlar':{},'yasakli':yas,'oy':{},'ekli':[],'misafirGunler':[],'saglikli':{}}
        pg.evaluate(f"localStorage.setItem('nePisirelim.v1', JSON.stringify({json.dumps(st)}))"); pg.reload(); pg.wait_for_timeout(300)
        r=pg.evaluate("({kisitli:D.kisitli,yasak:D.yasakli.length,kuzu:D.yasakli.includes(YEMEKLER.find(y=>y.ad==='Büryan').id)})")
        pg.reload(); pg.wait_for_timeout(200)
        r2=pg.evaluate("D.yasakli.length")
        print(ad, r, 'yeniden açınca', r2)
    print('hata',err); b.close()
srv.shutdown()
