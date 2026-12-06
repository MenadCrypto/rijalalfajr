# -*- coding: utf-8 -*-
import io,re
h=io.open('index.html',encoding='utf-8').read()
s=h.find('const KAABA='); assert s!=-1
e=h.find('document.querySelectorAll("[data-tool]")'); assert e!=-1 and e>s
code=u'''const KAABA={lat:21.4224779,lng:39.8261839};
let qbQA=0,qbDist=0,qbHead=null,qbMan=0,qbLive=false,qbPrev=null,qbLast=0,qbTimer=null,qbBound=false,qbAbsData=false;
function qiblaAngle(lat,lng){const D=Math.PI/180,p1=lat*D,p2=KAABA.lat*D,dl=(KAABA.lng-lng)*D;return (Math.atan2(Math.sin(dl)*Math.cos(p2),Math.cos(p1)*Math.sin(p2)-Math.sin(p1)*Math.cos(p2)*Math.cos(dl))/D+360)%360;}
function haversine(lat,lng){const R=6371,D=Math.PI/180,a=Math.pow(Math.sin((KAABA.lat-lat)*D/2),2)+Math.cos(lat*D)*Math.cos(KAABA.lat*D)*Math.pow(Math.sin((KAABA.lng-lng)*D/2),2);return Math.round(2*R*Math.asin(Math.sqrt(a)));}
function qbStop(){window.removeEventListener("deviceorientation",qbOrient);window.removeEventListener("deviceorientationabsolute",qbOrient);qbLive=false;qbHead=null;$("qbStart").textContent=tr("تفعيل البوصلة");qbApply();}
function qbOrient(e){
 let hd=null;
 if(e.webkitCompassHeading!=null&&e.webkitCompassHeading!==0)hd=e.webkitCompassHeading;
 else if(e.alpha!=null&&!isNaN(e.alpha))hd=(360-e.alpha)%360;
 if(e.type==="deviceorientationabsolute"&&hd!=null)qbAbsData=true;
 if(hd==null)return;
 qbHead=hd;qbLast=Date.now();qbApply();
 if(qbTimer){clearTimeout(qbTimer);qbTimer=null;}
}
function qbStartSensors(){
 if(qbLive)return true;
 try{
  window.addEventListener("deviceorientation",qbOrient);
  window.addEventListener("deviceorientationabsolute",qbOrient);
  qbLive=true;qbLast=0;qbAbsData=false;
  const b=$("qbStart");if(b)b.textContent=tr("إيقاف");
  if(qbTimer)clearTimeout(qbTimer);
  qbTimer=setTimeout(()=>{
   if(!qbLast){qbStop();const hh=$("qbHint");if(hh)hh.textContent=tr("جهازك لا يرسل بيانات البوصلة هنا — أدر القرص بإصبعك حتى تصل الكعبة إلى السهم، أو افتح التطبيق في متصفح كروم");}
  },4500);
  return true;
 }catch(err){return false;}
}
function qiblaSheet(){
 const l=loc();qbQA=qiblaAngle(l.lat,l.lng);qbDist=haversine(l.lat,l.lng);qbHead=null;qbMan=0;qbPrev=null;qbLast=0;
 openSheet('<h3>'+tr("اتجاه القبلة")+'</h3><div style="display:flex;justify-content:center"><div id="qbDial" style="touch-action:none;cursor:grab"></div></div><div class="center" id="qbRead" style="margin-top:10px"></div><div class="t2 center" id="qbHint" style="margin-top:6px"></div><div style="display:flex;gap:8px;justify-content:center;margin-top:10px"><button class="btn gold" id="qbStart">'+tr("إيقاف البوصلة")+'</button><button class="btn ghost" id="qbGeo">'+tr("تحديد موقعي")+'</button></div><div class="muted" style="font-size:.8rem;text-align:center;margin-top:8px">'+tr("اجعل الهاتف مستوياً، وحرّكه على شكل ٨ لمعايرة البوصلة")+'</div>');
 let ticks="";for(let i=0;i<72;i++){const a=i*5,main=i%3===0;ticks+='<line x1="130" y1="'+(main?12:16)+'" x2="130" y2="'+(main?24:20)+'" stroke="'+(main?'#d4af37':'rgba(212,175,55,.4)')+'" stroke-width="'+(main?2:1)+'" transform="rotate('+a+' 130 130)"/>';}
 let degs="";for(let d=0;d<360;d+=30){const a=(d-90)*Math.PI/180,x=130+95*Math.cos(a),y=130+95*Math.sin(a);degs+='<text x="'+x.toFixed(1)+'" y="'+(y+3).toFixed(1)+'" text-anchor="middle" fill="rgba(212,175,55,.8)" font-size="9">'+d+'</text>';}
 let cards="";for(const c of [["شمال","130","40"],["شرق","232","134"],["جنوب","130","244"],["غرب","28","134"]])cards+='<text x="'+c[1]+'" y="'+c[2]+'" text-anchor="middle" fill="#d4af37" font-size="12" font-weight="700">'+c[0]+'</text>';
 $("qbDial").innerHTML='<svg width="260" height="260" viewBox="0 0 260 260"><circle cx="130" cy="130" r="126" fill="#0b241c" stroke="#d4af37" stroke-width="2"/><circle cx="130" cy="130" r="118" fill="none" stroke="rgba(212,175,55,.5)"/><circle cx="130" cy="130" r="78" fill="none" stroke="rgba(212,175,55,.18)"/><g id="qbRose"><g>'+ticks+'</g>'+degs+cards+'<g transform="rotate('+qbQA+' 130 130)"><line x1="130" y1="116" x2="130" y2="54" stroke="rgba(212,175,55,.55)" stroke-width="2" stroke-dasharray="4 4"/><g transform="translate(130,40)"><rect x="-14" y="-16" width="28" height="30" rx="3" fill="#0a0805" stroke="#d4af37" stroke-width="2"/><rect x="-14" y="-5" width="28" height="5" fill="#d4af37"/><text x="0" y="29" text-anchor="middle" fill="#d4af37" font-size="10" font-weight="700">مكة</text></g></g></g><polygon points="130,6 123,19 137,19" fill="#e0473d"/><polygon points="130,8 124.5,18 135.5,18" fill="#d4af37"/><circle cx="130" cy="130" r="6" fill="#d4af37"/></svg>';
 const D=$("qbDial");
 D.addEventListener("pointerdown",e=>{qbPrev=null;try{D.setPointerCapture(e.pointerId);}catch(_){}});
 D.addEventListener("pointermove",e=>{if(qbLive||!D.hasPointerCapture(e.pointerId))return;const r=D.getBoundingClientRect(),cx=r.left+r.width/2,cy=r.top+r.height/2;const a=Math.atan2(e.clientY-cy,e.clientX-cx)*180/Math.PI;if(qbPrev!==null){qbMan=((qbMan-(a-qbPrev))%360+360)%360;qbApply();}qbPrev=a;});
 D.addEventListener("pointerup",()=>{qbPrev=null;});
 $("qbGeo").addEventListener("click",()=>{if(!navigator.geolocation){toast(tr("جهازك لا يدعم تحديد الموقع"));return;}navigator.geolocation.getCurrentPosition(p=>{S.manual={lat:p.coords.latitude.toFixed(4),lng:p.coords.longitude.toFixed(4),tz:-new Date().getTimezoneOffset()/60};saveS();toast(tr("حددنا موقعك"));closeSheet();qiblaSheet();},()=>toast(tr("ما قدرناش نجيبوا موقعك")),{timeout:10000});});
 $("qbStart").addEventListener("click",async()=>{
  try{
   if(typeof DeviceOrientationEvent!=="undefined"&&DeviceOrientationEvent.requestPermission){const r=await DeviceOrientationEvent.requestPermission();if(r!=="granted"){toast(tr("الإذن مرفوض"));return;}}
   if(qbLive)qbStop();else{qbStartSensors();$("qbHint").textContent=tr("البوصلة نشطة — دوّر حتى تصل الكعبة إلى السهم الأحمر");}
  }catch(err){toast(tr("البوصلة غير متوفرة — استعمل الدوران اليدوي"));}
 });
 qbApply();
 (async()=>{
  try{
   if(typeof DeviceOrientationEvent!=="undefined"&&DeviceOrientationEvent.requestPermission){const r=await DeviceOrientationEvent.requestPermission();if(r!=="granted")return;}
   if(qbStartSensors())$("qbHint").textContent=tr("البوصلة نشطة — دوّر حتى تصل الكعبة إلى السهم الأحمر");
  }catch(err){}
 })();
}
function qbApply(){
 const D=$("qbDial");if(!D)return;
 const h=(qbLive&&qbHead!=null)?qbHead:qbMan;
 const rose=$("qbRose");if(rose)rose.setAttribute("transform","rotate("+(-h)+" 130 130)");
 const diff=((qbQA-h)%360+540)%360-180;const ok=Math.abs(diff)<=4&&qbLive&&qbLast>0;
 $("qbRead").innerHTML='<b style="font-size:1.05rem;color:'+(ok?'#2ee6a8':'#d4af37')+'">'+(ok?'\\u2713 '+tr("أنت في اتجاه القبلة"):tr("سمت القبلة")+': '+Math.round(qbQA)+'\\u00b0 '+tr("من الشمال"))+'</b><div class="t2" style="margin-top:4px">'+tr("المسافة إلى مكة المكرمة")+': '+qbDist+' كم'+(qbLive&&qbLast>0?' — '+tr("اتجاهك")+': '+Math.round(h)+'\\u00b0':'')+'</div>';
}
'''
h=h[:s]+code+h[e:]

mm=list(re.finditer(r'Object\.assign\(I18N\.ur,\{[^\n]*\}\);',h))
end=mm[-1].end()
i18n=u'''
Object.assign(I18N.fr,{"إيقاف البوصلة": "Arrêter la boussole", "البوصلة نشطة — دوّر حتى تصل الكعبة إلى السهم الأحمر": "Boussole active — tournez jusqu'à ce que la Kaaba atteigne la flèche rouge", "جهازك لا يرسل بيانات البوصلة هنا — أدر القرص بإصبعك حتى تصل الكعبة إلى السهم، أو افتح التطبيق في متصفح كروم": "Votre appareil n'envoie pas de boussole ici — tournez le cadran avec le doigt, ou ouvrez l'app dans Chrome"});
Object.assign(I18N.en,{"إيقاف البوصلة": "Stop compass", "البوصلة نشطة — دوّر حتى تصل الكعبة إلى السهم الأحمر": "Compass active — turn until the Kaaba reaches the red arrow", "جهازك لا يرسل بيانات البوصلة هنا — أدر القرص بإصبعك حتى تصل الكعبة إلى السهم، أو افتح التطبيق في متصفح كروم": "No compass data here — rotate the dial with your finger until the Kaaba reaches the arrow, or open the app in Chrome"});
Object.assign(I18N.es,{"إيقاف البوصلة": "Detener brújula", "البوصلة نشطة — دوّر حتى تصل الكعبة إلى السهم الأحمر": "Brújula activa — gira hasta que la Kaaba llegue a la flecha roja", "جهازك لا يرسل بيانات البوصلة هنا — أدر القرص بإصبعك حتى تصل الكعبة إلى السهم، أو افتح التطبيق في متصفح كروم": "Sin datos de brújula aquí — gira el dial con el dedo, o abre la app en Chrome"});
Object.assign(I18N.tr,{"إيقاف البوصلة": "Pusulayı durdur", "البوصلة نشطة — دوّر حتى تصل الكعبة إلى السهم الأحمر": "Pusula aktif — Kabe kırmızı oka gelene kadar dön", "جهازك لا يرسل بيانات البوصلة هنا — أدر القرص بإصبعك حتى تصل الكعبة إلى السهم، أو افتح التطبيق في متصفح كروم": "Pusula verisi yok — kadranı parmağınla döndür veya uygulamayı Chrome'de aç"});
Object.assign(I18N.ur,{"إيقاف البوصلة": "قطب نما بند کریں", "البوصلة نشطة — دوّر حتى تصل الكعبة إلى السهم الأحمر": "قطب نما فعال — گھومیں یہاں تک کہ کعبہ سرخ تیر پر آ جائے", "جهازك لا يرسل بيانات البوصلة هنا — أدر القرص بإصبعك حتى تصل الكعبة إلى السهم، أو افتح التطبيق في متصفح كروم": "قطب نمے کا ڈیٹا نہیں — انگلی سے گھمائیں یا ایپ Chrome میں کھولیں"});'''
h=h[:end]+'\n'+i18n+h[end:]
io.open('index.html','w',encoding='utf-8').write(h)
print('v40 OK',len(h))
