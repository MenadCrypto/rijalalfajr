# -*- coding: utf-8 -*-
import io
h=io.open('index.html',encoding='utf-8').read()
start=h.index('function booksSheet(){')
end=h.index('function libNash(){')
new=u'''function booksSheet(){
 let html=libBack()+'<div class="lhead">كتب إسلامية مجانية</div>';
 let bi=0;
 BOOKS.forEach(g=>{html+=libHead(g.c)+g.items.map(x=>{const id=bi++;return '<div class="lrow"><div class="t1">'+x[0]+'<span class="t2 muted" style="display:block;margin-top:2px">PDF · مجاني</span></div><button class="bread" data-bread="'+id+'">قراءة</button><button class="bdl" data-bdl="'+id+'">تحميل</button></div>';}).join('');});
 html+='<p class="muted" style="font-size:.85rem;margin-top:8px">كتب مجانية من مصادر موثوقة (إسلام هاوس، أرشيف الإنترنت، وزارة الأوقاف القطرية).</p>';
 $("libBody").innerHTML=html;
 const flat=[];BOOKS.forEach(g=>g.items.forEach(x=>flat.push(x)));
 document.querySelectorAll("[data-bread]").forEach(b=>b.addEventListener("click",()=>{const u=flat[+b.dataset.bread][1];window.open(u,"_blank","noopener");}));
 document.querySelectorAll("[data-bdl]").forEach(b=>b.addEventListener("click",()=>{const it=flat[+b.dataset.bdl];fetch(it[1]).then(r=>r.blob()).then(bl=>{const nm=(it[0].split("—")[0]||"kitab").trim().replace(/\\s+/g,"_")+".pdf";const a=document.createElement("a");a.href=URL.createObjectURL(bl);a.download=nm;document.body.appendChild(a);a.click();a.remove();}).catch(()=>window.open(it[1],"_blank","noopener"));}));
}
'''
h=h[:start]+new+h[end:]
anchor='.lrow .bopen{background:var(--gd);color:#111;border-radius:10px;padding:8px 14px;font-weight:900;font-size:.95rem;white-space:nowrap}'
assert h.count(anchor)==1
h=h.replace(anchor,anchor+'\n'
 '.lrow .bread{background:var(--gd);color:#111;border:0;border-radius:10px;padding:8px 12px;font-weight:900;font-size:.95rem;min-height:40px;cursor:pointer}\n'
 '.lrow .bdl{background:transparent;border:1.5px solid var(--gd);color:var(--emerald);border-radius:10px;padding:8px 12px;font-weight:900;font-size:.95rem;min-height:40px;cursor:pointer}')
io.open('index.html','w',encoding='utf-8').write(h)
print('v53 OK',len(h))
