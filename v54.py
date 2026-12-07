# -*- coding: utf-8 -*-
import io
h=io.open('index.html',encoding='utf-8').read()
old=u'<div class="t1">\'+'+'x[0]+'+u'<span class="t2 muted" style="display:block;margin-top:2px">PDF · مجاني</span></div><button class="bread" data-bread="\'+'+'id+'+u'">قراءة</button><button class="bdl" data-bdl="\'+'+'id+'+u'">تحميل</button></div>'
# rebuild row template exactly as in file
old=u'<div class="lrow"><div class="t1">\'+x[0]+\'<span class="t2 muted" style="display:block;margin-top:2px">PDF · مجاني</span></div><button class="bread" data-bread="\'+id+\'">قراءة</button><button class="bdl" data-bdl="\'+id+\'">تحميل</button></div>'
assert h.count(old)==1, h.count(old)
new=u'<div class="lrow"><div class="t1">\'+x[0]+\'<span class="t2 muted" style="display:block;margin-top:2px">PDF · مجاني</span></div><a class="bread" href="\'+x[1]+\'" target="_blank" rel="noopener">قراءة</a><button class="bdl" data-bdl="\'+id+\'">تحميل</button></div>'
h=h.replace(old,new)
old2=u''' document.querySelectorAll("[data-bread]").forEach(b=>b.addEventListener("click",()=>{const u=flat[+b.dataset.bread][1];window.open(u,"_blank","noopener");}));
'''
assert h.count(old2)==1, h.count(old2)
h=h.replace(old2,'')
oldcss='.lrow .bread{background:var(--gd);color:#111;border:0;border-radius:10px;padding:8px 12px;font-weight:900;font-size:.95rem;min-height:40px;cursor:pointer}'
assert h.count(oldcss)==1
h=h.replace(oldcss,'.lrow .bread{background:var(--gd);color:#111;border:0;border-radius:10px;padding:8px 12px;font-weight:900;font-size:.95rem;min-height:40px;cursor:pointer;display:inline-flex;align-items:center;text-decoration:none}')
io.open('index.html','w',encoding='utf-8').write(h)
print('v54 OK',len(h))
