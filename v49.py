# -*- coding: utf-8 -*-
import io
h=io.open('index.html',encoding='utf-8').read()

ICO='<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><path d="M12 3v8"/><path d="M6.2 6.6a8 8 0 1 0 11.6 0"/></svg>'

css='.tgl{position:relative;display:inline-flex;flex:none;cursor:pointer}\n'
css+='.tgl input{position:absolute;inset:0;opacity:0;margin:0;cursor:pointer}\n'
css+='.tgl i{width:42px;height:42px;border-radius:12px;background:var(--line);color:#8aa398;display:flex;align-items:center;justify-content:center;transition:.2s}\n'
css+='.tgl input:checked + i{background:var(--emerald);color:#fff;box-shadow:0 0 0 3px rgba(46,230,168,.22)}\n'
css+='.tgl svg{pointer-events:none}\n'
anchor='.switch input:checked + span:before{transform:translateX(-21px)}'
assert h.count(anchor)==1
h=h.replace(anchor,anchor+'\n'+css)

def rep(old,new):
    global h
    assert h.count(old)==1, old
    h=h.replace(old,new)

rep('<label class="switch"><input type="checkbox" id="fajrAlarmOn"><span></span></label>',
    '<label class="tgl"><input type="checkbox" id="fajrAlarmOn"><i>'+ICO+'</i></label>')
rep('<label class="switch"><input type="checkbox" id="fajrGradual" checked><span></span></label>',
    '<label class="tgl"><input type="checkbox" id="fajrGradual" checked><i>'+ICO+'</i></label>')
rep('<label class="switch"><input type="checkbox" id="adhanOn" checked><span></span></label>',
    '<label class="tgl"><input type="checkbox" id="adhanOn" checked><i>'+ICO+'</i></label>')
old_lst='<label class="switch"><input type="checkbox" data-alarm-toggle="\'+a.id+\'" \'+(a.enabled?"checked":"")+\'><span></span></label>'
assert h.count(old_lst)==1, h.count(old_lst)
new_lst='<label class="tgl"><input type="checkbox" data-alarm-toggle="\'+a.id+\'" \'+(a.enabled?"checked":"")+\'><i>'+ICO+'</i></label>'
h=h.replace(old_lst,new_lst)

io.open('index.html','w',encoding='utf-8').write(h)
print('v49 OK',len(h))
