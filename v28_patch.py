import io,re,sys
h=io.open('index.html',encoding='utf-8').read()
n0=len(h)

# 1) Grid buttons: insert before settings button
tile='<button data-tool="salatTrack"><svg viewBox="0 0 24 24" fill="none" stroke-width="2"><path d="M22 11.08V12a10 10 0 11-5.93-9.14"/><polyline points="22 4 12 14.01 9 11.01"/></svg>متتبع الصلوات</button><button data-tool="qibla"><svg viewBox="0 0 24 24" fill="none" stroke-width="2"><circle cx="12" cy="12" r="10"/><polygon points="16.24 7.76 14.12 14.12 7.76 16.24 9.88 9.88 16.24 7.76"/></svg>بوصلة القبلة</button>'
anchor='<button data-tool="settings">'
assert anchor in h and 'data-tool="salatTrack"' not in h
h=h.replace(anchor,tile+anchor,1)

# 2) toolsSheet dispatch
anchor2='if(kind==="hifz"){hifzSheet();return;}'
add2=anchor2+'\n if(kind==="salatTrack"){salatSheet();return;}\n if(kind==="qibla"){qiblaSheet();return;}'
assert anchor2 in h
h=h.replace(anchor2,add2,1)

# 3) New functions before hifzSheet
funcs='''const ST5=[["fajr","الفجر"],["dhuhr","الظهر"],["asr","العصر"],["maghrib","المغرب"],["isha","العشاء"]];
function stKey(d){return d.getFullYear()+"-"+pad2(d.getMonth()+1)+"-"+pad2(d.getDate());}
function stData(){try{return JSON.parse(localStorage.getItem("salatTrack")||"{}")||{};}catch(e){return {};}}
function stCount(k,dd){const a=dd[k]||[];return ST5.filter(p=>a.includes(p[0])).length;}
function stFull(k,dd){return stCount(k,dd)===5;}
function salatSheet(){
 openSheet('<h3>'+tr("متتبع الصلوات")+'</h3><div id="stMain"></div><div class="lhead" style="margin-top:14px">'+tr("آخر 7 أيام")+'</div><div id="stWeek" style="display:flex;gap:8px;justify-content:center;margin-top:8px"></div><p class="muted" style="margin-top:10px">'+tr("سجّل أداء كل صلاة في وقتها")+'</p>');
 renderSalat();
}
function renderSalat(){
 const el=document.getElementById("stMain");if(!el)return;
 const dd=stData();const tk=stKey(new Date());
 let s=0;let d=new Date();
 if(!stFull(stKey(d),dd))d.setDate(d.getDate()-1);
 while(stFull(stKey(d),dd)){s++;d.setDate(d.getDate()-1);}
 let html='<div class="center" style="font-size:1.35rem;font-weight:900;margin:6px 0 12px">🔥 '+tr("سلسلة")+': <span style="color:var(--gd)">'+arNum(s)+'</span> '+(s===1?tr("يوم"):tr("أيام"))+'</div>';
 html+='<div class="chips" style="justify-content:center">';
 ST5.forEach(p=>{const on=(dd[tk]||[]).includes(p[0]);
  html+='<button class="chip" data-stp="'+p[0]+'" style="'+(on?"background:var(--gd);color:#1c1408;font-weight:900":"")+'">'+p[1]+'</button>';});
 html+='</div>';
 el.innerHTML=html;
 el.querySelectorAll("[data-stp]").forEach(b=>b.addEventListener("click",()=>{
  const d2=stData();const k=stKey(new Date());const arr=d2[k]||[];
  const p=b.dataset.stp;const i=arr.indexOf(p);
  if(i<0)arr.push(p);else arr.splice(i,1);
  d2[k]=arr;localStorage.setItem("salatTrack",JSON.stringify(d2));renderSalat();
 }));
 const wk=document.getElementById("stWeek");if(wk){
  let out="";for(let i=6;i>=0;i--){const dd2=new Date();dd2.setDate(dd2.getDate()-i);const k2=stKey(dd2);
   const n=stCount(k2,dd);const cls=n===5?"background:var(--gd);color:#1c1408":(n>0?"background:var(--gd);opacity:.35":"background:var(--line)");
   out+='<div title="'+k2+'" style="width:34px;height:34px;border-radius:50%;'+cls+';display:flex;align-items:center;justify-content:center;font-size:.75rem">'+arNum(dd2.getDate())+'</div>';}
  wk.innerHTML=out;}
}
function qiblaSheet(){
 openSheet('<h3>'+tr("بوصلة القبلة")+'</h3><div style="display:flex;flex-direction:column;align-items:center;gap:10px">'+
 '<div id="qbDial" style="width:210px;height:210px;border-radius:50%;border:3px solid var(--gd);position:relative;background:var(--card)">'+
 '<div style="position:absolute;top:4px;left:50%;transform:translateX(-50%);font-weight:900;font-size:.75rem">شمال</div>'+
 '<div style="position:absolute;bottom:4px;left:50%;transform:translateX(-50%);font-size:.7rem;color:var(--muted)">جنوب</div>'+
 '<div style="position:absolute;top:50%;right:6px;transform:translateY(-50%);font-size:.7rem;color:var(--muted)">شرق</div>'+
 '<div style="position:absolute;top:50%;left:6px;transform:translateY(-50%);font-size:.7rem;color:var(--muted)">غرب</div>'+
 '<div id="qbNeedle" style="position:absolute;top:50%;left:50%;width:7px;height:92px;transform-origin:50% 0;transform:translate(-50%,0) rotate(0deg);border-radius:4px;background:linear-gradient(to bottom,#c0392b 55%,var(--muted) 55%)"></div>'+
 '<div style="position:absolute;top:50%;left:50%;width:12px;height:12px;border-radius:50%;background:var(--gd);transform:translate(-50%,-50%)"></div></div>'+
 '<div id="qbInfo" style="font-weight:800;text-align:center;min-height:1.6em">—</div>'+
 '<button class="btn" id="qbLoc" style="min-width:170px">'+tr("تحديد موقعي")+'</button>'+
 '<input type="range" id="qbSlider" min="0" max="359" value="0" style="width:220px;max-width:90%">'+
 '<p class="muted" style="text-align:center">'+tr("اجعل أعلى الهاتف نحو الشمال")+'</p></div>');
 let qbBearing=null,qbDist=null,qbHeading=0;
 const setN=()=>{const n=document.getElementById("qbNeedle");if(n)n.style.transform="translate(-50%,0) rotate("+(qbBearing==null?0:qbBearing-qbHeading)+"deg)";};
 const info=()=>{const el=document.getElementById("qbInfo");if(!el)return;
  if(qbBearing==null){el.textContent="—";return;}
  el.textContent=tr("اتجاه القبلة")+": "+Math.round(qbBearing)+"°"+(qbDist!=null?" | "+tr("المسافة إلى مكة")+": "+Math.round(qbDist)+" "+tr("كلم"):"");};
 document.getElementById("qbLoc").addEventListener("click",()=>{
  if(!navigator.geolocation){toast(tr("يجب السماح بالموقع"));return;}
  navigator.geolocation.getCurrentPosition(p=>{
   const la=p.coords.latitude*Math.PI/180,lo=p.coords.longitude*Math.PI/180,la2=21.422487*Math.PI/180,dlo=(39.826206-p.coords.longitude)*Math.PI/180;
   const y=Math.sin(dlo)*Math.cos(la2),x=Math.cos(la)*Math.sin(la2)-Math.sin(la)*Math.cos(la2)*Math.cos(dlo);
   qbBearing=(Math.atan2(y,x)*180/Math.PI+360)%360;
   const R=6371,dLa=la2-la;const a=Math.sin(dLa/2)*Math.sin(dLa/2)+Math.cos(la)*Math.cos(la2)*Math.sin(dlo/2)*Math.sin(dlo/2);
   qbDist=2*R*Math.asin(Math.sqrt(a));
   info();setN();
  },()=>toast(tr("يجب السماح بالموقع")),{enableHighAccuracy:false,timeout:10000});
 });
 const onOri=e=>{let hd=null;
  if(e&&e.webkitCompassHeading!=null)hd=e.webkitCompassHeading;
  else if(e&&e.absolute&&e.alpha!=null)hd=360-e.alpha;
  if(hd==null)return;
  qbHeading=((hd%360)+360)%360;
  const sl=document.getElementById("qbSlider");if(sl)sl.value=Math.round(qbHeading);
  setN();};
 if("ontouchstart" in window&&window.DeviceOrientationEvent){
  if(DeviceOrientationEvent.requestPermission){DeviceOrientationEvent.requestPermission().catch(()=>{});}
  window.addEventListener("deviceorientationabsolute",onOri,true);
  window.addEventListener("deviceorientation",onOri,true);
 }
 document.getElementById("qbSlider").addEventListener("input",e=>{qbHeading=(+e.target.value+360)%360;setN();});
}
'''
anchor3='function hifzSheet(){'
assert anchor3 in h
h=h.replace(anchor3,funcs+anchor3,1)

io.open('index.html','w',encoding='utf-8').write(h)
print('patched OK',n0,'->',len(h))
