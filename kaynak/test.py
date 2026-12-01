from playwright.sync_api import sync_playwright
import http.server, threading, functools, json
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8790),functools.partial(Q,directory='/home/claude/np-repo')); threading.Thread(target=srv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':390,'height':844}); err=[]; pg.on('pageerror',lambda e:err.append(str(e)))
    pg.goto('http://127.0.0.1:8790/index.html'); pg.wait_for_timeout(800)
    pg.screenshot(path='/home/claude/np-repo/kaynak/ekran1.png', full_page=True)
    res=pg.evaluate("""()=>{
      const out=[]; const t0=bugun();
      for(let i=0;i<365;i++){ const t=gunEkle(t0,i); const m=menuAl(t);
        out.push({g:gunAnahtari(t),gun:t.getDay(),ay:t.getMonth()+1,...Object.fromEntries(Object.entries(m).filter(([k])=>k!=='pisti').map(([k,v])=>[k,yemek(v)]))}); }
      return out; }""")
    print('hata',err)
    b.close()
srv.shutdown()
prob=[]
from collections import Counter
for i,d in enumerate(res):
    a=d['ana']; 
    if not a: prob.append((d['g'],'ana yok')); continue
    prev=[res[j]['ana']['id'] for j in range(max(0,i-14),i) if res[j]['ana']]
    if a['id'] in prev: prob.append((d['g'],'ana tekrar 14g',a['ad']))
    if i and res[i-1]['ana'] and res[i-1]['ana']['tur']==a['tur']: prob.append((d['g'],'ard arda tür',a['tur']))
    w=[res[j]['ana']['tur'] for j in range(max(0,i-6),i+1)]
    if w.count('Bakliyat')>2: prob.append((d['g'],'bakliyat>2'))
    if w.count('Balık')>1: prob.append((d['g'],'balık>1'))
    if 'zahmetli' in a['f'] and d['gun'] not in (0,6): prob.append((d['g'],'hafta içi zahmetli',a['ad']))
    if a['ay'] and d['ay'] not in a['ay']: prob.append((d['g'],'mevsim dışı',a['ad']))
    c=d['corba']
    if a['tur']=='Bakliyat' and c and (c['tur']=='Bakliyat' or 'nohut' in c['f']): prob.append((d['g'],'bakliyat+bakliyat çorba'))
    y=d['yan']
    if ('pilavyok' in a['f'] or a['tur'] in('Hamur','Balık')) and y and 'yok' not in y['f']: prob.append((d['g'],'pilav gelmemeli',a['ad'],y['ad']))
    if 'patates' in a['f'] and y and y['tur']=='Patates': prob.append((d['g'],'patates+patates'))
    s=d['salata']
    if 'patates' in a['f'] and s and 'atates' in s['ad']: prob.append((d['g'],'patates salata'))
    t=d['tatli']
    if a['ag']=='Ağır' and t and t['tur']=='Şerbetli': prob.append((d['g'],'ağır+şerbetli'))
    if t and 'ozel' in t['f']: prob.append((d['g'],'özel tatlı'))
    for k in ('corba','salata','tatli','yan'):
        if d[k] and d['ay'] not in d[k]['ay']: prob.append((d['g'],'mevsim dışı',d[k]['ad']))
    if a['ad'].startswith('İnci') and (d['g'][5:]>='04-15' and d['g'][5:]<'07-15'): prob.append((d['g'],'inci kefali yasakta'))
print('sorun sayısı',len(prob)); print(Counter(p[1] for p in prob)); print(prob[:12])
print('tatlı meyve oranı', sum(1 for d in res if d['tatli'] and 'meyve' in d['tatli']['f'])/len(res))
print('ana dağılım', Counter(d['ana']['tur'] for d in res))
print('çorba tekrar (4 gün)', sum(1 for i,d in enumerate(res) if d['corba'] and d['corba']['id'] in [res[j]['corba']['id'] for j in range(max(0,i-4),i) if res[j]['corba']]))
for d in res[:7]: print(d['g'], ' | '.join((d[k]['ad'] if d[k] else '-') for k in ('corba','ana','yan','salata','tatli')))
