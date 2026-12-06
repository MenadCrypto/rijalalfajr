import io
h=io.open('index.html',encoding='utf-8').read()
start=h.find('function qiblaSheet(){')
end=h.find('function hifzSheet(){',start)
assert start>0 and end>start
new='''function qiblaSheet(){
 openSheet('<h3>'+tr("بوصلة القبلة")+'</h3><div style="display:flex;flex-direction:column;align-items:center;gap:10px">'+
 '<div style="width:250px;height:330px;border-radius:125px 125px 18px 18px;background:linear-gradient(165deg,#10402f,#0a2e24 55%,#114533);border:3px solid var(--gd);position:relative;overflow:hidden;box-shadow:0 10px 26px rgba(0,0,0,.35)">'+
 '<div style="position:absolute;inset:10px;border:1px solid rgba(212,175,55,.55);border-radius:115px 115px 12px 12px"></div>'+
 '<div style="position:absolute;inset:18px;border:1px dashed rgba(212,175,55,.35);border-radius:108px 108px 8px 8px"></div>'+
 '<div style="position:absolute;top:30px;left:50%;transform:translateX(-50%);width:150px;height:112px;border:2px solid rgba(212,175,55,.5);border-bottom:none;border-radius:75px 75px 0 0"></div>'+
 '<div style="position:absolute;top:64px;left:50%;transform:translateX(-50%);font-size:30px">🕋</div>'+
 '<div style="position:absolute;bottom:16px;left:0;right:0;display:flex;justify-content:center;gap:10px"><span style="width:26px;height:2px;background:rgba(212,175,55,.4)"></span><span style="width:26px;height:2px;background:rgba(212,175,55,.4)"></span><span style="width:26px;height:2px;background:rgba(212,175,55,.4)"></span></div>'+
 '<div id="qbArrow" style="position:absolute;top:56%;left:50%;transform:translate(-50%,-50%)"><div id="qbNeedle" style="transition:transform .3s;transform:rotate(0deg)">'+
 '<div style="width:0;height:0;border-left:11px solid transparent;border-right:11px solid transparent;border-bottom:26px solid var(--gd);margin:0 auto;filter:drop-shadow(0 0 6px rgba(212,175,55,.6))"></div>'+
 '<div style="width:8px;height:80px;background:linear-gradient(var(--gd),#9a7b1f);margin:0 auto;border-radius:4px"></div>'+
 '<div style="width:20px;height:6px;background:var(--gd);margin:3px auto 0;border-radius:3px"></div>'+
 '</div></div></div>'+
 '<div id="qbInfo" style="font-weight:800;text-align:center;min-height:1.6em">—</div>'+
 '<button class="btn" id="qbLoc" style="min-width:170px">'+tr("تحديد موقعي")+'</button>'+
 '<input type="range" id="qbSlider" min="0" max="359" value="0" style="width:220px;max-width:90%">'+
 '<p class="muted" style="text-align:center">'+tr("اجعل أعلى الهاتف نحو الشمال")+'</p></div>');
 let qbBearing=null,qbDist=null,qbHeading=0;
 const setN=()=>{const n=document.getElementById("qbNeedle");if(n)n.style.transform="rotate("+(qbBearing==null?0:qbBearing-qbHeading)+"deg)";};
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
h=h[:start]+new+h[end:]
io.open('index.html','w',encoding='utf-8').write(h)
print('qibla mat patched OK',len(h))
