# Vejetaryen modu testi: yemez=['et'] iken hiçbir menüde etli yemek çıkmamalı
from playwright.sync_api import sync_playwright
import http.server, threading, functools, json, re
from collections import Counter
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 8791), functools.partial(Q, directory='/home/claude/np-repo')); threading.Thread(target=srv.serve_forever, daemon=True).start()
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 390, 'height': 844}); err = []; pg.on('pageerror', lambda e: err.append(str(e)))
    pg.goto('http://127.0.0.1:8791/index.html'); pg.wait_for_timeout(800)
    res = pg.evaluate("""()=>{
      D = { surum: 2, kisi: 4, menuler: {}, modlar: {}, yasakli: [], oy: {}, ekli: [], misafirGunler: [], saglikli: {}, yemez: ['et'], kurulum: 1 };
      const out = {}; const t0 = bugun();
      for (const g of [0, 'v', 'g', 'p', 'c', 'gl', 'sp', 'dy', 'sf', 'o', 'r']) {
        gun = g; const L = [];
        for (let i = 0; i < 120; i++) { const t = gunEkle(t0, i);
          if (g === 0 && i % 7 === 5) D.misafirGunler.push(gunAnahtari(t));
          const m = menuAl(t); L.push(Object.fromEntries(Object.entries(m).filter(([k]) => k !== 'pisti').map(([k, v]) => [k, yemek(v)]))); }
        out[g] = L; }
      gun = 's'; out.s = []; for (let i = 0; i < 60; i++) { const m = saglikliAl(gunEkle(t0, i)); out.s.push(Object.fromEntries(Object.entries(m).map(([k, v]) => [k, yemek(v)]))); }
      out.k = []; for (const kt of ['gun', 'kahvalti']) { D.kTur = kt; D.modlar['k:' + kt] = {}; for (let i = 0; i < 60; i++) { const m = kAl(gunEkle(t0, i)); out.k.push(Object.fromEntries(Object.entries(m).map(([k, v]) => [k, yemek(v)]))); } }
      return out; }""")
    pg.screenshot(path='/home/claude/np-repo/kaynak/ekran-vej.png', full_page=True)
    b.close()
srv.shutdown()
print('js hata', err)
kotu = Counter(); bos = Counter(); say = Counter()
for g, L in res.items():
    for m in L:
        for k, y in m.items():
            if not y: bos[(g, k)] += 1; continue
            say[g] += 1
            if 'vej' not in y['f'] and 'yok' not in y['f'] and 'meyve' not in y['f']: kotu[(g, k, y['ad'])] += 1
print('etli çıkan', len(kotu), list(kotu)[:20])
print('boş kalan', dict(bos))
v = res['0']
print('ev menüsü ana tür', Counter(m['ana']['tur'] for m in v if m.get('ana')))
print('farklı ana (120 gün)', len({m['ana']['id'] for m in v if m.get('ana')}))
print('misafir ana', Counter(m['ana']['ad'] for i, m in enumerate(v) if i % 7 == 5 and m.get('ana')).most_common(8))
for m in res['v'][:5]: print(' | '.join((m[k]['ad'] if m.get(k) else '-') for k in ('corba', 'ana', 'yan', 'salata', 'tatli')))
