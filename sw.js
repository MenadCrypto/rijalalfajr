const CACHE="raf-v111";
const ASSETS=["./","./index.html","./manifest.json","./icon-192.png","./icon-192.png?v=7","./icon-512.png","./mosque.png","./quran-hafs.js","./quran-warsh.js","./raf-ai-config.js","./founder.jpg"];
self.addEventListener("install",e=>{e.waitUntil(caches.open(CACHE).then(c=>c.addAll(ASSETS)).then(()=>self.skipWaiting()));});
self.addEventListener("activate",e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==CACHE).map(k=>caches.delete(k)))).then(()=>self.clients.claim()));});
self.addEventListener("fetch",e=>{e.respondWith(caches.match(e.request).then(r=>r||fetch(e.request).then(res=>{const cp=res.clone();caches.open(CACHE).then(c=>c.put(e.request,cp));return res;}).catch(()=>caches.match("./index.html"))));});
