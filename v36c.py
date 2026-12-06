import io
h=io.open('index.html',encoding='utf-8').read()
old=' let sx=null;'
assert h.count(old)==1
new=' $("mTfsBtn").addEventListener("click",()=>{const b=$("mTfs");if(b.style.display==="none")tfsLoad();else b.style.display="none";});\n let sx=null;'
h=h.replace(old,new)
io.open('index.html','w',encoding='utf-8').write(h)
print('v36c OK',len(h))
