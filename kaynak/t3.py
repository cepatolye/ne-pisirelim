from playwright.sync_api import sync_playwright
import http.server, threading, functools, collections, json
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8794),functools.partial(Q,directory='/home/claude/np-repo')); threading.Thread(target=srv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':390,'height':844}); pg.add_init_script('window.__test=1'); err=[]; pg.on('pageerror',lambda e:err.append(str(e)))
    pg.goto('http://127.0.0.1:8794/index.html'); pg.wait_for_timeout(400)
    # göç
    eski={'menuler':{},'yasakli':[],'oy':{},'ekli':[],'misafirGunler':[],'genel':{'2026-11-29':{'ana':153}}}
    pg.evaluate(f"localStorage.setItem('nePisirelim.v1', JSON.stringify({json.dumps(eski)}))"); pg.reload(); pg.wait_for_timeout(400)
    r=pg.evaluate("""()=>{const out={surum:D.surum,kisi:D.kisi,yasak:D.yasakli.length,g:Object.keys(D.modlar.g||{}).length};gun=0;let olmaz=0,genel=0;const t0=bugun();for(let i=0;i<365;i++){const m=menuAl(gunEkle(t0,i));for(const k of ['corba','ana','yan','salata','tatli']){const y=yemek(m[k]);if(y&&bayrak(y,'olmaz'))olmaz++;if(y&&(bayrak(y,'genel')||bayrak(y,'saray')))genel++;}}out.olmaz=olmaz;out.genel=genel;return out;}""")
    print('göç:',r)
    pg.evaluate("localStorage.clear()"); pg.reload(); pg.wait_for_timeout(300)
    print('yeni kullanıcı:', pg.evaluate("({surum:D.surum,kisi:D.kisi,yasak:D.yasakli.length})"))
    for mod in ['g','o','p','r']:
        r=pg.evaluate(f"""()=>{{gun='{mod}';const out=[];const t0=bugun();for(let i=0;i<200;i++){{const m=menuAl(gunEkle(t0,i));out.push(Object.fromEntries(Object.entries(m).filter(([k])=>k!=='pisti').map(([k,v])=>[k,yemek(v)])));}}gun=0;return out;}}""")
        bos=collections.Counter(k for d in r for k,v in d.items() if v is None)
        ana=collections.Counter(d['ana']['ad'] for d in r)
        print(f'--- {mod}: boş', dict(bos), ' farklı ana', len(ana), ' en sık', ana.most_common(3))
        if mod=='o': print('   osmanlı oranı', round(sum('osmanli' in v['f'] for d in r for k,v in d.items() if v and 'yok' not in v['f'])/sum(1 for d in r for k,v in d.items() if v and 'yok' not in v['f']),2))
        if mod=='p': print('   uzun süreli', [(v['ad'],v['sure']) for d in r for k,v in d.items() if v and v.get('sure',0)>40][:5], ' zahmetli', sum('zahmetli' in v['f'] or 'islat' in v['f'] for d in r for v in d.values() if v))
        if mod=='r':
            print('   tatlı', collections.Counter(d['tatli']['ad'] for d in r).most_common(5))
            print('   çorba', collections.Counter(d['corba']['ad'] for d in r).most_common(4))
            print('   sahur', collections.Counter(d['sahur']['ad'] for d in r).most_common(4))
    pg.evaluate("localStorage.clear()"); pg.reload(); pg.wait_for_timeout(300)
    for g in ['0','o','r','p']:
        pg.evaluate(f"gun=isNaN(+'{g}')?'{g}':+'{g}';ciz()"); pg.wait_for_timeout(250); pg.screenshot(path=f'/home/claude/np-repo/kaynak/ekran-{g}.png', full_page=True)
    pg.evaluate("gun=isNaN(+'o')?'o':+'o';ciz()"); pg.wait_for_timeout(200)
    pg.locator('[data-tarif]').nth(1).click(); pg.wait_for_timeout(300)
    pg.screenshot(path='/home/claude/np-repo/kaynak/ekran-tarif.png')
    print('tarif penceresi:', pg.locator('.tarif h2').inner_text(), '| adım', pg.locator('.tarif ol li').count())
    pg.click('[data-kapat]'); pg.evaluate("gun=isNaN(+'s')?'s':+'s';ciz()"); pg.wait_for_timeout(200)
    print('sağlıklı tarifli satır', pg.locator('[data-tarif]').count())
    # tüm tarifleri açıp hata kontrolü
    n=pg.evaluate("()=>{let n=0;for(const y of tumYemekler())if(y.tarif){tarifGoster(y);document.querySelector('.perde').remove();n++;}return n;}")
    print('açılan tarif', n, 'hata', err)
    b.close()
srv.shutdown()
