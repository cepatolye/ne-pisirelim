from playwright.sync_api import sync_playwright
import http.server, threading, functools, collections
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8795),functools.partial(Q,directory='/home/claude/np-repo')); threading.Thread(target=srv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':390,'height':844}); pg.add_init_script('window.__test=1'); err=[]; pg.on('pageerror',lambda e:err.append(str(e)))
    pg.goto('http://127.0.0.1:8795/index.html'); pg.wait_for_timeout(400)
    for bol in ['Marmara','Ege','Akdeniz','İç Anadolu','Karadeniz','Doğu Anadolu','Güneydoğu']:
        r=pg.evaluate(f"""()=>{{gun='b';D.bolge='{bol}';const out=[];const t0=bugun();for(let i=0;i<120;i++){{const m=menuAl(gunEkle(t0,i));out.push(['corba','ana','yan','salata','tatli'].map(k=>yemek(m[k])));}}gun=0;return out;}}""")
        bos=sum(1 for d in r for y in d if y is None)
        bolgeden=sum(1 for d in r for y in d if y and bol in (y.get('b') or []))
        tot=sum(1 for d in r for y in d if y and 'yok' not in y['f'])
        kd=sum(1 for d in r for y in d if y and 'karadeniz' in y['f'])
        print(f"{bol}: boş {bos}, bölgeden {round(bolgeden/tot,2)}, farklı ana {len(set(d[1]['ad'] for d in r))}, karadeniz {kd}", '|', ' · '.join(y['ad'] if y else '-' for y in r[0]))
    # Karadeniz diğer sekmelerde çıkmamalı
    kd=pg.evaluate("""()=>{let c=0;for(const g of [0,'g','o','p','r']){gun=g;D.modlar={};D.menuler={};const t0=bugun();for(let i=0;i<150;i++){const m=menuKur(gunEkle(t0,i));for(const v of Object.values(m)){const y=yemek(v);if(y&&bayrak(y,'karadeniz'))c++;}}}gun=0;return c;}""")
    print('diğer sekmelerde karadeniz', kd)
    pg.evaluate("localStorage.clear()"); pg.reload(); pg.wait_for_timeout(300)
    pg.evaluate("gun=isNaN(+'b')?'b':+'b';ciz()"); pg.wait_for_timeout(200); pg.click('[data-bolge="Doğu Anadolu"]'); pg.wait_for_timeout(200)
    pg.screenshot(path='ekran-bolge.png', full_page=True)
    pg.evaluate("gun=isNaN(+'d')?'d':+'d';ciz()"); pg.wait_for_timeout(200)
    for k in ['kiyma','patates','patlican','domates','biber','yogurt','pirinc','mercimek']: pg.click(f'[data-malz="{k}"]'); pg.wait_for_timeout(60)
    print('dolap tam', pg.evaluate("document.querySelectorAll('.bolum-baslik').length"), pg.locator('.govde .ad').all_inner_texts()[:12])
    print('eksikler', pg.locator('.eksik').all_inner_texts()[:6])
    pg.screenshot(path='ekran-dolap.png', full_page=True)
    pg.locator('.govde[data-tarif]').first.click(); pg.wait_for_timeout(200)
    print('tarif açıldı', pg.locator('.tarif h2').inner_text())
    print('hata', err); b.close()
srv.shutdown()
