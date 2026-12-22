const CACHE="raf-v199";
const RT="raf-rt";
const ASSETS=["./","./index.html","./manifest.json","./manifest.json?v=13","./icon-192.png","./icon-192.png?v=12","./icon-512.png","./splash.jpg","./splash.jpg?v=3","./quran-hafs.js","./quran-warsh.js","./raf-ai-config.js","./founder.jpg","./qr.min.js","./mosque.png","./audio/adhan-fajr-dz.mp3?v=1","./audio/adhan-1.mp3","./audio/adhan-2.mp3","./audio/adhan-3.mp3"];
self.addEventListener("install",e=>{e.waitUntil(caches.open(CACHE).then(c=>Promise.all(ASSETS.map(u=>c.add(u).catch(function(){})))).then(()=>self.skipWaiting()));});
self.addEventListener("activate",e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==CACHE&&k!==RT&&k.indexOf("raf-")===0).map(k=>caches.delete(k)))).then(()=>self.clients.claim()));});
self.addEventListener("fetch",e=>{
 var q=e.request;
 if(q.method!=="GET")return;
 var h=null;try{h=q.headers.get("x-inspull");}catch(x){}
 if(h==="1"){e.respondWith(fetch(q).catch(function(){return caches.match(q).then(function(r){return r||Response.error();});}));return;}
 var u=new URL(q.url);
 if(u.origin===location.origin){
  if(q.mode==="navigate"){
  e.respondWith(caches.match(q,{ignoreSearch:true}).then(function(hit){
   function upd(){fetch(q).then(function(r){if(r&&r.status===200){try{caches.open(CACHE).then(function(c){c.put(q,r.clone());});}catch(x){}}}).catch(function(){});}
   if(hit){upd();return hit;}
   return caches.match("./index.html").then(function(h2){if(h2){upd();return h2;}return fetch(q).then(function(r){if(r&&r.status===200){try{caches.open(CACHE).then(function(c){c.put(q,r.clone());});}catch(x){}}return r;}).catch(function(){return Response.error();});});
  }));
  return;
 }
  e.respondWith(caches.match(q).then(function(hit){
   if(hit){fetch(q).then(function(r){if(r&&r.status===200){try{caches.open(CACHE).then(function(c){c.put(q,r.clone());});}catch(x){}}}).catch(function(){});return hit;}
   return fetch(q).then(function(r){if(r&&r.status===200){try{caches.open(CACHE).then(function(c){c.put(q,r.clone());});}catch(x){}}return r;}).catch(function(){return caches.match("./index.html");});
  }));
  return;
 }
 if(q.destination==="video"||u.hostname.indexOf("youtube")>-1||u.hostname.indexOf("googlevideo")>-1)return;
 if(u.hostname.indexOf("firestore")>-1||u.hostname.indexOf("identitytoolkit")>-1||u.hostname.indexOf("securetoken")>-1||u.hostname.indexOf("firebasestorage")>-1)return;
 if(q.destination==="audio"){
  var key=u.href;
  e.respondWith(caches.open(RT).then(function(c){return c.match(key).then(function(hit){
   if(hit)return hit;
   return fetch(new Request(u.href,{mode:q.mode,credentials:q.credentials})).then(function(r){if(r&&(r.status===200||r.type==="opaque")){try{c.put(key,r.clone());}catch(x){}}return r;});
  });}));
  return;
 }
 e.respondWith(caches.open(RT).then(function(c){return c.match(q).then(function(hit){
  if(hit){fetch(q).then(function(r){if(r&&r.status===200&&r.type!=="error"){try{c.put(q,r.clone());}catch(x){}}}).catch(function(){});return hit;}
  return fetch(q).then(function(r){if(r&&r.status===200&&r.type!=="error"){try{c.put(q,r.clone());}catch(x){}}return r;}).catch(function(){return Response.error();});
 });}));
});

self.addEventListener("message",function(e){try{if(e.data&&e.data.rafVer&&e.source&&e.source.postMessage)e.source.postMessage({rafVer:CACHE});}catch(_){}});
