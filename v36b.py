import io
h=io.open('index.html',encoding='utf-8').read()
old='const su=$("tshS");const syncRange=()=>{const len=((S.quranR==="warsh"&&window.QWARSH)?QWARSH:QHAFS)[+su.value].length;$("tshT").max=len;$("tshF").max=len;if(+$("tshT").value>len)$("tshT").value=Math.min(5,len);};\n su.addEventListener("change",syncRange);syncRange();\n $("tshGo").addEventListener("click",tshStart);\n $("tshStop").addEventListener("click",tshStop);'
assert h.count(old)==1
new='const su=$("tshS");let tshD=null;const syncRange=()=>{tshD=(S.quranR==="warsh"&&window.QWARSH)?window.QWARSH:window.QHAFS;if(!tshD)return;const len=tshD[+su.value].length;$("tshT").max=len;$("tshF").max=len;if(+$("tshT").value>len)$("tshT").value=Math.min(5,len);};\n su.addEventListener("change",syncRange);\n loadQuran(S.quranR,syncRange);\n $("tshGo").addEventListener("click",tshStart);\n $("tshStop").addEventListener("click",tshStop);'
h=h.replace(old,new)
old2='const D=(S.quranR==="warsh"&&window.QWARSH)?QWARSH:QHAFS;\n let exp=[];'
assert h.count(old2)==1
h=h.replace(old2,'const D=(S.quranR==="warsh"&&window.QWARSH)?window.QWARSH:window.QHAFS;if(!D)return;\n let exp=[];')
io.open('index.html','w',encoding='utf-8').write(h)
print('v36b OK',len(h))
