import io,json
h=io.open('index.html',encoding='utf-8').read()
data=json.load(open('/tmp/tl_data.json'))
# 1) tile in More grid after salatTrack
import re
m=re.search(r'(<button data-tool="salatTrack">.*?</button>)',h,re.S)
assert m,'tile anchor'
tile='<button data-tool="tilawa"><svg viewBox="0 0 24 24" fill="none" stroke-width="2"><path d="M4 14v-2a8 8 0 0 1 16 0v2"/><rect x="3" y="14" width="4" height="6" rx="1"/><rect x="17" y="14" width="4" height="6" rx="1"/></svg>تعلم الترتيل</button>'
h=h[:m.end()]+'\n        '+tile+h[m.end():]
# 2) mini pill before toast
assert 'id="toast"' in h
h=h.replace('<div class="toast" id="toast">','<button id="tlMini" style="display:none;position:fixed;bottom:78px;left:50%;transform:translateX(-50%);z-index:60;border-radius:999px;padding:9px 18px;background:#0d3324;color:#ffd700;border:1px solid #ffd700;font-weight:800;font-family:inherit">⏸ الترتيل</button>\n<div class="toast" id="toast">',1)
# 3) toolsSheet dispatch
old='if(kind==="salatTrack"){salatSheet();return;}'
assert old in h
h=h.replace(old,old+'\n if(kind==="tilawa"){tilawaSheet();return;}',1)
# 4) i18n merges after I18N closes (first ^};$ after line 409)
lines=h.split('\n')
end=None
for i,l in enumerate(lines):
    if i>400 and l.strip()=='};':
        end=i;break
assert end is not None
i18n_add={
 'fr':{"تعلم الترتيل":"Apprendre la récitation","الجزائر":"Algérie","تونس":"Tunisie","العالم الإسلامي":"Monde islamique","الاستماع يحتاج اتصالا بالأنترنت":"L'écoute nécessite une connexion internet","تكرار":"Répéter","اختر القارئ":"Choisissez le récitant","اختر السورة":"Choisissez la sourate"},
 'en':{"تعلم الترتيل":"Learn Tilawa","الجزائر":"Algeria","تونس":"Tunisia","العالم الإسلامي":"Islamic World","الاستماع يحتاج اتصالا بالأنترنت":"Listening requires internet","تكرار":"Repeat","اختر القارئ":"Choose a reciter","اختر السورة":"Choose a surah"},
 'es':{"تعلم الترتيل":"Aprender la recitación","الجزائر":"Argelia","تونس":"Túnez","العالم الإسلامي":"Mundo islámico","الاستماع يحتاج اتصالا بالأنترنت":"La escucha requiere internet","تكرار":"Repetir","اختر القارئ":"Elija el recitador","اختر السورة":"Elija la sura"},
 'tr':{"تعلم الترتيل":"Tilawa Öğren","الجزائر":"Cezayir","تونس":"Tunus","العالم الإسلامي":"İslam Dünyası","الاستماع يحتاج اتصالا بالأنترنت":"Dinlemek için internet gerekir","تكرار":"Tekrar","اختر القارئ":"Okuyucu seçin","اختر السورة":"Sure seçin"},
 'ur':{"تعلم الترتيل":"تلاوا سیکھیں","الجزائر":"الجزائر","تونس":"تونس","العالم الإسلامي":"اسلامی دنیا","الاستماع يحتاج اتصالا بالأنترنت":"سننے کے لیے انٹرنیٹ ضروری ہے","تكرار":"دہرائیں","اختر القارئ":"قاری منتخب کریں","اختر السورة":"سورہ منتخب کریں"}}
js_i18n='\n'.join('Object.assign(I18N.%s,%s);'%(k,json.dumps(v,ensure_ascii=False)) for k,v in i18n_add.items())
lines.insert(end,js_i18n)
h='\n'.join(lines)
# 5) tilawa JS before closing </script> of main script (after data-tool wiring)
anchor='document.querySelectorAll("[data-tool]").forEach(b=>b.addEventListener("click",()=>toolsSheet(b.dataset.tool)));'
assert anchor in h
tljs=anchor+'''

/* ---------- TILAWA ---------- */
const TL='''+json.dumps(data,ensure_ascii=False)+''';
const TLG=[["dz","الجزائر"],["tn","تونس"],["wr","العالم الإسلامي"]];
let tlG="dz",tlR=-1,tlS_=null,tlRep=false;
function tilawaSheet(){
 openSheet('<h3>'+tr("تعلم الترتيل")+'</h3><div class="chips" id="tlG"></div><div id="tlL" style="margin-top:12px"></div><div id="tlP" style="margin-top:12px"></div><div class="t2" style="margin-top:10px;text-align:center">'+tr("الاستماع يحتاج اتصالا بالأنترنت")+'</div>');
 renderTlG();
}
function renderTlG(){
 const g=$("tlG");
 g.innerHTML=TLG.map(x=>'<button class="chip" style="'+(x[0]===tlG?'border-color:#ffd700;color:#ffd700':'')+'" data-tlg="'+x[0]+'">'+tr(x[1])+'</button>').join(" ");
 g.querySelectorAll("[data-tlg]").forEach(b=>b.addEventListener("click",()=>{tlG=b.dataset.tlg;tlR=-1;renderTlL();}));
 renderTlL();renderTlP();
}
function renderTlL(){
 const el=$("tlL");if(!el)return;
 if(tlR<0){el.innerHTML='<div class="t2" style="margin-bottom:6px">'+tr("اختر القارئ")+'</div>'+TL[tlG].map((r,i)=>'<div class="row" style="cursor:pointer" data-tlr="'+i+'"><div class="t1">'+r[0]+'</div><div class="t2">'+r[2].length+' سورة</div></div>').join("");
  el.querySelectorAll("[data-tlr]").forEach(b=>b.addEventListener("click",()=>{tlR=+b.dataset.tlr;renderTlL();}));
 }else{const list=TL[tlG][tlR][2];
  el.innerHTML='<button class="chip" data-tlback>‹ '+TL[tlG][tlR][0]+'</button><div style="margin-top:8px"></div>'+list.map(s=>'<div class="row" style="cursor:pointer" data-tls="'+s+'"><div class="t1">'+SURAHS[s-1][0]+'</div></div>').join("");
  el.querySelector("[data-tlback]").addEventListener("click",()=>{tlR=-1;renderTlL();renderTlP();});
  el.querySelectorAll("[data-tls]").forEach(b=>b.addEventListener("click",()=>tlPlay(+b.dataset.tls)));
 }
}
function tlPlay(n){tlS_=n;const r=TL[tlG][tlR],a=$("playerAudio");a.src=r[1]+String(n).padStart(3,"0")+".mp3";a.play().catch(()=>{});renderTlP();}
function renderTlP(){
 const el=$("tlP");if(!el)return;
 if(tlR<0||!tlS_){el.innerHTML="";return;}
 const r=TL[tlG][tlR],a=$("playerAudio");
 el.innerHTML='<div class="t1" style="font-weight:900">'+SURAHS[tlS_-1][0]+' — '+r[0]+'</div><input type="range" id="tlSk" min="0" max="1000" value="0" style="width:100%;direction:ltr;margin:8px 0"><div class="t2" style="direction:ltr;text-align:center" id="tlT">0:00</div><div style="display:flex;gap:8px;justify-content:center;flex-wrap:wrap;margin-top:8px"><button class="btn ghost" id="tlPrev">⏮</button><button class="btn gold" id="tlPP">'+(a.paused?'▶':'⏸')+'</button><button class="btn ghost" id="tlNext">⏭</button><button class="btn ghost" id="tlSt">⏹</button><button class="btn ghost" id="tlRp" style="'+(tlRep?'border-color:#ffd700;color:#ffd700':'')+'">🔁 '+tr("تكرار")+'</button></div>';
 $("tlPrev").addEventListener("click",()=>tlNav(-1));$("tlNext").addEventListener("click",()=>tlNav(1));
 $("tlPP").addEventListener("click",()=>{a.paused?a.play():a.pause();renderTlP();});
 $("tlSt").addEventListener("click",()=>{a.pause();a.removeAttribute("src");tlS_=null;renderTlP();});
 $("tlRp").addEventListener("click",()=>{tlRep=!tlRep;renderTlP();});
 $("tlSk").addEventListener("input",e=>{if(a.duration)try{a.currentTime=e.target.value/1000*a.duration}catch(_){}});
}
function tlNav(d){const list=TL[tlG][tlR][2];if(tlR<0||!tlS_)return;const i=list.indexOf(tlS_);const n=list[i+d];if(n)tlPlay(n);}
(function(){const a=$("playerAudio");
 a.addEventListener("timeupdate",()=>{const sk=$("tlSk"),tt=$("tlT");if(sk&&a.duration)sk.value=Math.round(a.currentTime/a.duration*1000);if(tt){tt.textContent=Math.floor(a.currentTime/60)+":"+String(Math.floor(a.currentTime%60)).padStart(2,"0");}});
 a.addEventListener("ended",()=>{if(tlRep&&tlS_){a.currentTime=0;a.play();}else tlNav(1);});
 const mini=$("tlMini");
 mini.addEventListener("click",()=>{a.paused?a.play():a.pause();});
 a.addEventListener("playing",()=>{mini.style.display="";});
 a.addEventListener("pause",()=>{if(!a.currentSrc)mini.style.display="none";});
 a.addEventListener("error",()=>{const t=$("tlT");if(t)t.textContent="تعذر التحميل — تحقق من الأنترنت";});
})();'''
h=h.replace(anchor,tljs,1)
io.open('index.html','w',encoding='utf-8').write(h)
print('v32 patched OK',len(h))
