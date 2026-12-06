import io
h=io.open('index.html',encoding='utf-8').read()
anchor='<button data-go="calendar"><svg viewBox="0 0 24 24" fill="none" stroke-width="2"><rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4m8-4v4"/></svg><span>التقويم</span></button>'
i=h.find(anchor); assert i!=-1 and i<20000, i
btn='<button data-tool="quran"><svg viewBox="0 0 24 24" fill="none" stroke-width="2"><path d="M4 19.5A2.5 2.5 0 016.5 17H20V3H6.5A2.5 2.5 0 004 5.5v14z"/><path d="M4 19.5A2.5 2.5 0 006.5 22H20v-5"/></svg><span>القرآن</span></button>'
h=h[:i+len(anchor)]+'\n      '+btn+h[i+len(anchor):]
io.open('index.html','w',encoding='utf-8').write(h)
print('v34 patched OK',len(h))
