# -*- coding: utf-8 -*-
import io
h=io.open('index.html',encoding='utf-8').read()
old='  <img src="icon-192.png?v=7" width="124" height="124" style="border-radius:26px;box-shadow:0 6px 24px rgba(0,0,0,.45)" alt="">'
assert h.count(old)==1
new='  <img src="mosque.png?v=1" width="164" height="230" style="border-radius:22px;opacity:.6;box-shadow:0 6px 24px rgba(0,0,0,.45)" alt="">'
h=h.replace(old,new)
io.open('index.html','w',encoding='utf-8').write(h)
print('splash OK',len(h))

s=io.open('sw.js',encoding='utf-8').read()
o1='"./icon-512.png","./quran-hafs.js"'
assert s.count(o1)==1
s=s.replace(o1,'"./icon-512.png","./mosque.png","./quran-hafs.js"')
assert 'raf-v48' in s
s=s.replace('raf-v48','raf-v49')
io.open('sw.js','w',encoding='utf-8').write(s)
print('sw OK')
