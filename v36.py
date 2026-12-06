import io
h=io.open('index.html',encoding='utf-8').read()

# 1) tilawa: add ts chip
old='[["q","القراء"],["tj","أحكام التجويد مع المعلم"]]'
assert h.count(old)==1
h=h.replace(old,'[["q","القراء"],["tj","أحكام التجويد مع المعلم"],["ts","تصحيح التلاوة"]]')

# 2) group chips hidden for ts too
old='if(tlMode==="tj"){g.innerHTML="";g.style.display="none";}'
assert h.count(old)==1
h=h.replace(old,'if(tlMode!=="q"){g.innerHTML="";g.style.display="none";}')

# 3) renderTlL handles ts
old='function renderTlL(){\n const el=$("tlL");if(!el)return;'
assert h.count(old)==1
h=h.replace(old,'function renderTlL(){\n if(tlMode==="ts"){renderTsh();return;}\n const el=$("tlL");if(!el)return;')

# 4) mushaf: tafsir button + box before the hint line
old="</div><div class=\"muted\" style=\"font-size:.8rem;text-align:center\">'+tr(\"اسحب لتقليب الصفحات\")"
assert h.count(old)==1
h=h.replace(old,"</div><div style=\"text-align:center;margin-top:8px\"><button class=\"btn ghost\" id=\"mTfsBtn\">'+tr(\"التفسير الميسر\")+'</button></div><div id=\"mTfs\" style=\"display:none;margin-top:8px\"></div><div class=\"muted\" style=\"font-size:.8rem;text-align:center\">'+tr(\"اسحب لتقليب الصفحات\")")

# 5) show(): reset tafsir box on page change
old='$("mNum").textContent=p;const img=$("mImg");'
assert h.count(old)==1
h=h.replace(old,'$("mNum").textContent=p;const tb=$("mTfs");if(tb){tb.style.display="none";tb.innerHTML="";}const img=$("mImg");')

# 6) new code block before data-tool binding
anchor='document.querySelectorAll("[data-tool]")'
j=h.find(anchor); assert j!=-1
code='''const TFS_CACHE={};
async function tfsLoad(){
 const p=S.mshP,box=$("mTfs");if(!box)return;box.style.display="";box.innerHTML='<span class="muted">'+tr("جارٍ التحميل…")+'</span>';
 try{const key="p"+p;
  if(!TFS_CACHE[key]){
   const r=await fetch("https://api.quran.com/api/v4/verses/by_page/"+p+"?fields=text_uthmani&per_page=60");if(!r.ok)throw 0;
   const jj=await r.json();const keys=jj.verses.map(v=>v.verse_key);
   const tfs=await Promise.all(keys.map(k=>fetch("https://api.alquran.cloud/v1/ayah/"+k+"/ar.muyassar").then(x=>x.json()).then(d=>[k,d.data.text]).catch(()=>[k,""])));
   TFS_CACHE[key]=tfs;}
  box.innerHTML=TFS_CACHE[key].map(t=>'<div style="margin-bottom:10px"><b style="color:var(--gold)">'+t[0]+'</b><div class="qayah" style="text-align:right">'+t[1]+'</div></div>').join("");
 }catch(e){box.innerHTML='<span class="muted">'+tr("تعذر التحميل، تحقق من الاتصال")+'</span>';}
}
function renderTsh(){
 const el=$("tlL");if(!el)return;
 el.innerHTML='<div class="t2" style="margin-bottom:6px">'+tr("اختر نطاق الآيات")+' — '+tr("يعمل بأفضل شكل على كروم")+'</div><div class="field"><label>'+tr("السورة")+'</label><select id="tshS">'+SURAHS.map((s,i)=>'<option value="'+i+'">'+s[0]+'</option>').join('')+'</select></div><div style="display:flex;gap:8px"><div class="field" style="flex:1"><label>'+tr("من آية")+'</label><input type="number" id="tshF" value="1" min="1"></div><div class="field" style="flex:1"><label>'+tr("إلى آية")+'</label><input type="number" id="tshT" value="5" min="1"></div></div><div style="display:flex;gap:8px;justify-content:center"><button class="btn gold" id="tshGo">'+tr("ابدأ التصحيح")+'</button><button class="btn ghost" id="tshStop">'+tr("إيقاف")+'</button></div><div class="t2" id="tshSt" style="margin-top:8px"></div><div id="tshBox" style="margin-top:8px;line-height:2.2"></div>';
 const su=$("tshS");const syncRange=()=>{const len=((S.quranR==="warsh"&&window.QWARSH)?QWARSH:QHAFS)[+su.value].length;$("tshT").max=len;$("tshF").max=len;if(+$("tshT").value>len)$("tshT").value=Math.min(5,len);};
 su.addEventListener("change",syncRange);syncRange();
 $("tshGo").addEventListener("click",tshStart);
 $("tshStop").addEventListener("click",tshStop);
}
let tshRec=null,tshTxt="";
function tshNorm(w){return w.replace(/[\\u064B-\\u0655\\u0670\\u0640]/g,"").replace(/[إأآٱا]/g,"ا").replace(/ى/g,"ي").replace(/ؤ/g,"و").replace(/ئ/g,"ي").replace(/ة/g,"ه").replace(/[^\\u0621-\\u064A]/g,"");}
function tshStart(){
 const SR=window.SpeechRecognition||window.webkitSpeechRecognition;
 const st=$("tshSt");if(!SR){st.textContent=tr("التصحيح الصوتي غير مدعوم — جرّب متصفح كروم");return;}
 if(tshRec){try{tshRec.stop();}catch(_){}}
 tshRec=new SR();tshRec.lang="ar-SA";tshRec.continuous=true;tshRec.interimResults=false;tshTxt="";
 st.textContent=tr("يسمعك الآن… اقرأ ثم اضغط إيقاف");
 $("tshGo").style.display="none";
 tshRec.onresult=e=>{for(let i=e.resultIndex;i<e.results.length;i++)if(e.results[i].isFinal)tshTxt+=" "+e.results[i][0].transcript;};
 tshRec.onerror=ev=>{st.textContent=tr("تعذر التعرف على الصوت")+": "+ev.error;$("tshGo").style.display="";};
 tshRec.onend=()=>{if($("tshBox"))tshJudge();};
 try{tshRec.start();}catch(err){st.textContent=tr("تعذر التعرف على الصوت");$("tshGo").style.display="";}
}
function tshStop(){if(tshRec){try{tshRec.stop();}catch(_){}}}
function tshJudge(){
 tshRec=null;$("tshGo").style.display="";
 const si=+$("tshS").value,f=Math.max(1,+$("tshF").value||1);let t=+$("tshT").value||f;t=Math.max(f,Math.min(t,f+9));
 const D=(S.quranR==="warsh"&&window.QWARSH)?QWARSH:QHAFS;
 let exp=[];for(let a=f;a<=Math.min(t,D[si].length);a++)exp=exp.concat(D[si][a-1].split(/\\s+/));
 const EN=exp.map(tshNorm);if(EN.length>400){EN.length=400;exp.length=400;}
 const got=(tshTxt||"").split(/\\s+/).map(tshNorm).filter(Boolean);
 const n=exp.length,m=got.length;
 const dp=Array.from({length:n+1},()=>new Array(m+1).fill(0));
 for(let i=n-1;i>=0;i--)for(let jj=m-1;jj>=0;jj--)dp[i][jj]=EN[i]===got[jj]?dp[i+1][jj+1]+1:Math.max(dp[i+1][jj],dp[i][jj+1]);
 let i=0,jj=0,out=[],ok=0;
 while(i<n&&jj<m){if(EN[i]===got[jj]){out.push('<span style="color:#2ee6a8">'+exp[i]+'</span>');ok++;i++;jj++;}
  else if(dp[i+1][jj]>=dp[i][jj+1]){out.push('<span style="color:#ff7a7a">'+exp[i]+'</span>');i++;}
  else{out.push('<span class="t2">('+got[jj]+')</span>');jj++;}}
 while(i<n){out.push('<span style="color:#ff7a7a">'+exp[i]+'</span>');i++;}
 const pct=n?Math.round(ok/n*100):0;
 $("tshBox").innerHTML='<div class="t1" style="font-weight:900">'+tr("الدقة")+': '+pct+'% ('+ok+'/'+n+')</div><div style="margin-top:6px">'+out.join(" ")+'</div>';
 $("tshSt").textContent="";
}
'''
h=h[:j]+code+h[j:]

# 7) i18n merges after last ur line
import re
mm=list(re.finditer(r'Object\.assign\(I18N\.ur,\{[^\n]*\}\);',h))
end=mm[-1].end()
i18n='''
Object.assign(I18N.fr,{"تصحيح التلاوة": "Corriger la récitation", "اختر نطاق الآيات": "Choisissez la plage des versets", "من آية": "Du verset", "إلى آية": "Au verset", "ابدأ التصحيح": "Commencer la correction", "يسمعك الآن… اقرأ ثم اضغط إيقاف": "Il vous écoute… récitez puis appuyez sur Arrêter", "التصحيح الصوتي غير مدعوم — جرّب متصفح كروم": "La correction vocale n'est pas prise en charge — essayez Chrome", "تعذر التعرف على الصوت": "Reconnaissance vocale impossible", "الدقة": "Précision", "التفسير الميسر": "Tafsir al-Muyassar", "يعمل بأفضل شكل على كروم": "Fonctionne mieux sur Chrome"});
Object.assign(I18N.en,{"تصحيح التلاوة": "Recitation check", "اختر نطاق الآيات": "Choose the ayah range", "من آية": "From ayah", "إلى آية": "To ayah", "ابدأ التصحيح": "Start check", "يسمعك الآن… اقرأ ثم اضغط إيقاف": "Listening now… recite then press Stop", "التصحيح الصوتي غير مدعوم — جرّب متصفح كروم": "Voice check not supported — try Chrome", "تعذر التعرف على الصوت": "Could not recognize speech", "الدقة": "Accuracy", "التفسير الميسر": "Tafsir al-Muyassar", "يعمل بأفضل شكل على كروم": "Works best on Chrome"});
Object.assign(I18N.es,{"تصحيح التلاوة": "Corregir la recitación", "اختر نطاق الآيات": "Elige el rango de aleyas", "من آية": "Desde la aleya", "إلى آية": "Hasta la aleya", "ابدأ التصحيح": "Iniciar corrección", "يسمعك الآن… اقرأ ثم اضغط إيقاف": "Te escucha… recita y pulsa Detener", "التصحيح الصوتي غير مدعوم — جرّب متصفح كروم": "Corrección de voz no compatible — prueba Chrome", "تعذر التعرف على الصوت": "No se pudo reconocer la voz", "الدقة": "Precisión", "التفسير الميسر": "Tafsir al-Muyassar", "يعمل بأفضل شكل على كروم": "Funciona mejor en Chrome"});
Object.assign(I18N.tr,{"تصحيح التلاوة": "Tilavayı düzelt", "اختر نطاق الآيات": "Ayet aralığını seç", "من آية": "Ayetten", "إلى آية": "Ayete", "ابدأ التصحيح": "Düzeltmeyi başlat", "يسمعك الآن… اقرأ ثم اضغط إيقاف": "Seni dinliyor… oku sonra Durdur'a bas", "التصحيح الصوتي غير مدعوم — جرّب متصفح كروم": "Sesli düzeltme desteklenmiyor — Chrome deneyin", "تعذر التعرف على الصوت": "Ses tanınamadı", "الدقة": "Doğruluk", "التفسير الميسر": "Tefsiru'l-Müyessir", "يعمل بأفضل شكل على كروم": "Chrome'da daha iyi çalışır"});
Object.assign(I18N.ur,{"تصحيح التلاوة": "تلاوتے کی تصحیح", "اختر نطاق الآيات": "آیات کا دائرہ منتخب کریں", "من آية": "آیت سے", "إلى آية": "آیت تک", "ابدأ التصحيح": "تصحیح شروع کریں", "يسمعك الآن… اقرأ ثم اضغط إيقاف": "سن رہا ہے… پڑھیں پھر روکیں دبائیں", "التصحيح الصوتي غير مدعوم — جرّب متصفح كروم": "آوازی تصحیح مدعوم نہیں — کروم آزمائیں", "تعذر التعرف على الصوت": "آوت پہچانی نہیں جا سکی", "الدقة": "درستگی", "التفسير الميسر": "تفسیر المیسر", "يعمل بأفضل شكل على كروم": "کروم پر بہتر چلتا ہے"});'''
h=h[:end]+'\n'+i18n+h[end:]

io.open('index.html','w',encoding='utf-8').write(h)
print('v36 patched OK',len(h))
