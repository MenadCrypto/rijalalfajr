import io
h=io.open('index.html',encoding='utf-8').read()
old='''function go(name){const cur=document.querySelector(".screen.active");const curName=cur?cur.id.replace("screen-",""):null;
 document.querySelectorAll(".screen").forEach(s=>s.classList.remove("active"));
 $("screen-"+name).classList.add("active");
 document.querySelectorAll("#nav button").forEach(b=>b.classList.toggle("active",b.dataset.go===name));
 if(curName&&curName!==name)goStack.push(curName);'''
new='''function go(name,fromBack){const cur=document.querySelector(".screen.active");const curName=cur?cur.id.replace("screen-",""):null;
 document.querySelectorAll(".screen").forEach(s=>s.classList.remove("active"));
 $("screen-"+name).classList.add("active");
 document.querySelectorAll("#nav button").forEach(b=>b.classList.toggle("active",b.dataset.go===name));
 if(!fromBack&&curName&&curName!==name)goStack.push(curName);'''
assert old in h
h=h.replace(old,new,1)
old2='function goBack(){const p=goStack.pop();go(p||"home");}'
new2='function goBack(){const p=goStack.pop();go(p||"home",true);}'
assert old2 in h
h=h.replace(old2,new2,1)
io.open('index.html','w',encoding='utf-8').write(h)
print('fixed',len(h))
