import io
h=io.open('index.html',encoding='utf-8').read()
qbtn='<button data-tool="qibla"><svg viewBox="0 0 24 24" fill="none" stroke-width="2"><circle cx="12" cy="12" r="9"/><path d="M15.5 8.5l-2.2 5-5 2.2 2.2-5z"/></svg><span>القبلة</span></button>'
assert h.count(qbtn)==1
h=h.replace(qbtn,'')
sal='<button data-go="prayer"><svg viewBox="0 0 24 24" fill="none" stroke-width="2"><path d="M12 3c3 2 4 4 4 6H8c0-2 1-4 4-6zM6 21v-8h12v8M3 21h18"/></svg><span>الصلاة</span></button>'
assert h.count(sal)==2
i=h.find(sal)  # first occurrence = home quick row
h=h[:i+len(sal)]+qbtn+h[i+len(sal):]
io.open('index.html','w',encoding='utf-8').write(h)
print('v38b OK',len(h))
