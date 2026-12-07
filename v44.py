# -*- coding: utf-8 -*-
import io, re
h=io.open('index.html',encoding='utf-8').read()

pat=re.compile(r'<button data-tool="qibla">.*?</button>')
assert len(pat.findall(h))==2
h=pat.sub('',h)

old=' if(kind==="qibla"){qiblaSheet();return;}\n'
assert h.count(old)==1
h=h.replace(old,'')

h=re.sub(r'"[^"]*القبلة[^"]*":\s*"[^"]*",?\s*','',h)

lines=h.split('\n')
out=[];removed=0
for ln in lines:
    s=ln.strip()
    if s.startswith('Object.assign(I18N.') and ('اتجاه القبلة' in s or 'سمت القبلة' in s or 'إيقاف البوصلة' in s):
        removed+=1
        continue
    out.append(ln)
h='\n'.join(out)

i=h.index('const KAABA={lat:21.4224779')
j=h.index('document.querySelectorAll("[data-tool]")')
assert h.count('document.querySelectorAll("[data-tool]")')==1
h=h[:i]+h[j:]

for bad in ['qiblaSheet','qiblaAngle','data-tool="qibla"','qbQA','KAABA','haversine','القبلة']:
    assert bad not in h, bad
io.open('index.html','w',encoding='utf-8').write(h)
print('v44 OK',len(h),'i18n blocks removed',removed)
