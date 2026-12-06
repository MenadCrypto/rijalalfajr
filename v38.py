import io
h=io.open('index.html',encoding='utf-8').read()

# 1) home quick row: add qibla button after mushaf_tr
old='<button data-tool="mushaf_tr"><svg viewBox="0 0 24 24" fill="none" stroke-width="2"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3 3 15 0 18M12 3c-3 3-3 15 0 18"/></svg><span>المصحف المترجم</span></button>'
assert h.count(old)==1
qbtn='<button data-tool="qibla"><svg viewBox="0 0 24 24" fill="none" stroke-width="2"><circle cx="12" cy="12" r="9"/><path d="M15.5 8.5l-2.2 5-5 2.2 2.2-5z"/></svg><span>القبلة</span></button>'
h=h.replace(old,old+qbtn)

# 2) More grid: tile after mushaf_tr before settings
old2='<button data-tool="mushaf_tr"><svg viewBox="0 0 24 24" fill="none" stroke-width="2"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3 3 15 0 18M12 3c-3 3-3 15 0 18"/></svg>المصحف المترجم</button><button data-tool="settings">'
assert h.count(old2)==1
h=h.replace(old2,'<button data-tool="mushaf_tr"><svg viewBox="0 0 24 24" fill="none" stroke-width="2"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3 3 15 0 18M12 3c-3 3-3 15 0 18"/></svg>المصحف المترجم</button><button data-tool="qibla"><svg viewBox="0 0 24 24" fill="none" stroke-width="2"><circle cx="12" cy="12" r="9"/><path d="M15.5 8.5l-2.2 5-5 2.2 2.2-5z"/></svg>القبلة</button><button data-tool="settings">')

# 3) dispatcher
old3='if(kind==="mushaf_tr"){mushafTrSheet();return;}'
assert h.count(old3)==1
h=h.replace(old3,old3+'\n if(kind==="qibla"){qiblaSheet();return;}')

# 4) code block before data-tool binding
anchor='document.querySelectorAll("[data-tool]")'
j=h.find(anchor); assert j!=-1
code='''const KAABA={lat:21.4224779,lng:39.8261839};
let qbQA=0,qbDist=0,qbHead=null,qbRot=0,qbLive=false,qbPrev=null,qbBound=false;
function qiblaAngle(lat,lng){const D=Math.PI/180,p1=lat*D,p2=KAABA.lat*D,dl=(KAABA.lng-lng)*D;return (Math.atan2(Math.sin(dl)*Math.cos(p2),Math.cos(p1)*Math.sin(p2)-Math.sin(p1)*Math.cos(p2)*Math.cos(dl))/D+360)%360;}
function haversine(lat,lng){const R=6371,D=Math.PI/180,a=Math.pow(Math.sin((KAABA.lat-lat)*D/2),2)+Math.cos(lat*D)*Math.cos(KAABA.lat*D)*Math.pow(Math.sin((KAABA.lng-lng)*D/2),2);return Math.round(2*R*Math.asin(Math.sqrt(a)));}
function qiblaSheet(){
 const l=loc();qbQA=qiblaAngle(l.lat,l.lng);qbDist=haversine(l.lat,l.lng);qbHead=null;qbRot=0;qbPrev=null;
 openSheet('<h3>'+tr("اتجاه القبلة")+'</h3><div style="display:flex;justify-content:center"><div id="qbDial" style="touch-action:none"></div></div><div class="center" id="qbRead" style="margin-top:10px"></div><div class="t2 center" id="qbHint" style="margin-top:6px"></div><div style="display:flex;gap:8px;justify-content:center;margin-top:10px"><button class="btn gold" id="qbStart">'+tr("تفعيل البوصلة")+'</button><button class="btn ghost" id="qbGeo">'+tr("تحديد موقعي")+'</button></div><div class="muted" style="font-size:.8rem;text-align:center;margin-top:8px">'+tr("اجعل الهاتف مستوياً بعيداً عن المعادن")+'</div>');
 const D=$("qbDial");
 D.innerHTML='<svg width="260" height="260" viewBox="0 0 260 260"><circle cx="130" cy="130" r="124" fill="rgba(0,0,0,.25)" stroke="rgba(212,175,55,.35)" stroke-width="1"/><circle cx="130" cy="130" r="112" fill="none" stroke="rgba(212,175,55,.15)"/><g id="qbRose"><g id="qbTicks"></g><text x="130" y="34" text-anchor="middle" fill="#d4af37" font-size="15" font-weight="700">ش</text><text x="130" y="238" text-anchor="middle" fill="#d4af37" font-size="15" font-weight="700">ج</text><text x="236" y="136" text-anchor="middle" fill="#d4af37" font-size="15" font-weight="700">ق</text><text x="24" y="136" text-anchor="middle" fill="#d4af37" font-size="15" font-weight="700">غ</text></g><g id="qbN" style="transition:transform .12s linear"><line x1="130" y1="112" x2="130" y2="52" stroke="#d4af37" stroke-width="3" stroke-linecap="round"/><rect x="116" y="22" width="28" height="30" rx="4" fill="#141009" stroke="#d4af37" stroke-width="2"/><rect x="116" y="33" width="28" height="5" fill="#d4af37"/></g><circle cx="130" cy="130" r="30" fill="var(--panelD,#1a140b)" stroke="#d4af37" stroke-width="1.5"/><circle cx="130" cy="130" r="4" fill="#d4af37"/></svg>';
 let ticks="";for(let i=0;i<72;i++){const a=i*5,main=i%9===0;ticks+='<line x1="130" y1="'+(main?10:15)+'" x2="130" y2="'+(main?22:18)+'" stroke="'+(main?'#d4af37':'rgba(212,175,55,.45)')+'" stroke-width="'+(main?2.5:1)+'" transform="rotate('+a+' 130 130)"/>';}
 $("qbTicks").innerHTML=ticks;
 qbApply();
 if(!qbBound){qbBound=true;
  D.addEventListener("pointerdown",e=>{qbPrev=null;D.setPointerCapture(e.pointerId);});
  D.addEventListener("pointermove",e=>{if(!D.hasPointerCapture(e.pointerId))return;const r=D.getBoundingClientRect(),cx=r.left+r.width/2,cy=r.top+r.height/2;const a=Math.atan2(e.clientY-cy,e.clientX-cx)*180/Math.PI;if(qbPrev!==null){qbRot+=a-qbPrev;qbApply();}qbPrev=a;});
  D.addEventListener("pointerup",()=>{qbPrev=null;});
 }
 $("qbGeo").addEventListener("click",()=>{if(!navigator.geolocation){toast(tr("جهازك لا يدعم تحديد الموقع"));return;}navigator.geolocation.getCurrentPosition(p=>{S.manual={lat:p.coords.latitude.toFixed(4),lng:p.coords.longitude.toFixed(4),tz:-new Date().getTimezoneOffset()/60};saveS();toast(tr("حددنا موقعك"));closeSheet();qiblaSheet();},()=>toast(tr("ما قدرناش نجيبوا موقعك")),{timeout:10000});});
 $("qbStart").addEventListener("click",async()=>{
  try{
   if(typeof DeviceOrientationEvent!=="undefined"&&DeviceOrientationEvent.requestPermission){const rr=await DeviceOrientationEvent.requestPermission();if(rr!=="granted"){toast(tr("الإذن مرفوض"));return;}}
   if(!qbLive){window.addEventListener("deviceorientation",qbOrient);qbLive=true;$("qbStart").textContent=tr("إيقاف");$("qbHint").textContent=tr("دوّر حتى تشير المئذنة للأعلى");}
   else{window.removeEventListener("deviceorientation",qbOrient);qbLive=false;$("qbStart").textContent=tr("تفعيل البوصلة");}
  }catch(e){toast(tr("البوصلة غير متوفرة — استعمل الدوران اليدوي"));}
 });
}
function qbOrient(e){const hd=e.webkitCompassHeading!=null?e.webkitCompassHeading:(e.alpha!=null?(e.absolute?e.alpha:360-e.alpha):null);if(hd==null||isNaN(hd))return;qbHead=hd;qbApply();}
function qbApply(){
 const D=$("qbDial");if(!D)return;
 const h=qbLive?(qbHead||0):0,rose=$("qbRose"),n=$("qbN");
 if(rose)rose.setAttribute("transform","rotate("+(-(h)+qbRot)+" 130 130)");
 if(n)n.setAttribute("transform","rotate("+(qbQA-h+qbRot)+" 130 130)");
 const diff=Math.abs(((qbQA-h-qbRot)%360+540)%360-180);
 const ok=diff<=3&&qbLive;
 $("qbRead").innerHTML='<b style="font-size:1.05rem;color:'+(ok?'#2ee6a8':'#d4af37')+'">'+(ok?'✓ '+tr("أنت في اتجاه القبلة"):tr("القبلة")+': '+Math.round(qbQA)+'° '+tr("من الشمال"))+'</b><div class="t2" style="margin-top:4px">'+tr("المسافة إلى مكة المكرمة")+': '+qbDist+' كم</div>';
}
'''
h=h[:j]+code+h[j:]

# 5) i18n after last ur assign
import re
mm=list(re.finditer(r'Object\.assign\(I18N\.ur,\{[^\n]*\}\);',h))
end=mm[-1].end()
i18n='''
Object.assign(I18N.fr,{"اتجاه القبلة": "Direction de la Qibla", "تفعيل البوصلة": "Activer la boussole", "تحديد موقعي": "Localiser ma position", "اجعل الهاتف مستوياً بعيداً عن المعادن": "Tenez le téléphone à plat, loin du métal", "دوّر حتى تشير المئذنة للأعلى": "Tournez jusqu'à ce que le minaret pointe vers le haut", "أنت في اتجاه القبلة": "Vous êtes face à la Qibla", "من الشمال": "du nord", "المسافة إلى مكة المكرمة": "Distance à La Mecque", "البوصلة غير متوفرة — استعمل الدوران اليدوي": "Boussole indisponible — tournez manuellement", "الإذن مرفوض": "Permission refusée", "القبلة": "Qibla"});
Object.assign(I18N.en,{"اتجاه القبلة": "Qibla direction", "تفعيل البوصلة": "Enable compass", "تحديد موقعي": "Use my location", "اجعل الهاتف مستوياً بعيداً عن المعادن": "Hold the phone flat, away from metal", "دوّر حتى تشير المئذنة للأعلى": "Turn until the minaret points up", "أنت في اتجاه القبلة": "You are facing the Qibla", "من الشمال": "from north", "المسافة إلى مكة المكرمة": "Distance to Makkah", "البوصلة غير متوفرة — استعمل الدوران اليدوي": "Compass unavailable — rotate manually", "الإذن مرفوض": "Permission denied", "القبلة": "Qibla"});
Object.assign(I18N.es,{"اتجاه القبلة": "Dirección de la Qibla", "تفعيل البوصلة": "Activar brújula", "تحديد موقعي": "Usar mi ubicación", "اجعل الهاتف مستوياً بعيداً عن المعادن": "Sostén el teléfono plano, lejos del metal", "دوّر حتى تشير المئذنة للأعلى": "Gira hasta que el minarete apunte arriba", "أنت في اتجاه القبلة": "Estás frente a la Qibla", "من الشمال": "del norte", "المسافة إلى مكة المكرمة": "Distancia a La Meca", "البوصلة غير متوفرة — استعمل الدوران اليدوي": "Brújula no disponible — gira manualmente", "الإذن مرفوض": "Permiso denegado", "القبلة": "Qibla"});
Object.assign(I18N.tr,{"اتجاه القبلة": "Kıble yönü", "تفعيل البوصلة": "Pusulayı etkinleştir", "تحديد موقعي": "Konumumu kullan", "اجعل الهاتف مستوياً بعيداً عن المعادن": "Telefonu düz tut, metalden uzak", "دوّر حتى تشير المئذنة للأعلى": "Minare yukarıyı gösterecek kadar dön", "أنت في اتجاه القبلة": "Kıble yönündesin", "من الشمال": "kuzeyden", "المسافة إلى مكة المكرمة": "Mekke'ye mesafe", "البوصلة غير متوفرة — استعمل الدوران اليدوي": "Pusula yok — elle döndürün", "الإذن مرفوض": "İzin reddedildi", "القبلة": "Kıble"});
Object.assign(I18N.ur,{"اتجاه القبلة": "قبلے کی سمت", "تفعيل البوصلة": "قطب نما فعال کریں", "تحديد موقعي": "میری لوکیشن", "اجعل الهاتف مستوياً بعيداً عن المعادن": "فون کو بوجھ سے دور ہموار رکھیں", "دوّر حتى تشير المئذنة للأعلى": "مینار اوپر ہونے تک گھمائیں", "أنت في اتجاه القبلة": "آپ قبلے کی سمت میں ہیں", "من الشمال": "شمال سے", "المسافة إلى مكة المكرمة": "مکہ مکرمہ کا فاصلہ", "البوصلة غير متوفرة — استعمل الدوران اليدوي": "قطب نما نہیں — دستی طور پر گھمائیں", "الإذن مرفوض": "اجازت مسترد", "القبلة": "قبلہ"});'''
h=h[:end]+'\n'+i18n+h[end:]

io.open('index.html','w',encoding='utf-8').write(h)
print('v38 patched OK',len(h))
