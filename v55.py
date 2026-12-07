# -*- coding: utf-8 -*-
import io
h=io.open('index.html',encoding='utf-8').read()
def rep(old,new):
    global h
    assert h.count(old)==1,(old[:50],h.count(old))
    h=h.replace(old,new)

# CSS
rep('a.lrow{text-decoration:none;color:inherit}',
 '''a.lrow{text-decoration:none;color:inherit}
#pdfRdr{display:none;position:fixed;inset:0;z-index:400;background:#0b1512;flex-direction:column}
#pdfRdr .pdfhdr{display:flex;align-items:center;gap:10px;padding:10px 12px;background:var(--gd);color:#111}
#pdfRdr .pdfhdr button,#pdfRdr .pdfhdr a{background:#111;color:#fff;border:0;border-radius:10px;padding:8px 14px;font-weight:900;font-size:.95rem;text-decoration:none;cursor:pointer;white-space:nowrap}
#pdfTitle{flex:1;overflow:hidden;white-space:nowrap;text-overflow:ellipsis;font-weight:900}
#pdfRdr iframe{flex:1;width:100%;border:0;background:#fff}''')

# overlay HTML before script
rep('<script>\n',
 '''<div id="pdfRdr"><div class="pdfhdr"><button id="pdfBack">رجوع</button><div id="pdfTitle"></div><a id="pdfExt" href="#" target="_blank" rel="noopener">فتح خارجياً</a></div><iframe id="pdfFrame"></iframe></div>
<script>
''')

# revert read anchor to button
rep(u'<a class="bread" href="\'+x[1]+\'" target="_blank" rel="noopener">قراءة</a>',
    u'<button class="bread" data-bread="\'+id+\'">قراءة</button>')

# add read handler after download handler line
bdl=u'document.querySelectorAll("[data-bdl]").forEach(b=>b.addEventListener("click",()=>{const it=flat[+b.dataset.bdl];fetch(it[1]).then(r=>r.blob()).then(bl=>{const nm=(it[0].split("—")[0]||"kitab").trim().replace(/\\s+/g,"_")+".pdf";const a=document.createElement("a");a.href=URL.createObjectURL(bl);a.download=nm;document.body.appendChild(a);a.click();a.remove();}).catch(()=>window.open(it[1],"_blank","noopener"));}));'
rep(bdl,bdl+'\n document.querySelectorAll("[data-bread]").forEach(b=>b.addEventListener("click",()=>{const it=flat[+b.dataset.bread];pdfOpen(it[0],it[1]);}));')

# pdf reader functions before libNash
rep(u'function libNash(){',
 u'''function pdfOpen(t,u){$("pdfTitle").textContent=t;$("pdfExt").href=u;$("pdfFrame").src="https://docs.google.com/viewer?url="+encodeURIComponent(u)+"&embedded=true";$("pdfRdr").style.display="flex";}
function pdfClose(){$("pdfRdr").style.display="none";$("pdfFrame").src="";}
$("pdfBack").addEventListener("click",pdfClose);
function libNash(){''')

io.open('index.html','w',encoding='utf-8').write(h)
print('v55 OK',len(h))
