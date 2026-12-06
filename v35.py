import io
h=io.open('index.html',encoding='utf-8').read()

# 1) home quick row: insert two buttons after the quran quick button (first occurrence)
q='<button data-tool="quran"><svg viewBox="0 0 24 24" fill="none" stroke-width="2"><path d="M4 19.5A2.5 2.5 0 016.5 17H20V3H6.5A2.5 2.5 0 004 5.5v14z"/><path d="M4 19.5A2.5 2.5 0 006.5 22H20v-5"/></svg><span>القرآن</span></button>'
i=h.find(q); assert i!=-1 and i<20000, i
ins='\n      <button data-tool="mushaf"><svg viewBox="0 0 24 24" fill="none" stroke-width="2"><path d="M12 6.5C10.5 5 8 4.5 5 4.5v13c3 0 5.5.5 7 2 1.5-1.5 4-2 7-2v-13c-3 0-5.5.5-7 2z"/><path d="M12 6.5v13"/></svg><span>المصحف</span></button>\n      <button data-tool="mushaf_tr"><svg viewBox="0 0 24 24" fill="none" stroke-width="2"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3 3 15 0 18M12 3c-3 3-3 15 0 18"/></svg><span>المصحف المترجم</span></button>'
h=h[:i+len(q)]+ins+h[i+len(q):]

# 2) More grid: two tiles between tilawa and settings
old='<svg viewBox="0 0 24 24" fill="none" stroke-width="2"><path d="M4 14v-2a8 8 0 0 1 16 0v2"/><rect x="3" y="14" width="4" height="6" rx="1"/><rect x="17" y="14" width="4" height="6" rx="1"/></svg>تعلم الترتيل</button><button data-tool="settings"'
assert h.count(old)==1
tiles='<svg viewBox="0 0 24 24" fill="none" stroke-width="2"><path d="M4 14v-2a8 8 0 0 1 16 0v2"/><rect x="3" y="14" width="4" height="6" rx="1"/><rect x="17" y="14" width="4" height="6" rx="1"/></svg>تعلم الترتيل</button><button data-tool="mushaf"><svg viewBox="0 0 24 24" fill="none" stroke-width="2"><path d="M12 6.5C10.5 5 8 4.5 5 4.5v13c3 0 5.5.5 7 2 1.5-1.5 4-2 7-2v-13c-3 0-5.5.5-7 2z"/><path d="M12 6.5v13"/></svg>المصحف بتقليب الصفحات</button><button data-tool="mushaf_tr"><svg viewBox="0 0 24 24" fill="none" stroke-width="2"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3 3 15 0 18M12 3c-3 3-3 15 0 18"/></svg>المصحف المترجم</button><button data-tool="settings"'
h=h.replace(old,tiles)

# 3) dispatcher
dk='if(kind==="quran"){quranSheet();return;}'
assert h.count(dk)==1
h=h.replace(dk,dk+'\n if(kind==="mushaf"){mushafSheet();return;}\n if(kind==="mushaf_tr"){mushafTrSheet();return;}')

# 4) JS code before the data-tool binding line
anchor='document.querySelectorAll("[data-tool]")'
j=h.find(anchor); assert j!=-1
code='''/* ---------- MUSHAF ---------- */
const MSH={hafs:{name:"حفص عن عاصم",url:p=>"https://cdn.jsdelivr.net/gh/SakinaDevGroup/mushaf-madani-cdn@main/light/p"+p+".png"},warsh:{name:"ورش عن نافع",url:p=>"https://cdn.jsdelivr.net/gh/almandoub15-cell/quran-warsh-pages@main/pages/"+String(p).padStart(3,"0")+".jpg"},shubah:{name:"شعبة عن عاصم",url:p=>"https://cdn.jsdelivr.net/gh/ursolom/mushaf-shubah-assets@main/images/high/p_"+String(p).padStart(3,"0")+".webp"}};
const MSH_TOTAL=604;
const MSH_START=[1,2,50,74,106,128,151,177,187,208,221,235,249,255,262,267,282,293,305,312,322,332,342,350,359,367,377,385,396,404,411,415,418,428,434,440,446,453,458,467,477,483,489,496,499,502,507,511,515,518,520,523,526,528,531,534,537,542,545,549,551,553,554,556,558,560,562,564,566,568,570,572,574,575,577,578,580,582,583,585,586,587,587,589,590,591,591,592,593,594,595,595,596,596,597,597,598,598,599,599,600,600,601,601,601,602,602,602,603,603,603,604,604,604];
if(MSH_START.length!==114)console.warn("MSH_START",MSH_START.length);
const MTR=[["en.sahih","English"],["fr.hamidullah","Français"],["es.cortes","Español"],["tr.diyanet","Türkçe"],["ur.jalandhry","اردو"],["ru.kuliev","Русский"],["id.indonesian","Indonesia"],["de.aburida","Deutsch"]];
const MTR_CACHE={};
function mushafSheet(){
 S.mshR=S.mshR||"hafs";S.mshP=S.mshP||1;
 openSheet('<h3>'+tr("المصحف بتقليب الصفحات")+'</h3><div class="field"><label>'+tr("الرواية")+'</label><select id="mRiwa">'+Object.keys(MSH).map(k=>'<option value="'+k+'"'+(k===S.mshR?" selected":"")+'>'+MSH[k].name+'</option>').join('')+'</select></div><div class="field"><label>'+tr("الانتقال إلى سورة")+'</label><select id="mSurah">'+SURAHS.map((s,i)=>'<option value="'+i+'">'+s[0]+'</option>').join('')+'</select></div><div class="center" style="margin-bottom:8px"><button class="btn ghost" id="mPrev">› '+tr("السابقة")+'</button> <b id="mNum">'+S.mshP+'</b> / '+MSH_TOTAL+' <button class="btn ghost" id="mNext">'+tr("التالية")+' ‹</button></div><div class="center" style="margin-bottom:8px"><input type="number" id="mGo" min="1" max="'+MSH_TOTAL+'" placeholder="'+tr("رقم الصفحة")+'" style="width:110px"> <button class="btn ghost" id="mGoBtn">'+tr("اذهب")+'</button></div><div id="mWrap" style="text-align:center"><img id="mImg" alt="mushaf" src="'+MSH[S.mshR].url(S.mshP)+'" style="max-width:100%;border-radius:12px;background:#fff"></div><div class="muted" style="font-size:.8rem;text-align:center">'+tr("اسحب لتقليب الصفحات")+' — '+tr("يحتاج اتصالا بالأنترنت")+'</div>');
 const show=p=>{p=Math.max(1,Math.min(MSH_TOTAL,p));S.mshP=p;saveS();$("mNum").textContent=p;const img=$("mImg");img.src=MSH[S.mshR].url(p);const pre=new Image();pre.src=MSH[S.mshR].url(p+1);};
 $("mPrev").addEventListener("click",()=>show(S.mshP-1));
 $("mNext").addEventListener("click",()=>show(S.mshP+1));
 $("mGoBtn").addEventListener("click",()=>{const v=+$("mGo").value;if(v>=1&&v<=MSH_TOTAL)show(v);});
 $("mGo").addEventListener("keydown",e=>{if(e.key==="Enter")$("mGoBtn").click();});
 $("mRiwa").addEventListener("change",e=>{S.mshR=e.target.value;saveS();show(S.mshP);});
 $("mSurah").addEventListener("change",e=>{show(MSH_START[+e.target.value]);});
 let sx=null;
 $("mWrap").addEventListener("touchstart",e=>{sx=e.touches[0].clientX;},{passive:true});
 $("mWrap").addEventListener("touchend",e=>{if(sx===null)return;const dx=e.changedTouches[0].clientX-sx;if(Math.abs(dx)>40)show(S.mshP+(dx>0?-1:1));sx=null;},{passive:true});
}
function mushafTrSheet(){
 S.mtrL=S.mtrL||"fr.hamidullah";
 openSheet('<h3>'+tr("المصحف المترجم")+'</h3><div class="field"><label>'+tr("اللغة")+'</label><select id="tLang">'+MTR.map(x=>'<option value="'+x[0]+'"'+(x[0]===S.mtrL?" selected":"")+'>'+x[1]+'</option>').join('')+'</select></div><div class="field"><label>'+tr("السورة")+'</label><select id="tSurah">'+SURAHS.map((s,i)=>'<option value="'+i+'">'+s[0]+'</option>').join('')+'</select></div><div id="tBox" class="muted" style="text-align:center">'+tr("جارٍ التحميل…")+'</div><div class="muted" style="font-size:.8rem">'+tr("يحتاج اتصالا بالأنترنت")+'</div>');
 const load=()=>{const si=+$("tSurah").value,lang=$("tLang").value,key=lang+":"+si;
  const render=a=>{$("tBox").innerHTML=a.map(v=>'<div class="qayah" style="text-align:right"><b style="color:var(--gold)">'+v.numberInSurah+'.</b> '+v.text+'</div>').join("");};
  if(MTR_CACHE[key]){render(MTR_CACHE[key]);return;}
  $("tBox").innerHTML='<span class="muted">'+tr("جارٍ التحميل…")+'</span>';
  fetch("https://api.alquran.cloud/v1/surah/"+(si+1)+"/"+lang).then(r=>{if(!r.ok)throw 0;return r.json();}).then(j=>{MTR_CACHE[key]=j.data.ayahs;render(j.data.ayahs);}).catch(()=>{$("tBox").innerHTML='<span class="muted">'+tr("تعذر التحميل، تحقق من الاتصال")+'</span>';});};
 $("tLang").addEventListener("change",e=>{S.mtrL=e.target.value;saveS();load();});
 $("tSurah").addEventListener("change",load);
 load();
}
'''
h=h[:j]+code+h[j:]

# 5) i18n merges after the last I18N.ur Object.assign line
import re
mm=list(re.finditer(r'Object\.assign\(I18N\.ur,\{[^\n]*\}\);',h))
assert mm, "no ur merge"
end=mm[-1].end()
i18n='''
Object.assign(I18N.fr,{"المصحف بتقليب الصفحات": "Mus'haf avec pages à tourner", "المصحف المترجم": "Mus'haf traduit", "المصحف": "Mus'haf", "الانتقال إلى سورة": "Aller à la sourate", "الرواية": "Riwâya", "السورة": "Sourate", "اللغة": "Langue", "السابقة": "Précédente", "التالية": "Suivante", "رقم الصفحة": "N° de page", "اذهب": "Aller", "اسحب لتقليب الصفحات": "Glissez pour tourner les pages", "جارٍ التحميل…": "Chargement…", "تعذر التحميل، تحقق من الاتصال": "Échec du chargement, vérifiez la connexion", "يحتاج اتصالا بالأنترنت": "Nécessite une connexion internet"});
Object.assign(I18N.en,{"المصحف بتقليب الصفحات": "Page-flip Mushaf", "المصحف المترجم": "Translated Mushaf", "المصحف": "Mushaf", "الانتقال إلى سورة": "Go to surah", "الرواية": "Riwaya", "السورة": "Surah", "اللغة": "Language", "السابقة": "Previous", "التالية": "Next", "رقم الصفحة": "Page number", "اذهب": "Go", "اسحب لتقليب الصفحات": "Swipe to flip pages", "جارٍ التحميل…": "Loading…", "تعذر التحميل، تحقق من الاتصال": "Couldn't load, check your connection", "يحتاج اتصالا بالأنترنت": "Requires internet connection"});
Object.assign(I18N.es,{"المصحف بتقليب الصفحات": "Mushaf con paso de páginas", "المصحف المترجم": "Mushaf traducido", "المصحف": "Mushaf", "الانتقال إلى سورة": "Ir a la sura", "الرواية": "Riwaya", "السورة": "Sura", "اللغة": "Idioma", "السابقة": "Anterior", "التالية": "Siguiente", "رقم الصفحة": "N.º de página", "اذهب": "Ir", "اسحب لتقليب الصفحات": "Desliza para pasar las páginas", "جارٍ التحميل…": "Cargando…", "تعذر التحميل، تحقق من الاتصال": "No se pudo cargar, verifica la conexión", "يحتاج اتصالا بالأنترنت": "Requiere conexión a internet"});
Object.assign(I18N.tr,{"المصحف بتقليب الصفحات": "Sayfa çevirmeli Mushaf", "المصحف المترجم": "Çevirili Mushaf", "المصحف": "Mushaf", "الانتقال إلى سورة": "Sureye git", "الرواية": "Rivayet", "السورة": "Sure", "اللغة": "Dil", "السابقة": "Önceki", "التالية": "Sonraki", "رقم الصفحة": "Sayfa numarası", "اذهب": "Git", "اسحب لتقليب الصفحات": "Sayfaları çevirmek için kaydırın", "جارٍ التحميل…": "Yükleniyor…", "تعذر التحميل، تحقق من الاتصال": "Yüklenemedi, bağlantıyı kontrol edin", "يحتاج اتصالا بالأنترنت": "İnternet bağlantısı gerekir"});
Object.assign(I18N.ur,{"المصحف بتقليب الصفحات": "صفحات والا مصحف", "المصحف المترجم": "مترجم مصحف", "المصحف": "مصحف", "الانتقال إلى سورة": "سورہ پر جائیں", "الرواية": "روایت", "السورة": "سورہ", "اللغة": "زبان", "السابقة": "پچھلی", "التالية": "اگلی", "رقم الصفحة": "صفحہ نمبر", "اذهب": "جائیں", "اسحب لتقلیب الصفحات": "صفحات پلٹنے کے لیے سکرول کریں", "جارٍ التحميل…": "لوڈ ہو رہا ہے…", "تعذر التحميل، تحقق من الاتصال": "لوڈ نہیں ہوا، انٹرنیٹ چیک کریں", "يحتاج اتصالا بالأنترنت": "انٹرنیٹ کی ضرورت ہے"});'''
h=h[:end]+'\n'+i18n+h[end:]

io.open('index.html','w',encoding='utf-8').write(h)
print('v35 patched OK',len(h))
