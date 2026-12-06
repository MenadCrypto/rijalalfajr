import io,sys
h=io.open('index.html',encoding='utf-8').read()
orig=h

BTN='<button data-tool="hifz"><svg viewBox="0 0 24 24" fill="none" stroke-width="2"><path d="M12 2a3 3 0 00-3 3v6a3 3 0 006 0V5a3 3 0 00-3-3z"/><path d="M19 10v1a7 7 0 01-14 0v-1M12 18v4"/></svg>حفظ القرآن</button>'
assert h.count('<button data-tool="quran">')==1
h=h.replace('<button data-tool="quran">',BTN+'<button data-tool="quran">')

assert h.count('if(kind==="quran"){quranSheet();return;}')==1
h=h.replace('if(kind==="quran"){quranSheet();return;}','if(kind==="quran"){quranSheet();return;}\n if(kind==="hifz"){hifzSheet();return;}')

HIFZ=r'''/* ---------- HIFZ ---------- */
const hzState=()=>{S.hifz=S.hifz||{};S.hifz.mem=S.hifz.mem||{};S.hifz.recs=S.hifz.recs||[];return S.hifz;};
function hzDB(){return new Promise((res,rej)=>{const r=indexedDB.open("rafHifz",1);r.onupgradeneeded=e=>{const d=e.target.result;if(!d.objectStoreNames.contains("recs"))d.createObjectStore("recs");};r.onsuccess=e=>res(e.target.result);r.onerror=()=>rej(r.error);});}
async function hzPut(id,blob){const db=await hzDB();return new Promise((res,rej)=>{const t=db.transaction("recs","readwrite");t.objectStore("recs").put(blob,id);t.oncomplete=()=>res();t.onerror=()=>rej(t.error);});}
async function hzGet(id){const db=await hzDB();return new Promise((res,rej)=>{const t=db.transaction("recs","readonly");const q=t.objectStore("recs").get(id);q.onsuccess=()=>res(q.result);q.onerror=()=>rej(q.error);});}
async function hzDel(id){const db=await hzDB();return new Promise((res,rej)=>{const t=db.transaction("recs","readwrite");t.objectStore("recs").delete(id);t.oncomplete=()=>res();t.onerror=()=>rej(t.error);});}
function hzSName(i){return SURAHS[i][0].replace(/^سُورَةُ\s*/,"").replace(/^سورة\s*/,"");}
function hifzSheet(){
 const H=hzState();let hzRange=null,hzHide=false,hzRec=null,hzChunks=[],hzRecId=null,hzBtn=null;
 openSheet('<h3>'+tr("حفظ القرآن")+'</h3><div class="field"><label>'+tr("السورة")+'</label><select id="hzSura">'+SURAHS.map((s,i)=>'<option value="'+i+'">'+(i+1)+'. '+hzSName(i)+' — '+s[1]+'</option>').join("")+'</select></div><div style="display:flex;gap:8px"><div class="field" style="flex:1"><label>'+tr("من آية")+'</label><input type="number" id="hzA1" min="1" value="1"></div><div class="field" style="flex:1"><label>'+tr("إلى آية")+'</label><input type="number" id="hzA2" min="1" value="5"></div></div><div class="center" style="margin:4px 0 8px;gap:8px"><button class="btn" id="hzShow">'+tr("عرض الآيات")+'</button><button class="btn ghost" id="hzHideBtn">'+tr("إخفاء النص")+'</button></div><div id="hzBody"></div><div class="field"><label>'+tr("تسجيل التسميع")+'</label><div class="center" style="margin:4px 0"><button class="btn gold" id="hzRecBtn">'+tr("🎙 سجّل تسميعك")+'</button></div><div id="hzRecs"></div><p class="muted" style="margin-top:4px">'+tr("تسميعك يُحفظ على جهازك فقط.")+'</p></div>');
 const si=()=>+document.getElementById("hzSura").value;
 const rng=()=>{const a1=Math.max(1,+document.getElementById("hzA1").value||1);const n=SURAHS[si()][1];const a2=Math.min(n,Math.max(a1,+document.getElementById("hzA2").value||a1));return{si:si(),a1:a1,a2:a2};};
 const prog=()=>{const m=H.mem[hzRange.si]||[];let c=0;for(let k=hzRange.a1;k<=hzRange.a2;k++)if(m.includes(k))c++;return{c:c,n:hzRange.a2-hzRange.a1+1};};
 const renderBody=()=>{
  loadQuran(S.quranR,()=>{
   const txt=window[S.quranR==="hafs"?"QHAFS":"QWARSH"][hzRange.si];
   let out='<div class="field">';
   for(let k=hzRange.a1;k<=hzRange.a2;k++){const done=(H.mem[hzRange.si]||[]).includes(k);
    out+='<div style="display:flex;align-items:flex-start;gap:8px;margin-bottom:6px"><input type="checkbox" data-hzm="'+k+'"'+(done?" checked":"")+' style="margin-top:6px"><div style="flex:1;font-size:1.05rem;line-height:2">'+(hzHide?'<span style="letter-spacing:8px;color:var(--muted)">•••</span>':txt[k-1])+' <span style="color:var(--gd);font-family:Amiri">﴿'+arNum(k)+'﴾</span></div></div>';}
   const p=prog();
   out+='</div><div class="field"><label>'+tr("التقدم")+'</label><div style="height:10px;background:var(--line);border-radius:6px;overflow:hidden"><div id="hzFill" style="height:100%;background:var(--gd);width:'+Math.round(p.c/p.n*100)+'%;transition:width .3s"></div></div><div class="muted" style="text-align:center;margin-top:4px" id="hzPct">'+p.c+' / '+p.n+' '+tr("حفظتها")+'</div></div>';
   document.getElementById("hzBody").innerHTML=out;
   document.querySelectorAll("[data-hzm]").forEach(cb=>cb.addEventListener("change",()=>{const s=hzRange.si;H.mem[s]=H.mem[s]||[];const k=+cb.dataset.hzm;const ix=H.mem[s].indexOf(k);if(cb.checked&&ix<0)H.mem[s].push(k);if(!cb.checked&&ix>=0)H.mem[s].splice(ix,1);saveS();const q=prog();document.getElementById("hzFill").style.width=Math.round(q.c/q.n*100)+"%";document.getElementById("hzPct").textContent=q.c+" / "+q.n+" "+tr("حفظتها");}));
  });};
 const renderRecs=()=>{
  const el=document.getElementById("hzRecs");if(!el)return;
  el.innerHTML=H.recs.length?H.recs.map((r,j)=>'<div class="row"><div class="t1">'+hzSName(r.si)+' ﴿'+arNum(r.a1)+'-'+arNum(r.a2)+'﴾</div><button class="del" data-hzp="'+j+'" style="min-width:38px">▶</button><button class="del" data-hzd="'+j+'">'+tr("حذف")+'</button></div>').join(""):'<p class="muted">'+tr("لا تسجيلات بعد.")+'</p>';
  el.querySelectorAll("[data-hzp]").forEach(b=>b.addEventListener("click",async()=>{const r=H.recs[+b.dataset.hzp];const blob=await hzGet(r.id);if(!blob){toast(tr("ملف غير صالح"));return;}new Audio(URL.createObjectURL(blob)).play();toast(tr("▶ الصوت يشتغل الآن"));}));
  el.querySelectorAll("[data-hzd]").forEach(b=>b.addEventListener("click",async()=>{const j=+b.dataset.hzd;const r=H.recs[j];await hzDel(r.id).catch(()=>{});H.recs.splice(j,1);saveS();renderRecs();}));};
 document.getElementById("hzShow").addEventListener("click",()=>{hzRange=rng();renderBody();});
 document.getElementById("hzHideBtn").addEventListener("click",e=>{if(!hzRange){hzRange=rng();}hzHide=!hzHide;e.target.textContent=hzHide?tr("إظهار النص"):tr("إخفاء النص");renderBody();});
 renderRecs();
 document.getElementById("hzRecBtn").addEventListener("click",async e=>{
  if(hzRec){hzRec.stop();return;}
  if(!hzRange)hzRange=rng();
  try{const st=await navigator.mediaDevices.getUserMedia({audio:true});
   hzRec=new MediaRecorder(st);hzChunks=[];hzRecId="h"+Date.now();
   hzRec.ondataavailable=ev=>{if(ev.data.size)hzChunks.push(ev.data);};
   hzRec.onstop=async()=>{st.getTracks().forEach(t=>t.stop());const blob=new Blob(hzChunks,{type:hzRec.mimeType||"audio/webm"});const r={id:hzRecId,si:hzRange.si,a1:hzRange.a1,a2:hzRange.a2,ts:Date.now()};try{await hzPut(hzRecId,blob);}catch(err){}
    H.recs.unshift(r);saveS();hzRec=null;hzBtn.textContent=tr("🎙 سجّل تسميعك");renderRecs();toast(tr("انتهى التسجيل"));};
   hzRec.start();hzBtn=e.target;e.target.textContent=tr("⏹ إيقاف التسجيل");toast("⏺ "+tr("تسجيل التسميع"));
  }catch(err){toast(tr("التسجيل يحتاج إذن الميكروفون"));}
 });
}
'''
assert h.count('/* ---------- NAV ---------- */')==1
h=h.replace('/* ---------- NAV ---------- */',HIFZ+'/* ---------- NAV ---------- */')

FR='"حفظ القرآن": "Mémorisation du Coran", "السورة": "La sourate", "من آية": "De l\'ayah", "إلى آية": "À l\'ayah", "عرض الآيات": "Afficher les versets", "إخفاء النص": "Masquer le texte", "إظهار النص": "Afficher le texte", "تسجيل التسميع": "Enregistrement de la récitation", "🎙 سجّل تسميعك": "🎙 Enregistre ta récitation", "⏹ إيقاف التسجيل": "⏹ Arrêter l\'enregistrement", "لا تسجيلات بعد.": "Aucun enregistrement.", "حذف": "Supprimer", "التقدم": "Progression", "حفظتها": "mémorisés", "تسميعك يُحفظ على جهازك فقط.": "Ta récitation reste sur ton appareil.", "انتهى التسجيل": "Enregistrement terminé", "التسجيل يحتاج إذن الميكروفون": "Le micro est requis pour enregistrer", '
EN='"حفظ القرآن": "Quran Memorization", "السورة": "Surah", "من آية": "From ayah", "إلى آية": "To ayah", "عرض الآيات": "Show verses", "إخفاء النص": "Hide text", "إظهار النص": "Show text", "تسجيل التسميع": "Record your recitation", "🎙 سجّل تسميعك": "🎙 Record your recitation", "⏹ إيقاف التسجيل": "⏹ Stop recording", "لا تسجيلات بعد.": "No recordings yet.", "حذف": "Delete", "التقدم": "Progress", "حفظتها": "memorized", "تسميعك يُحفظ على جهازك فقط.": "Your recitations stay on your device.", "انتهى التسجيل": "Recording saved", "التسجيل يحتاج إذن الميكروفون": "Microphone permission is needed", '
ES='"حفظ القرآن": "Memorización del Corán", "السورة": "Surah", "من آية": "Desde la aleya", "إلى آية": "Hasta la aleya", "عرض الآيات": "Mostrar versículos", "إخفاء النص": "Ocultar texto", "إظهار النص": "Mostrar texto", "تسجيل التسميع": "Grabar tu recitación", "🎙 سجّل تسميعك": "🎙 Graba tu recitación", "⏹ إيقاف التسجيل": "⏹ Detener grabación", "لا تسجيلات بعد.": "Aún no hay grabaciones.", "حذف": "Eliminar", "التقدم": "Progreso", "حفظتها": "memorizadas", "تسميعك يُحفظ على جهازك فقط.": "Tus recitaciones se quedan en tu dispositivo.", "انتهى التسجيل": "Grabación guardada", "التسجيل يحتاج إذن الميكروفون": "Se necesita permiso del micrófono", '
TR='"حفظ القرآن": "Kur\'an Hıfzı", "السورة": "Sure", "من آية": "Ayet no", "إلى آية": "Ayet no", "عرض الآيات": "Ayetleri göster", "إخفاء النص": "Metni gizle", "إظهار النص": "Metni göster", "تسجيل التسميع": "Okuma kaydı", "🎙 سجّل تسميعك": "🎙 Okumanı kaydet", "⏹ إيقاف التسجيل": "⏹ Kaydı durdur", "لا تسجيلات بعد.": "Henüz kayıt yok.", "حذف": "Sil", "التقدم": "İlerleme", "حفظتها": "ezberlendi", "تسميعك يُحفظ على جهازك فقط.": "Kayıtların cihazında kalır.", "انتهى التسجيل": "Kayıt tamamlandı", "التسجيل يحتاج إذن الميكروفون": "Mikrofon izni gerekli", '
UR='"حفظ القرآن": "قرآن کی حفظ", "السورة": "سورہ", "من آية": "آیت سے", "إلى آية": "آیت تک", "عرض الآيات": "آیات دکھائیں", "إخفاء النص": "متن چھپائیں", "إظهار النص": "متن دکھائیں", "تسجيل التسميع": "تلاوت کی ریکارڈنگ", "🎙 سجّل تسميعك": "🎙 اپنی تلاوت ریکارڈ کریں", "⏹ إيقاف التسجيل": "⏹ ریکارڈ روکیں", "لا تسجيلات بعد.": "ابھی کوئی ریکارڈنگ نہیں۔", "حذف": "حذف کریں", "التقدم": "پیش رفت", "حفظتها": "یاد ہو گئیں", "تسميعك يُحفظ على جهازك فقط.": "آپ کی تلاوتیں صرف آپ کے ڈیوائس پر رہتی ہیں۔", "انتهى التسجيل": "ریکارڈ محفوظ ہو گیا", "التسجيل يحتاج إذن الميكروفون": "مائیکروفون کی اجازت درکار ہے", '
for anchor,new in [('"الرئيسية": "Accueil",',FR),('"الرئيسية": "Home",',EN),('"الرئيسية": "Inicio",',ES),('"الرئيسية": "Ana Sayfa",',TR),('"الرئيسية": "ہوم",',UR)]:
 assert h.count(anchor)==1,anchor
 h=h.replace(anchor,anchor+new)

assert h!=orig
io.open('index.html','w',encoding='utf-8').write(h)
print("hifz patched OK",len(h))
