from playwright.sync_api import sync_playwright
import http.server, threading, functools, collections
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8800),functools.partial(Q,directory='/home/claude/np-repo')); threading.Thread(target=srv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':390,'height':844}); pg.add_init_script('window.__test=1'); err=[]; pg.on('pageerror',lambda e:err.append(str(e)))
    pg.goto('http://127.0.0.1:8800/index.html'); pg.wait_for_timeout(300)
    for m in pg.evaluate("MUTFAKLAR.map(x=>x[0])"):
        r=pg.evaluate(f"""()=>{{gun='w';D.mutfak='{m}';const out=[];const t0=bugun();for(let i=0;i<120;i++){{const mm=menuAl(gunEkle(t0,i));out.push(['corba','ana','yan','salata','tatli'].map(k=>yemek(mm[k])));}}gun=0;return out;}}""")
        bos=sum(1 for d in r for y in d if y is None); tot=sum(1 for d in r for y in d if y and 'yok' not in y['f'])
        ic=sum(1 for d in r for y in d if y and y.get('dm')==m)
        print(m, 'boş',bos,'mutfaktan',round(ic/tot,2),'ana',len(set(d[1]['ad'] for d in r)),'|',' · '.join(y['ad'] if y else '-' for y in r[0]))
    dn=pg.evaluate("""()=>{let c=0;for(const g of [0,'g','o','p','r','b']){gun=g;D.bolge='Ege';D.modlar={};D.menuler={};const t0=bugun();for(let i=0;i<100;i++){const m=menuKur(gunEkle(t0,i));for(const v of Object.values(m)){const y=yemek(v);if(y&&bayrak(y,'dunya'))c++;}}}gun=0;return c;}""")
    print('diğer sekmelerde dünya', dn)
    pg.evaluate("localStorage.clear()"); pg.reload(); pg.wait_for_timeout(300)
    pg.evaluate("gun=isNaN(+'w')?'w':+'w';ciz()"); pg.wait_for_timeout(200); pg.click('[data-mutfak="İtalyan"]'); pg.wait_for_timeout(200)
    pg.screenshot(path='ekran-dunya.png', full_page=True)
    print('hata',err); b.close()
srv.shutdown()
