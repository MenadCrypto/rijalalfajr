import re,esprima,json,pickle
h=open('index.html',encoding='utf-8').read()
T=json.load(open('i18n_trans.json',encoding='utf-8'))
KEYS=pickle.load(open('i18n_keys.pkl','rb'))
FR,EN,ES,TR,UR,MON,DAY=T['FR'],T['EN'],T['ES'],T['TR'],T['UR'],T['MON'],T['DAY']

h=re.sub(r'PR_NAMES\[([A-Za-z]+)\]',r'prName(\1)',h)
h=re.sub(r'AR_MONTHS\[([A-Za-z0-9_.()]+)\]',r'moName(\1)',h)
h=re.sub(r'DAYS_AR\[([A-Za-z0-9_.()]+)\]',r'dayName(\1)',h)

o1='["الأحد","الاثنين","الثلاثاء","الأربعاء","الخميس","الجمعة","السبت"].map(d=>'
assert h.count(o1)==1, ('o1',h.count(o1))
h=h.replace(o1,'DAYS_AR.map((d,i)=>')
o2="'+d+\"</div>\")"
assert h.count(o2)==1, ('o2',h.count(o2))
h=h.replace(o2,"'+dayName(i)+\"</div>\")")
o3='data-d="\'+i+\'">\'+d+"</button>"'
assert h.count(o3)==1, ('o3',h.count(o3))
h=h.replace(o3,'data-d="\'+i+\'">\'+dayName(i)+"</button>"')

pat=re.compile(r'el\.innerHTML="الصلاة القادمة.*?ث</b>";')
assert len(pat.findall(h))==1
h=pat.sub('el.innerHTML=tr("الصلاة القادمة: ")+"<b>"+prName(next)+"</b> "+tr("بعد ")+"<b>"+h+tr(" س ")+m+tr(" د ")+s+tr(" ث")+"</b>";',h)

pat=re.compile(r'body:"تبقى .*?prName\(n\)')
assert len(pat.findall(h))==1
h=pat.sub('body:tr("تبقى ")+S.notifyBefore+tr(" دقائق على صلاة ")+prName(n)',h)

assert h.count('toast("حان الآن وقت صلاة "+prName(prayerName))')==2
h=h.replace('toast("حان الآن وقت صلاة "+prName(prayerName))','toast(tr("حان الآن وقت صلاة ")+prName(prayerName))')
assert h.count('toast("الأذان — صلاة "+prName(prayerName))')==1
h=h.replace('toast("الأذان — صلاة "+prName(prayerName))','toast(tr("الأذان — صلاة ")+prName(prayerName))')

pat=re.compile(r"dv\.innerHTML='<b>مواقيت '\+cap\+' \(توقيت العاصمة\)</b>.*?</div>';")
assert len(pat.findall(h))==1
new983='dv.innerHTML=\'<b>\'+tr("مواقيت ")+cap+tr(" (توقيت العاصمة)")+\'</b><div class="wcG"><span>\'+tr("الفجر")+\'</span><b>\'+fmtT(t.fajr)+\'</b>\'+tr("الشروق")+\'</span><b>\'+fmtT(t.sunrise)+\'</b>\'+tr("الظهر")+\'</span><b>\'+fmtT(t.dhuhr)+\'</b>\'+tr("العصر")+\'</span><b>\'+fmtT(t.asr)+\'</b>\'+tr("المغرب")+\'</span><b>\'+fmtT(t.maghrib)+\'</b>\'+tr("العشاء")+\'</span><b>\'+fmtT(t.isha)+\'</b></div>\';'
h=pat.sub(lambda m:new983,h)

w1='const c=WCODE[w.current_weather.weathercode]||["—","🌡"];'
assert w1 in h
h=h.replace(w1,'const c=trW(w.current_weather.weathercode)||["—","🌡"];')

old='function toast(m){const t=$("toast");t.textContent=m;'
assert old in h
h=h.replace(old,'function toast(m){m=tr(m);const t=$("toast");t.textContent=m;')

old='new Intl.DateTimeFormat("ar",'
n_intl=h.count(old); assert n_intl>=2, n_intl
h=h.replace(old,'new Intl.DateTimeFormat(S.lang==="ar"?"ar":S.lang,')

wraps=[
 ('<h3>الإعدادات</h3>','<h3>\'+tr("الإعدادات")+\'</h3>'),
 ('<div class="t1">الوضع الليلي</div>','<div class="t1">\'+tr("الوضع الليلي")+\'</div>'),
 ('<div class="t1">نظام 12 ساعة</div>','<div class="t1">\'+tr("نظام 12 ساعة")+\'</div>'),
 ('<div class="t1">ساعة إلكترونية (رقمية)</div>','<div class="t1">\'+tr("ساعة إلكترونية (رقمية)")+\'</div>'),
 ('<label>لون التطبيق (يغيّر كل ألوان الواجهة)</label>','<label>\'+tr("لون التطبيق (يغيّر كل ألوان الواجهة)")+\'</label>'),
 ('<label>نمط الكتابة</label>','<label>\'+tr("نمط الكتابة")+\'</label>'),
 ('<div class="t1">الاهتزاز</div>','<div class="t1">\'+tr("الاهتزاز")+\'</div>'),
 ('<div class="t1">إشعارات التطبيق</div>','<div class="t1">\'+tr("إشعارات التطبيق")+\'</div>'),
 ('>بياناتك محفوظة على جهازك فقط ولا تُرسل لأي خادم.</p>','>\'+tr("بياناتك محفوظة على جهازك فقط ولا تُرسل لأي خادم.")+\'</p>'),
 ('>نسخة احتياطية (تنزيل)</button>','>\'+tr("نسخة احتياطية (تنزيل)")+\'</button>'),
 ('>استعادة نسخة<input','>\'+tr("استعادة نسخة")+\'<input'),
 ('>إعادة التطبيق للإعدادات الافتراضية</button>','>\'+tr("إعادة التطبيق للإعدادات الافتراضية")+\'</button>'),
 ('<label>أيام التكرار</label>','<label>\'+tr("أيام التكرار")+\'</label>'),
 ('>بدون اختيار: يكرر يومياً</p>','>\'+tr("بدون اختيار: يكرر يومياً")+\'</p>'),
]
for a,b in wraps:
    assert a in h, ('wrap',a[:40])
    h=h.replace(a,b,1)

langfield="'<div class=\"field\"><label>'+tr(\"لغة التطبيق\")+'</label><div style=\"display:flex;gap:10px;flex-wrap:wrap;margin-top:8px\">'+I18N_LANGS.map(l=>'<button class=\"btn small '+(S.lang===l[0]?\"gold\":\"ghost\")+'\" data-lang=\"'+l[0]+'\">'+l[1]+'</button>').join('')+'</div></div>'+'<div class=\"row\"><div class=\"t1\">'+tr(\"مستوى الصوت\")+'</div>"
old="'<div class=\"row\"><div class=\"t1\">مستوى الصوت</div>"
assert old in h
h=h.replace(old,langfield,1)

old='$("stFont").addEventListener("change",e=>{S.font=e.target.value;saveS();applyFont();});'
assert old in h
h=h.replace(old,old+'\n document.querySelectorAll("[data-lang]").forEach(b=>b.addEventListener("click",()=>{S.lang=b.dataset.lang;saveS();applyLang();closeSheet();settingsSheet();toast(tr("تم تغيير اللغة"));}));',1)

old='document.documentElement.dataset.theme=S.theme;applyColors();applyFont();'
assert old in h
h=h.replace(old,old+'applyLang();',1)

i18n_json="const I18N={fr:"+json.dumps(dict(zip(KEYS,FR)),ensure_ascii=False)+",en:"+json.dumps(dict(zip(KEYS,EN)),ensure_ascii=False)+",es:"+json.dumps(dict(zip(KEYS,ES)),ensure_ascii=False)+",tr:"+json.dumps(dict(zip(KEYS,TR)),ensure_ascii=False)+",ur:"+json.dumps(dict(zip(KEYS,UR)),ensure_ascii=False)+"};"

BLOCK=("/* ---------- I18N ---------- */\n"
 'const I18N_LANGS=[["ar","العربية"],["fr","Français"],["en","English"],["es","Español"],["tr","Türkçe"],["ur","اردو"]];\n'
 +i18n_json+"\n"
 'const I18N_MON='+json.dumps(MON,ensure_ascii=False)+';\n'
 'const I18N_DAY='+json.dumps(DAY,ensure_ascii=False)+';\n'
 'function tr(s){const L=I18N[S.lang];return(L&&L[s])||s;}\n'
 'function prName(k){return tr(PR_NAMES[k]);}\n'
 'function moName(m){return S.lang==="ar"?AR_MONTHS[m]:((I18N_MON[S.lang]||[])[m]||AR_MONTHS[m]);}\n'
 'function dayName(i){return S.lang==="ar"?DAYS_AR[i]:((I18N_DAY[S.lang]||[])[i]||DAYS_AR[i]);}\n'
 'function trW(c){const w=WCODE[c];return w?[tr(w[0]),w[1]]:w;}\n'
 'function applyLang(){\n'
 ' document.documentElement.lang=S.lang;\n'
 ' document.documentElement.dir=(S.lang==="ar"||S.lang==="ur")?"rtl":"ltr";\n'
 ' const L=I18N[S.lang]||{};const w=document.createTreeWalker(document.body,4);const seen=[];let n;\n'
 ' while(n=w.nextNode()){const p=n.parentElement;if(!p||p.closest("script,style,svg"))continue;const t=n.nodeValue.trim();if(t)seen.push([n,p,t]);}\n'
 ' seen.forEach(a=>{const nd=a[0],p=a[1],t=a[2];if(!p.dataset.i18a)p.dataset.i18a=t;const key=p.dataset.i18a,v=L[key];\n'
 '  if(v)nd.nodeValue=v;else if(S.lang==="ar"&&t!==key&&nd.nodeValue.trim()===t)nd.nodeValue=nd.nodeValue.replace(t,key);});\n'
 '}\n')

anchor='const DAYS_AR=["الأحد","الاثنين","الثلاثاء","الأربعاء","الخميس","الجمعة","السبت"];\n'
assert anchor in h
h=h.replace(anchor,anchor+BLOCK,1)

js=re.findall(r'<script>(.*?)</script>',h,flags=re.S)[0]
try:
    esprima.parseScript(js)
except Exception as e:
    ln=getattr(e,'lineNumber',0)
    lines=js.split('\n')
    print('PARSE ERROR line',ln)
    for i in range(max(0,ln-4),min(len(lines),ln+3)):
        print(i+1,repr(lines[i][:180]))
    raise SystemExit(1)
open('index.html','w',encoding='utf-8').write(h)
print('JS OK len',len(h),'prName',h.count('prName('),'dayName',h.count('dayName('),'moName',h.count('moName('),'trW',h.count('trW('),'intl',n_intl)
