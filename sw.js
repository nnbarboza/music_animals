const CACHE='ma-v0.2.2';
self.addEventListener('install',e=>self.skipWaiting());
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==CACHE).map(k=>caches.delete(k)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{
  const r=e.request;if(r.method!=='GET')return;
  const u=new URL(r.url);
  if(u.hostname.includes('script.google'))return; // backend: nunca cachear
  const esHtml=r.mode==='navigate'||u.pathname.endsWith('.html')||u.pathname.includes('/content/');
  if(esHtml){e.respondWith(fetch(r).then(res=>{if(res.ok){const c=res.clone();caches.open(CACHE).then(x=>x.put(r,c));}return res;}).catch(()=>caches.match(r)));return;}
  e.respondWith(caches.open(CACHE).then(c=>c.match(r).then(hit=>{const red=fetch(r).then(res=>{if(res.ok)c.put(r,res.clone());return res;}).catch(()=>hit);return hit||red;})));
});
