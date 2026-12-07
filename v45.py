# -*- coding: utf-8 -*-
import io
h=io.open('index.html',encoding='utf-8').read()
old='for(let i=0;i<12;i++){const a=rad(i*30-90);ctx.beginPath();ctx.moveTo(cx+Math.cos(a)*(r-10),cy+Math.sin(a)*(r-10));ctx.lineTo(cx+Math.cos(a)*(r-2),cy+Math.sin(a)*(r-2));ctx.strokeStyle=i%3===0?"var(--gold)":"#9db3a8";ctx.lineWidth=i%3===0?4:2;ctx.stroke();}'
assert h.count(old)==1
new=old+'\n ctx.textAlign="center";ctx.textBaseline="middle";ctx.font="bold 21px Cairo, sans-serif";const emn=getComputedStyle(document.documentElement).getPropertyValue("--emerald").trim()||"#0b3d2e";ctx.fillStyle=emn;for(let n=1;n<=12;n++){const a=rad(n*30-90);ctx.fillText(String(n),cx+Math.cos(a)*(r-24),cy+Math.sin(a)*(r-24)+2);}'
h=h.replace(old,new)
io.open('index.html','w',encoding='utf-8').write(h)
print('v45 OK',len(h))
