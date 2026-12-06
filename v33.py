import io,re
h=io.open('index.html',encoding='utf-8').read()
start=h.index('/* ---------- TILAWA ---------- */')
end=h.index('\n})();',start)+len('\n})();')
new_block='''/* ---------- TILAWA ---------- */
const TL=''' + io.open('/tmp/tl_data.json',encoding='utf-8').read() + ''';
const TJ=[["أحمد عامر","https://archive.org/download/DROOS-ALTAGWEED-BY-AHMAD-AAMER-20-PART/",[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20],"tj"]];
TL.tj=TJ;
const TLG=[["dz","الجزائر"],["tn","تونس"],["wr","العالم الإسلامي"]];
let tlMode="q",tlG="dz",tlR=-1,tlS_=null,tlRep=false;
function tilawaSheet(){
 openSheet('<h3>'+tr("تعلم الترتيل")+'</h3><div class="chips" id="tlM"></div><div class="chips" id="tlG" style="margin-top:6px"></div><div id="tlL" style="margin-top:12px"></div><div id="tlP" style="margin-top:12px"></div><div class="t2" style="margin-top:10px;text-align:center">'+tr("الاستماع يحتاج اتصالا بالأنترنت")+'</div>');
 renderTlM();
}
function renderTlM(){
 const m=$("tlM");
 m.innerHTML=[["q","القراء"],["tj","أحكام التجويد مع المعلم"]].map(x=>'<button class="chip" style="'+(x[0]===tlMode?'border-color:#ffd700;color:#ffd700':'')+'" data-tlm="'+x[0]+'">'+tr(x[1])+'</button>').join(" ");
 m.querySelectorAll("[data-tlm]").forEach(b=>b.addEventListener("click",()=>{tlMode=b.dataset.tlm;tlG=tlMode==="tj"?"tj":"dz";tlR=-1;renderTlM();}));
 const g=$("tlG");
 if(tlMode==="tj"){g.innerHTML="";g.style.display="none";}
 else{g.style.display="";
  g.innerHTML=TLG.map(x=>'<button class="chip" style="'+(x[0]===tlG?'border-color:#ffd700;color:#ffd700':'')+'" data-tlg="'+x[0]+'">'+tr(x[1])+'</button>').join(" ");
  g.querySelectorAll("[data-tlg]").forEach(b=>b.addEventListener("click",()=>{tlG=b.dataset.tlg;tlR=-1;renderTlL();renderTlP();}));
 }
 renderTlL();renderTlP();
}
function renderTlL(){
 const el=$("tlL");if(!el)return;
 const unit=tlG==="tj"?"دروس":"سورة";
 if(tlR<0){el.innerHTML='<div class="t2" style="margin-bottom:6px">'+(tlG==="tj"?tr("اختر المعلم"):tr("اختر القارئ"))+'</div>'+TL[tlG].map((r,i)=>'<div class="row" style="cursor:pointer" data-tlr="'+i+'"><div class="t1">'+r[0]+'</div><div class="t2">'+r[2].length+' '+unit+'</div></div>').join("");
  el.querySelectorAll("[data-tlr]").forEach(b=>b.addEventListener("click",()=>{tlR=+b.dataset.tlr;renderTlL();}));
 }else{const list=TL[tlG][tlR][2];
  el.innerHTML='<button class="chip" data-tlback>‹ '+TL[tlG][tlR][0]+'</button><div style="margin-top:8px"></div>'+list.map(s=>'<div class="row" style="cursor:pointer" data-tls="'+s+'"><div class="t1">'+(tlG==="tj"?("الدرس "+s):SURAHS[s-1][0])+'</div></div>').join("");
  el.querySelector("[data-tlback]").addEventListener("click",()=>{tlR=-1;renderTlL();renderTlP();});
  el.querySelectorAll("[data-tls]").forEach(b=>b.addEventListener("click",()=>tlPlay(+b.dataset.tls)));
 }
}
function tlPlay(n){tlS_=n;const r=TL[tlG][tlR],a=$("playerAudio");const fn=r[3]==="tj"?String(n).padStart(2,"0")+"_2.mp3":String(n).padStart(3,"0")+".mp3";a.src=r[1]+fn;a.play().catch(()=>{});renderTlP();}
function renderTlP(){
 const el=$("tlP");if(!el)return;
 if(tlR<0||!tlS_){el.innerHTML="";return;}
 const r=TL[tlG][tlR],a=$("playerAudio");
 el.innerHTML='<div class="t1" style="font-weight:900">'+(tlG==="tj"?("الدرس "+tlS_):SURAHS[tlS_-1][0])+' — '+r[0]+'</div><input type="range" id="tlSk" min="0" max="1000" value="0" style="width:100%;direction:ltr;margin:8px 0"><div class="t2" style="direction:ltr;text-align:center" id="tlT">0:00</div><div style="display:flex;gap:8px;justify-content:center;flex-wrap:wrap;margin-top:8px"><button class="btn ghost" id="tlPrev">⏮</button><button class="btn gold" id="tlPP">'+(a.paused?'▶':'⏸')+'</button><button class="btn ghost" id="tlNext">⏭</button><button class="btn ghost" id="tlSt">⏹</button><button class="btn ghost" id="tlRp" style="'+(tlRep?'border-color:#ffd700;color:#ffd700':'')+'">🔁 '+tr("تكرار")+'</button></div>';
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
h=h[:start]+new_block+h[end:]
# i18n additions after last Object.assign(I18N. line
add={
 'fr':{"أحكام التجويد مع المعلم":"Règles de tajwid avec le professeur","القراء":"Récitateurs","اختر المعلم":"Choisissez le professeur","الدرس":"La leçon"},
 'en':{"أحكام التجويد مع المعلم":"Tajweed rules with a teacher","القراء":"Reciters","اختر المعلم":"Choose a teacher","الدرس":"Lesson"},
 'es':{"أحكام التجويد مع المعلم":"Reglas de tajwid con el maestro","القراء":"Recitadores","اختر المعلم":"Elija el maestro","الدرس":"Lección"},
 'tr':{"أحكام التجويد مع المعلم":"Öğretmenle tecvid kuralları","القراء":"Okuyucular","اختر المعلم":"Öğretmen seçin","الدرس":"Ders"},
 'ur':{"أحكام التجويد مع المعلم":"استاد کے ساتھ تجوید کے احکام","القراء":"قاری","اختر المعلم":"استاد منتخب کریں","الدرس":"سبق"}}
import json
lines=h.split('\n')
last=max(i for i,l in enumerate(lines) if 'Object.assign(I18N.' in l)
ins=[('Object.assign(I18N.%s,%s);'%(k,json.dumps(v,ensure_ascii=False))) for k,v in add.items()]
lines[last+1:last+1]=ins
h='\n'.join(lines)
io.open('index.html','w',encoding='utf-8').write(h)
print('v33 patched OK',len(h))
