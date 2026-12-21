const ONBELLEK='ne-pisirelim-v52';
const RESIMLER='ne-pisirelim-resim-v3'; // yemek resimleri: bir kez iner, sürüm değişince silinmez
const DOSYALAR=['./','./index.html','./kart.png','./manifest.webmanifest','./ikon-192.png','./ikon-512.png'];
self.addEventListener('install',e=>e.waitUntil(caches.open(ONBELLEK).then(c=>c.addAll(DOSYALAR)).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k.startsWith('ne-pisirelim-')&&k!==ONBELLEK&&k!==RESIMLER).map(k=>caches.delete(k)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{
  const u=new URL(e.request.url);
  if(e.request.method!=='GET'||u.origin!==location.origin)return;
  if(u.pathname.includes('/resim/')){
    e.respondWith(caches.match(e.request).then(v=>v||fetch(e.request).then(r=>{if(r.ok&&r.type==='basic'){const k=r.clone();caches.open(RESIMLER).then(c=>c.put(e.request,k)).catch(()=>{});}return r;})));
    return;
  }
  e.respondWith(fetch(e.request).then(r=>{if(r.ok&&r.type==='basic'){const k=r.clone();caches.open(ONBELLEK).then(c=>c.put(e.request,k));}return r;}).catch(()=>caches.match(e.request).then(r=>r||caches.match('./index.html'))));
});
