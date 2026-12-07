# -*- coding: utf-8 -*-
import io
h=io.open('index.html',encoding='utf-8').read()

k_old='<g transform="rotate(\'+qbQA+\' 130 130)">'
assert h.count(k_old)==1, h.count(k_old)
h=h.replace(k_old,'<g id="qbKaaba" transform="rotate(\'+qbQA+\' 130 130)">')

old2='function qbStop(){'
assert h.count(old2)==1
qbfetch='function qbFetch(lat,lng){try{fetch("https://api.aladhan.com/v1/qibla/"+lat+"/"+lng).then(r=>r.json()).then(j=>{if(j&&j.data&&typeof j.data.direction==="number"){qbQA=j.data.direction;qbApply();}}).catch(()=>{});}catch(err){}}\n'
h=h.replace(old2,qbfetch+old2)

old3=' qbApply();\n (async()=>{'
assert h.count(old3)==1
h=h.replace(old3,' qbFetch(l.lat,l.lng);\n qbApply();\n (async()=>{')

old4='const rose=$("qbRose");if(rose)rose.setAttribute("transform","rotate("+(-h)+" 130 130)");'
assert h.count(old4)==1
h=h.replace(old4,old4+'const kk=$("qbKaaba");if(kk)kk.setAttribute("transform","rotate("+qbQA+" 130 130)");')
io.open('index.html','w',encoding='utf-8').write(h)
print('v42 OK',len(h))
