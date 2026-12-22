const CACHE="raf-v203";
const RT="raf-rt";
const ASSETS=["./","./index.html","./offline.html","./manifest.json","./manifest.json?v=13","./icon-192.png","./icon-192.png?v=12","./icon-512.png","./splash.jpg","./splash.jpg?v=3","./quran-hafs.js","./quran-warsh.js","./raf-ai-config.js","./founder.jpg","./qr.min.js","./audio/adhan-fajr-dz.mp3?v=1"];
self.addEventListener("install",e=>{e.waitUntil(caches.open(CACHE).then(c=>Promise.all(ASSETS.map(u=>c.add(u).catch(function(){})))).then(()=>self.skipWaiting()));});
self.addEventListener("activate",e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==CACHE&&k!==RT&&k.indexOf("raf-")===0).map(k=>caches.delete(k)))).then(()=>self.clients.claim()));});
self.addEventListener("message",function(e){
 var m=e.data||{};
 if(m.type==="rafDl"&&m.url){
  fetch(m.url,{mode:"no-cors",credentials:"omit"}).then(function(r){return caches.open(RT).then(function(c){return c.put(m.url,r);});}).then(function(){try{(e.source||self).postMessage({id:m.mid,ok:true});}catch(x){}}).catch(function(){try{(e.source||self).postMessage({id:m.mid,ok:false});}catch(x){}});
  return;
 }
 if(m.type==="rafHas"&&m.url){
  caches.open(RT).then(function(c){return c.match(m.url);}).then(function(h){try{(e.source||self).postMessage({id:m.mid,ok:true,has:!!h});}catch(x){}}).catch(function(){try{(e.source||self).postMessage({id:m.mid,ok:true,has:false});}catch(x){}});
  return;
 }
});
self.addEventListener("fetch",e=>{
 var q=e.request;
 if(q.method!=="GET")return;
 var ip=null;try{ip=q.headers.get("x-inspull");}catch(x){}
 if(ip==="1"){e.respondWith(fetch(q).catch(function(){return caches.match(q).then(function(r){return r||Response.error();});}));return;}
 var u;try{u=new URL(q.url);}catch(x){return;}
 if(u.origin===location.origin){
  function put(r){if(r&&r.status===200){try{caches.open(CACHE).then(function(c){c.put(q,r.clone());});}catch(x){}}}
  if(q.mode==="navigate"){
   e.respondWith(caches.match(q,{ignoreSearch:true}).then(function(hit){
    if(hit)return hit;
    return caches.match("./index.html").then(function(h2){
     if(h2)return h2;
     return fetch(q).then(function(r){put(r);return r;}).catch(function(){return caches.match("./offline.html").then(function(o){return o||Response.error();});});
    });
   }));
   return;
  }
  e.respondWith(caches.match(q).then(function(hit){
   if(hit)return hit;
   return fetch(q).then(function(r){put(r);return r;}).catch(function(){return caches.match("./index.html");});
  }));
  return;
 }
 var h=u.hostname||"";
 if(h.indexOf("zeno.fm")>-1||h.indexOf("youtube")>-1||h.indexOf("googlevideo")>-1)return;
 if(q.destination==="audio"|/\.mp3(\?|$)/.test(u.pathname)){
  var key=u.href;
  e.respondWith(caches.open(RT).then(function(c){return c.match(key).then(function(hit){
   if(hit)return hit;
   return fetch(new Request(u.href,{mode:q.mode,credentials:q.credentials})).then(function(r){
    if(r&&(r.status===200||r.type==="opaque")){try{c.put(key,r.clone());}catch(x){}}
    return r;
   });
  });}));
  return;
 }
});
