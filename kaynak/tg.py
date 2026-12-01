from playwright.sync_api import sync_playwright
import http.server, threading, functools, collections
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8793),functools.partial(Q,directory='/home/claude/np-repo')); threading.Thread(target=srv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':390,'height':844}); pg.add_init_script('window.__test=1'); err=[]; pg.on('pageerror',lambda e:err.append(str(e)))
    pg.goto('http://127.0.0.1:8793/index.html'); pg.wait_for_timeout(500)
    # ev modu 365 gün: genel yemek gelmemeli
    n=pg.evaluate("""()=>{D={menuler:{},yasakli:[],oy:{},ekli:[],misafirGunler:[]};gun=0;let c=0;const t0=bugun();for(let i=0;i<365;i++){const m=menuAl(gunEkle(t0,i));for(const k of ['corba','ana','yan','salata','tatli'])if(yemek(m[k])&&bayrak(yemek(m[k]),'genel'))c++;}return c;}""")
    print('ev modunda genel yemek sayısı', n)
    for ay in (1,7):
        r=pg.evaluate(f"""()=>{{const out=[];gun=0;for(let i=0;i<300;i++){{D={{menuler:{{}},yasakli:[],oy:{{}},ekli:[],misafirGunler:[]}};const t=new Date(2027,{ay-1},12,12);D.misafirGunler=[gunAnahtari(t)];const m=menuKur(t);out.push([yemek(m.ana).ad,yemek(m.ana).f.includes('misafirana'),yemek(m.ara)?.ad,yemek(m.salata)?.ad,yemek(m.tatli)?.ad,yemek(m.tatli)?.f||[],yemek(m.salata)?.f||[]]);}}return out;}}""")
        print('ay',ay,'ana misafirana değil:',sum(1 for x in r if not x[1]),'ara yok:',sum(1 for x in r if not x[2]))
        print('  ana:',collections.Counter(x[0] for x in r).most_common(8))
        print('  ara:',collections.Counter(x[2] for x in r).most_common(7))
        print('  salata:',collections.Counter(x[3] for x in r).most_common(5),' turşu:',sum('tursu' in x[6] for x in r))
        print('  tatlı:',collections.Counter(x[4] for x in r).most_common(6),' günlük/meyve:',sum(('gunluk' in x[5]) or ('meyve' in x[5]) for x in r))
    # genel mod 365 gün
    r=pg.evaluate("""()=>{D={menuler:{},yasakli:[],oy:{},ekli:[],misafirGunler:[]};gun='g';const out=[];const t0=bugun();for(let i=0;i<365;i++){const m=menuAl(gunEkle(t0,i));out.push(['corba','ana','yan','salata','tatli'].map(k=>yemek(m[k])));}gun=0;return out;}""")
    gen=sum(1 for d in r for y in d if y and 'genel' in y['f'] and 'yok' not in y['f']); tot=sum(1 for d in r for y in d if y and 'yok' not in y['f'])
    print('genel modda genel oranı', round(gen/tot,2), ' ana genel oranı', round(sum('genel' in d[1]['f'] for d in r)/365,2))
    rep=sum(1 for i,d in enumerate(r) if d[1]['id'] in [r[j][1]['id'] for j in range(max(0,i-14),i)]); print('genel 14g tekrar', rep)
    for d in r[:5]: print('  ',' | '.join(y['ad'] if y else '-' for y in d))
    pg.evaluate("localStorage.clear()"); pg.reload(); pg.wait_for_timeout(400)
    pg.evaluate("gun=isNaN(+'g')?'g':+'g';ciz()"); pg.wait_for_timeout(300); pg.screenshot(path='/home/claude/np-repo/kaynak/ekran-genel.png')
    print('genel misafir butonu:', pg.locator('#misafirBtn').count())
    pg.evaluate("gun=isNaN(+'0')?'0':+'0';ciz()"); pg.click('#misafirBtn'); pg.wait_for_timeout(300)
    print('misafir satırları:', pg.locator('.etiket').all_inner_texts())
    pg.click('[data-degis="ara"]'); pg.wait_for_timeout(200)
    pg.screenshot(path='/home/claude/np-repo/kaynak/ekran-misafir.png')
    print('hata',err); b.close()
srv.shutdown()
