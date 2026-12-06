import io,re
h=io.open('index.html',encoding='utf-8').read()

# 1) remove qibla tile from More grid
before=len(h)
h=re.sub(r'<button data-tool="qibla">.*?</button>','',h,count=1,flags=re.S)
assert len(h)<before,'tile removed'

# 2) remove dispatch line
b=len(h)
h=h.replace(' if(kind==="qibla"){qiblaSheet();return;}\n','')
assert len(h)<b,'dispatch removed'

# 3) remove qiblaSheet function
start=h.find('function qiblaSheet(){')
end=h.find('function hifzSheet(){',start)
assert start>0 and end>start
h=h[:start]+h[end:]

# 4) header: wrap title with back button
old='<h1 id="appTitle">رجال الفجر</h1>'
new=('<div style="display:flex;align-items:center;gap:10px">'
 '<button id="btnBack" title="رجوع" aria-label="رجوع" style="display:none;width:32px;height:32px;border:1px solid var(--line);border-radius:12px;background:var(--panel);padding:0;align-items:center;justify-content:center;color:var(--emerald)">'
 '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M9 5l7 7-7 7"/></svg>'
 '</button>'+old+'</div>')
assert old in h
h=h.replace(old,new,1)

# dark theme color for back button
h=h.replace('html[data-theme="dark"] header.top h1{color:var(--gold2)}',
 'html[data-theme="dark"] header.top h1{color:var(--gold2)}\nhtml[data-theme="dark"] #btnBack{color:var(--gold2)}',1)

# 5) go() with history stack + goBack
oldgo='''function go(name){document.querySelectorAll(".screen").forEach(s=>s.classList.remove("active"));
 $("screen-"+name).classList.add("active");
 document.querySelectorAll("#nav button").forEach(b=>b.classList.toggle("active",b.dataset.go===name));
 window.scrollTo(0,0);}'''
newgo='''let goStack=[];
function go(name){const cur=document.querySelector(".screen.active");const curName=cur?cur.id.replace("screen-",""):null;
 document.querySelectorAll(".screen").forEach(s=>s.classList.remove("active"));
 $("screen-"+name).classList.add("active");
 document.querySelectorAll("#nav button").forEach(b=>b.classList.toggle("active",b.dataset.go===name));
 if(curName&&curName!==name)goStack.push(curName);
 const bb=$("btnBack");if(bb)bb.style.display=goStack.length?"flex":"none";
 window.scrollTo(0,0);}
function goBack(){const p=goStack.pop();go(p||"home");}
$("btnBack").addEventListener("click",goBack);'''
assert oldgo in h
h=h.replace(oldgo,newgo,1)

io.open('index.html','w',encoding='utf-8').write(h)
print('v30 patched OK',len(h))
