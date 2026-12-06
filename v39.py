# -*- coding: utf-8 -*-
import io,re
h=io.open('index.html',encoding='utf-8').read()
s=h.find('const KAABA='); assert s!=-1
e=h.find('document.querySelectorAll("[data-tool]")'); assert e!=-1 and e>s
code=u'''const KAABA={lat:21.4224779,lng:39.8261839};
let qbQA=0,qbDist=0,qbHead=null,qbMan=0,qbLive=false,qbPrev=null,qbLast=0,qbTimer=null,qbEv=null;
function qiblaAngle(lat,lng){const D=Math.PI/180,p1=lat*D,p2=KAABA.lat*D,dl=(KAABA.lng-lng)*D;return (Math.atan2(Math.sin(dl)*Math.cos(p2),Math.cos(p1)*Math.sin(p2)-Math.sin(p1)*Math.cos(p2)*Math.cos(dl))/D+360)%360;}
function haversine(lat,lng){const R=6371,D=Math.PI/180,a=Math.pow(Math.sin((KAABA.lat-lat)*D/2),2)+Math.cos(lat*D)*Math.cos(KAABA.lat*D)*Math.pow(Math.sin((KAABA.lng-lng)*D/2),2);return Math.round(2*R*Math.asin(Math.sqrt(a)));}
function qbStop(){if(qbEv)window.removeEventListener(qbEv,qbOrient);qbEv=null;qbLive=false;qbHead=null;$("qbStart").textContent=tr("تفعيل البوصلة");qbApply();}
function qbOrient(e){let hd=null;if(e.webkitCompassHeading!=null)hd=e.webkitCompassHeading;else if(e.alpha!=null)hd=(360-e.alpha)%360;if(hd==null||isNaN(hd))return;qbHead=hd;if(!qbLast)qbLast=Date.now();qbApply();}
function qiblaSheet(){
 const l=loc();qbQA=qiblaAngle(l.lat,l.lng);qbDist=haversine(l.lat,l.lng);qbHead=null;qbMan=0;qbPrev=null;qbLast=0;
 openSheet('<h3>'+tr("اتجاه القبلة")+'</h3><div style="display:flex;justify-content:center"><div id="qbDial" style="touch-action:none;cursor:grab"></div></div><div class="center" id="qbRead" style="margin-top:10px"></div><div class="t2 center" id="qbHint" style="margin-top:6px"></div><div style="display:flex;gap:8px;justify-content:center;margin-top:10px"><button class="btn gold" id="qbStart">'+tr("تفعيل البوصلة")+'</button><button class="btn ghost" id="qbGeo">'+tr("تحديد موقعي")+'</button></div><div class="muted" style="font-size:.8rem;text-align:center;margin-top:8px">'+tr("اجعل الهاتف مستوياً، وحرّكه على شكل ٨ لمعايرة البوصلة")+'</div>');
 let ticks="";for(let i=0;i<72;i++){const a=i*5,main=i%3===0;ticks+='<line x1="130" y1="'+(main?12:16)+'" x2="130" y2="'+(main?24:20)+'" stroke="'+(main?'#d4af37':'rgba(212,175,55,.4)')+'" stroke-width="'+(main?2:1)+'" transform="rotate('+a+' 130 130)"/>';}
 let degs="";for(let d=0;d<360;d+=30){const a=(d-90)*Math.PI/180,x=130+95*Math.cos(a),y=130+95*Math.sin(a);degs+='<text x="'+x.toFixed(1)+'" y="'+(y+3).toFixed(1)+'" text-anchor="middle" fill="rgba(212,175,55,.8)" font-size="9">'+d+'</text>';}
 let cards="";for(const c of [["شمال","130","40"],["شرق","232","134"],["جنوب","130","244"],["غرب","28","134"]])cards+='<text x="'+c[1]+'" y="'+c[2]+'" text-anchor="middle" fill="#d4af37" font-size="12" font-weight="700">'+c[0]+'</text>';
 $("qbDial").innerHTML='<svg width="260" height="260" viewBox="0 0 260 260"><circle cx="130" cy="130" r="126" fill="#0b241c" stroke="#d4af37" stroke-width="2"/><circle cx="130" cy="130" r="118" fill="none" stroke="rgba(212,175,55,.5)"/><circle cx="130" cy="130" r="78" fill="none" stroke="rgba(212,175,55,.18)"/><g id="qbRose"><g>'+ticks+'</g>'+degs+cards+'<g transform="rotate('+qbQA+' 130 130)"><line x1="130" y1="116" x2="130" y2="54" stroke="rgba(212,175,55,.55)" stroke-width="2" stroke-dasharray="4 4"/><g transform="translate(130,40)"><rect x="-14" y="-16" width="28" height="30" rx="3" fill="#0a0805" stroke="#d4af37" stroke-width="2"/><rect x="-14" y="-5" width="28" height="5" fill="#d4af37"/><text x="0" y="29" text-anchor="middle" fill="#d4af37" font-size="10" font-weight="700">مكة</text></g></g></g><polygon points="130,6 123,19 137,19" fill="#d4af37"/><circle cx="130" cy="130" r="6" fill="#d4af37"/></svg>';
 const D=$("qbDial");
 D.addEventListener("pointerdown",e=>{qbPrev=null;try{D.setPointerCapture(e.pointerId);}catch(_){}});
 D.addEventListener("pointermove",e=>{if(qbLive||!D.hasPointerCapture(e.pointerId))return;const r=D.getBoundingClientRect(),cx=r.left+r.width/2,cy=r.top+r.height/2;const a=Math.atan2(e.clientY-cy,e.clientX-cx)*180/Math.PI;if(qbPrev!==null){qbMan=((qbMan-(a-qbPrev))%360+360)%360;qbApply();}qbPrev=a;});
 D.addEventListener("pointerup",()=>{qbPrev=null;});
 $("qbGeo").addEventListener("click",()=>{if(!navigator.geolocation){toast(tr("جهازك لا يدعم تحديد الموقع"));return;}navigator.geolocation.getCurrentPosition(p=>{S.manual={lat:p.coords.latitude.toFixed(4),lng:p.coords.longitude.toFixed(4),tz:-new Date().getTimezoneOffset()/60};saveS();toast(tr("حددنا موقعك"));closeSheet();qiblaSheet();},()=>toast(tr("ما قدرناش نجيبوا موقعك")),{timeout:10000});});
 $("qbStart").addEventListener("click",async()=>{
  try{
   if(typeof DeviceOrientationEvent!=="undefined"&&DeviceOrientationEvent.requestPermission){const r=await DeviceOrientationEvent.requestPermission();if(r!=="granted"){toast(tr("الإذن مرفوض"));return;}}
   if(!qbLive){qbLast=0;qbEv=('ondeviceorientationabsolute' in window)?"deviceorientationabsolute":"deviceorientation";window.addEventListener(qbEv,qbOrient);qbLive=true;$("qbStart").textContent=tr("إيقاف");$("qbHint").textContent=tr("البوصلة نشطة — دوّر حتى يصبح الكعبة عند السهم الذهبي");
    if(qbTimer)clearTimeout(qbTimer);qbTimer=setTimeout(()=>{if(!qbLast){qbStop();$("qbHint").textContent=tr("لم يستقبل الجهاز بيانات البوصلة — أدر القرص بإصبعك");}},4000);}
   else qbStop();
  }catch(err){toast(tr("البوصلة غير متوفرة — استعمل الدوران اليدوي"));}
 });
 qbApply();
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
Object.assign(I18N.fr,{"سمت القبلة": "Azimut de la Qibla", "البوصلة نشطة — دوّر حتى يصبح الكعبة عند السهم الذهبي": "Boussole active — tournez jusqu'à ce que la Kaaba atteigne la flèche dorée", "لم يستقبل الجهاز بيانات البوصلة — أدر القرص بإصبعك": "Aucune donnée de boussole — tournez le cadran avec le doigt", "اتجاهك": "Votre direction", "اجعل الهاتف مستوياً، وحرّكه على شكل ٨ لمعايرة البوصلة": "Tenez le téléphone à plat et décrivez un 8 pour calibrer la boussole"});
Object.assign(I18N.en,{"سمت القبلة": "Qibla bearing", "البوصلة نشطة — دوّر حتى يصبح الكعبة عند السهم الذهبي": "Compass active — turn until the Kaaba reaches the golden arrow", "لم يستقبل الجهاز بيانات البوصلة — أدر القرص بإصبعك": "No compass data received — rotate the dial with your finger", "اتجاهك": "Your heading", "اجعل الهاتف مستوياً، وحرّكه على شكل ٨ لمعايرة البوصلة": "Hold the phone flat and move it in a figure 8 to calibrate the compass"});
Object.assign(I18N.es,{"سمت القبلة": "Acimut de la Qibla", "البوصلة نشطة — دوّر حتى يصبح الكعبة عند السهم الذهبي": "Brújula activa — gira hasta que la Kaaba llegue a la flecha dorada", "لم يستقبل الجهاز بيانات البوصلة — أدر القرص بإصبعك": "Sin datos de brújula — gira el dial con el dedo", "اتجاهك": "Tu dirección", "اجعل الهاتف مستوياً، وحرّكه على شكل ٨ لمعايرة البوصلة": "Sostén el teléfono plano y muévelo en un 8 para calibrar la brújula"});
Object.assign(I18N.tr,{"سمت القبلة": "Kıble azimutu", "البوصلة نشطة — دوّر حتى يصبح الكعبة عند السهم الذهبي": "Pusula aktif — Kabe altın oka gelene kadar dön", "لم يستقبل الجهاز بيانات البوصلة — أدر القرص بإصبعك": "Pusula verisi yok — kadranı parmağınla döndür", "اتجاهك": "Yönün", "اجعل الهاتف مستوياً، وحرّكه على شكل ٨ لمعايرة البوصلة": "Telefonu düz tut ve pusulayı kalibre etmek için 8 çiz"});
Object.assign(I18N.ur,{"سمت القبلة": "قبلے کا زاویہ", "البوصلة نشطة — دوّر حتى يصبح الكعبة عند السهم الذهبي": "قطب نما فعال — گھومیں یہاں تک کہ کعبہ سنہری تیر پر آ جائے", "لم يستقبل الجهاز بيانات البوصلة — أدر القرص بإصبعك": "قطب نمے کا ڈیٹا نہیں ملا — انگلی سے گھمائیں", "اتجاهك": "آپ کی سمت", "اجعل الهاتف مستوياً، وحرّكه على شكل ٨ لمعايرة البوصلة": "فون کو ہموار رکھیں اور 8 کی شکل میں ہلائیں"});'''
h=h[:end]+'\n'+i18n+h[end:]
io.open('index.html','w',encoding='utf-8').write(h)
print('v39 OK',len(h))
