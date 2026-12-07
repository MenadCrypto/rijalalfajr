# -*- coding: utf-8 -*-
import io
h=io.open('index.html',encoding='utf-8').read()
old='<img src="mosque.png?v=2" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:.6;z-index:0" alt="">'
assert h.count(old)==1
new=old+'<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(3,20,14,.35) 0%,rgba(3,20,14,.55) 45%,rgba(3,20,14,.78) 100%);z-index:0"></div>'
h=h.replace(old,new)
o2='<div class="name" style="position:relative;z-index:1">'
assert h.count(o2)==1
h=h.replace(o2,'<div class="name" style="position:relative;z-index:1;text-shadow:0 2px 14px rgba(0,0,0,.95),0 1px 3px rgba(0,0,0,.9)">')
o3='<div class="slogan" style="position:relative;z-index:1">'
assert h.count(o3)==1
h=h.replace(o3,'<div class="slogan" style="position:relative;z-index:1;text-shadow:0 2px 12px rgba(0,0,0,.95),0 1px 3px rgba(0,0,0,.9)">')
io.open('index.html','w',encoding='utf-8').write(h)
print('v48 OK',len(h))
