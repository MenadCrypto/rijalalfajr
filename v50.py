# -*- coding: utf-8 -*-
import io
h=io.open('index.html',encoding='utf-8').read()

def rep(old,new):
    global h
    assert h.count(old)==1,(old[:60],h.count(old))
    h=h.replace(old,new)

# 1) CSS
rep('.lrow .t1{flex:1;font-weight:700;font-size:1rem}',
    '.lrow .t1{flex:1;font-weight:700;font-size:1rem}\n'
    '.lrow .bopen{background:var(--gd);color:#111;border-radius:10px;padding:8px 14px;font-weight:900;font-size:.95rem;white-space:nowrap}\n'
    'a.lrow{text-decoration:none;color:inherit}')

# 2) BOOKS data + booksSheet before libNash
BOOKS_JS=u'''const BOOKS=[
 {c:"العقيدة",items:[
  ["شرح الثلاثة الأصول — ابن باز","https://d1.islamhouse.com/data/ar/ih_books/single_01/ar_Shr7_thlatht_alasul_ibnbaz.pdf"],
  ["شرح القواعد الأربع والأصول الثلاثة ونواقض الإسلام — البراك","https://d1.islamhouse.com/data/ar/ih_books/single9/ar-the-three-princible.pdf"]]},
 {c:"الحديث",items:[
  ["الأربعون النووية","https://d1.islamhouse.com/data/ar/ih_books/parts/Forty_Nawawi_Hadith/ar_Forty_Nawawi_Hadith_Dar_Alsalam.pdf"],
  ["متن الأربعين مع زيادات ابن رجب","https://islam.gov.qa/cdn/projects/muhadeth/material/nawawi40.pdf"],
  ["رياض الصالحين — النووي","https://archive.org/download/rsnawwy/rs.pdf"]]},
 {c:"الأذكار",items:[
  ["حصن المسلم","https://d1.islamhouse.com/data/ar/ih_books/single_01/ar_Hisn_Almuslim1436.pdf"]]},
 {c:"السيرة النبوية",items:[
  ["الرحيق المختوم — المباركفوري","https://archive.org/download/sealed_nectar/sealed_nectar.pdf"]]}
];
function booksSheet(){
 let html=libBack()+'<div class="lhead">كتب إسلامية مجانية</div>';
 BOOKS.forEach(g=>{html+=libHead(g.c)+g.items.map(x=>'<a class="lrow" href="'+x[1]+'" target="_blank" rel="noopener"><div class="t1">'+x[0]+'<span class="t2 muted" style="display:block;margin-top:2px">PDF · مجاني</span></div><span class="bopen">فتح</span></a>').join('');});
 html+='<p class="muted" style="font-size:.85rem;margin-top:8px">كتب مجانية من مصادر موثوقة (إسلام هاوس، أرشيف الإنترنت، وزارة الأوقاف القطرية) — تفتح في المتصفح ويمكن تحميلها.</p>';
 $("libBody").innerHTML=html;
}
function libNash(){'''
rep(u'function libNash(){',BOOKS_JS)

# 3) library grid tile + handler
rep(u'ركن الأطفال</button></div>',
    u'ركن الأطفال</button><button class="libbtn" data-lb="books"><svg viewBox="0 0 24 24" fill="none" stroke-width="2"><path d="M4 19.5A2.5 2.5 0 016.5 17H20V2H6.5A2.5 2.5 0 004 4.5v15z"/><path d="M20 17v5H6.5a2.5 2.5 0 01-2.5-2.5"/></svg>الكتب</button></div>')
rep(u'if(k==="kids")return libKids();',
    u'if(k==="kids")return libKids();\n  if(k==="books")return booksSheet();')

# 4) More grid tile
rep(u'<button data-tool="library"><svg viewBox="0 0 24 24" fill="none" stroke-width="2"><path d="M4 4h6v16H4zM14 4h6v16h-6z"/><path d="M7 8h.01M17 8h.01"/></svg>المكتبة</button>',
    u'<button data-tool="library"><svg viewBox="0 0 24 24" fill="none" stroke-width="2"><path d="M4 4h6v16H4zM14 4h6v16h-6z"/><path d="M7 8h.01M17 8h.01"/></svg>المكتبة</button><button data-tool="books"><svg viewBox="0 0 24 24" fill="none" stroke-width="2"><path d="M4 19.5A2.5 2.5 0 016.5 17H20V2H6.5A2.5 2.5 0 004 4.5v15z"/><path d="M20 17v5H6.5a2.5 2.5 0 01-2.5-2.5"/></svg>الكتب</button>')

# 5) dispatcher
rep(u'if(kind==="library"){librarySheet();return;}',
    u'if(kind==="library"){librarySheet();return;}\n if(kind==="books"){booksSheet();return;}')

io.open('index.html','w',encoding='utf-8').write(h)
print('v50 OK',len(h))
