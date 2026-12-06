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
 '<p id="qbMode" class="muted" style="text-align:center;min-height:1.4em;margin:0">'+tr("جارِ تحديد موقعك...")+'</p>'+
 '<button class="btn" id="qbLoc" style="min-width:170px">'+tr("تحديد موقعي")+'</button>'+
 '<input type="range" id="qbSlider" min="0" max="359" value="0" style="width:220px;max-width:90%">'+
 '<p class="muted" style="text-align:center">'+tr("اجعل أعلى الهاتف نحو الشمال")+'</p></div>');
 let qbBearing=null,qbDist=null,qbHeading=0,qbCompass=false;
 const setN=()=>{const n=document.getElementById("qbNeedle");if(n)n.style.transform="rotate("+(qbBearing==null?0:qbBearing-qbHeading)+"deg)";};
 const info=()=>{const el=document.getElementById("qbInfo");if(!el)return;
  if(qbBearing==null){el.textContent="—";return;}
  el.textContent=tr("اتجاه القبلة")+": "+Math.round(qbBearing)+"°"+(qbDist!=null?" | "+tr("المسافة إلى مكة")+": "+Math.round(qbDist)+" "+tr("كلم"):"");};
 const mode=()=>{const m=document.getElementById("qbMode");if(!m)return;
  if(qbBearing==null)return;
  m.textContent=qbCompass?tr("أدر هاتفك حتى يستقيم السهم نحو الكعبة"):tr("بدون بوصلة: ثبّت أعلى الهاتف نحو الشمال أو استخدم المنزلق");};
 const locate=()=>{
  const m=document.getElementById("qbMode");
  if(!navigator.geolocation){if(m)m.textContent=tr("تعذر تحديد الموقع. تأكد من تشغيل GPS ثم أعد المحاولة");return;}
  if(m)m.textContent=tr("جارِ تحديد موقعك...");
  navigator.geolocation.getCurrentPosition(p=>{
   const la=p.coords.latitude*Math.PI/180,la2=21.422487*Math.PI/180,dlo=(39.826206-p.coords.longitude)*Math.PI/180;
   const y=Math.sin(dlo)*Math.cos(la2),x=Math.cos(la)*Math.sin(la2)-Math.sin(la)*Math.cos(la2)*Math.cos(dlo);
   qbBearing=(Math.atan2(y,x)*180/Math.PI+360)%360;
   const R=6371,dLa=la2-la;const a=Math.sin(dLa/2)*Math.sin(dLa/2)+Math.cos(la)*Math.cos(la2)*Math.sin(dlo/2)*Math.sin(dlo/2);
   qbDist=2*R*Math.asin(Math.sqrt(a));
   info();setN();mode();
  },err=>{
   const m2=document.getElementById("qbMode");if(!m2)return;
   m2.textContent=err&&err.code===1?tr("رفض إذن الموقع. اسمح به من إعدادات المتصفح ثم أعد المحاولة"):tr("تعذر تحديد الموقع. تأكد من تشغيل GPS ثم أعد المحاولة");
  },{enableHighAccuracy:false,timeout:12000});
 };
 document.getElementById("qbLoc").addEventListener("click",locate);
 locate();
 const onOri=e=>{let hd=null;
  if(e&&e.webkitCompassHeading!=null)hd=e.webkitCompassHeading;
  else if(e&&e.absolute&&e.alpha!=null)hd=360-e.alpha;
  else if(e&&e.alpha!=null&&typeof e.alpha==="number")hd=360-e.alpha;
  if(hd==null||isNaN(hd))return;
  if(!qbCompass){qbCompass=true;mode();}
  qbHeading=((hd%360)+360)%360;
  const sl=document.getElementById("qbSlider");if(sl)sl.value=Math.round(qbHeading);
  setN();};
 if(window.DeviceOrientationEvent){
  if(DeviceOrientationEvent.requestPermission){DeviceOrientationEvent.requestPermission().then(r=>{if(r==="granted"){window.addEventListener("deviceorientationabsolute",onOri,true);window.addEventListener("deviceorientation",onOri,true);}}).catch(()=>{});}
  else{window.addEventListener("deviceorientationabsolute",onOri,true);window.addEventListener("deviceorientation",onOri,true);}
 }
 document.getElementById("qbSlider").addEventListener("input",e=>{qbHeading=(+e.target.value+360)%360;setN();});
}
'''
h=h[:start]+new+h[end:]

trans={
 "fr":{"حدد موقعك أولا لمعرفة اتجاه القبلة":"Activez d'abord votre position pour l'orientation de la Qibla",
 "أدر هاتفك حتى يستقيم السهم نحو الكعبة":"Tournez le téléphone jusqu'à ce que la flèche pointe vers la Kaaba",
 "بدون بوصلة: ثبّت أعلى الهاتف نحو الشمال أو استخدم المنزلق":"Pas de boussole : pointez le haut du téléphone vers le nord ou utilisez le curseur",
 "جارِ تحديد موقعك...":"Localisation en cours...",
 "رفض إذن الموقع. اسمح به من إعدادات المتصفح ثم أعد المحاولة":"Autorisation de localisation refusée. Autorisez-la dans le navigateur puis réessayez",
 "تعذر تحديد الموقع. تأكد من تشغيل GPS ثم أعد المحاولة":"Position introuvable. Vérifiez le GPS puis réessayez"},
 "en":{"حدد موقعك أولا لمعرفة اتجاه القبلة":"Set your location first to get the Qibla direction",
 "أدر هاتفك حتى يستقيم السهم نحو الكعبة":"Rotate your phone until the arrow points to the Kaaba",
 "بدون بوصلة: ثبّت أعلى الهاتف نحو الشمال أو استخدم المنزلق":"No compass: point the top of the phone north or use the slider",
 "جارِ تحديد موقعك...":"Locating...",
 "رفض إذن الموقع. اسمح به من إعدادات المتصفح ثم أعد المحاولة":"Location permission denied. Allow it in the browser then try again",
 "تعذر تحديد الموقع. تأكد من تشغيل GPS ثم أعد المحاولة":"Could not get your position. Check GPS and try again"},
 "es":{"حدد موقعك أولا لمعرفة اتجاه القبلة":"Primero activa tu ubicación para saber la dirección de la Qibla",
 "أدر هاتفك حتى يستقيم السهم نحو الكعبة":"Gira el teléfono hasta que la flecha apunte a la Kaaba",
 "بدون بوصلة: ثبّت أعلى الهاتف نحو الشمال أو استخدم المنزلق":"Sin brújula: apunta la parte superior del teléfono al norte o usa el deslizador",
 "جارِ تحديد موقعك...":"Ubicando...",
 "رفض إذن الموقع. اسمح به من إعدادات المتصفح ثم أعد المحاولة":"Permiso de ubicación denegado. Actívalo en el navegador e inténtalo de nuevo",
 "تعذر تحديد الموقع. تأكد من تشغيل GPS ثم أعد المحاولة":"No se pudo obtener la ubicación. Revisa el GPS e inténtalo de nuevo"},
 "tr":{"حدد موقعك أولا لمعرفة اتجاه القبلة":"Kıble yönü için önce konumunuzu belirleyin",
 "أدر هاتفك حتى يستقيم السهم نحو الكعبة":"Telefonu ok Kâbe'yi gösterecek şekilde çevirin",
 "بدون بوصلة: ثبّت أعلى الهاتف نحو الشمال أو استخدم المنزلق":"Pusula yok: telefonun üstünü kuzeye doğrultun veya kaydırıcıyı kullanın",
 "جارِ تحديد موقعك...":"Konum alınıyor...",
 "رفض إذن الموقع. اسمح به من إعدادات المتصفح ثم أعد المحاولة":"Konum izni reddedildi. Tarayıcıdan izin verip tekrar deneyin",
 "تعذر تحديد الموقع. تأكد من تشغيل GPS ثم أعد المحاولة":"Konum alınamadı. GPS'i kontrol edip tekrar deneyin"},
 "ur":{"حدد موقعك أولا لمعرفة اتجاه القبلة":"قبلہ کی سمت کے لیے پہلے اپنی لوکیشن سیٹ کریں",
 "أدر هاتفك حتى يستقيم السهم نحو الكعبة":"فون گھمائیں یہاں تک کہ تیر کعبہ کی طرف ہو",
 "بدون بوصلة: ثبّت أعلى الهاتف نحو الشمال أو استخدم المنزلق":"کمپاس نہیں: فون کا اوپری حصہ شمال کی طرف رکھیں یا سلائیڈر استعمال کریں",
 "جارِ تحديد موقعك...":"لوکیشن لی جا رہی ہے...",
 "رفض إذن الموقع. اسمح به من إعدادات المتصفح ثم أعد المحاولة":"لوکیشن کی اجازت نہیں ملی۔ براؤزر سے اجازت دیں اور دوبارہ کوشش کریں",
 "تعذر تحديد الموقع. تأكد من تشغيل GPS ثم أعد المحاولة":"لوکیشن حاصل نہیں ہو سکی۔ GPS چیک کریں اور دوبارہ کوشش کریں"}}

import json
for lang,d in trans.items():
    anchor=lang+':{'
    i=h.find(anchor)
    assert i>0,(lang,anchor)
    ins=json.dumps(d,ensure_ascii=False)[1:-1]+','
    h=h[:i+len(anchor)]+ins+h[i+len(anchor):]

io.open('index.html','w',encoding='utf-8').write(h)
print('v29 patched OK',len(h))
