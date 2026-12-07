# -*- coding: utf-8 -*-
import io
h=io.open('index.html',encoding='utf-8').read()

old='function qbFetch(lat,lng){try{fetch("https://api.aladhan.com/v1/qibla/"+lat+"/"+lng).then(r=>r.json()).then(j=>{if(j&&j.data&&typeof j.data.direction==="number"){qbQA=j.data.direction;qbApply();}}).catch(()=>{});}catch(err){}}\n'
assert h.count(old)==1
h=h.replace(old,'')

old3=' qbFetch(l.lat,l.lng);\n'
assert h.count(old3)==1
h=h.replace(old3,'')

old4='const kk=$("qbKaaba");if(kk)kk.setAttribute("transform","rotate("+qbQA+" 130 130)");'
assert h.count(old4)==1
h=h.replace(old4,'')

assert 'aladhan' not in h
io.open('index.html','w',encoding='utf-8').write(h)
print('v43 OK',len(h))
