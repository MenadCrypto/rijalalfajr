# -*- coding: utf-8 -*-
import io
h=io.open('index.html',encoding='utf-8').read()
old='  <img src="mosque.png?v=1" width="164" height="230" style="border-radius:22px;opacity:.6;box-shadow:0 6px 24px rgba(0,0,0,.45)" alt="">'
assert h.count(old)==1
new='  <img src="mosque.png?v=2" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:.6;z-index:0" alt="">'
h=h.replace(old,new)
old2='<div class="name">'
assert h.count(old2)==1
h=h.replace(old2,'<div class="name" style="position:relative;z-index:1">')
old3='<div class="slogan">'
assert h.count(old3)==1
h=h.replace(old3,'<div class="slogan" style="position:relative;z-index:1">')
io.open('index.html','w',encoding='utf-8').write(h)
print('v47 OK',len(h))
