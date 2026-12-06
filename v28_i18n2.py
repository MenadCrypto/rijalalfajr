import io,json
h=io.open('index.html',encoding='utf-8').read()
assert 'data-tool="salatTrack"' in h
TR={
 'fr':{'متتبع الصلوات':'Suivi des prières','بوصلة القبلة':'Boussole de Qibla','سلسلة':'Série','يوم':'jour','أيام':'jours','آخر 7 أيام':'Les 7 derniers jours','تحديد موقعي':'Déterminer ma position','اتجاه القبلة':'Direction de la Qibla','المسافة إلى مكة':'Distance vers La Mecque','كلم':'km','يجب السماح بالموقع':"L'autorisation de localisation est requise",'اجعل أعلى الهاتف نحو الشمال':'Le haut du téléphone vers le nord','سجّل أداء كل صلاة في وقتها':'Notez chaque prière accomplie à son heure'},
 'en':{'متتبع الصلوات':'Prayer tracker','بوصلة القبلة':'Qibla compass','سلسلة':'Streak','يوم':'day','أيام':'days','آخر 7 أيام':'Last 7 days','تحديد موقعي':'Locate me','اتجاه القبلة':'Qibla direction','المسافة إلى مكة':'Distance to Mecca','كلم':'km','يجب السماح بالموقع':'Location permission is needed','اجعل أعلى الهاتف نحو الشمال':'Point the top of your phone north','سجّل أداء كل صلاة في وقتها':'Mark each prayer you perform on time'},
 'es':{'متتبع الصلوات':'Seguimiento de oraciones','بوصلة القبلة':'Brújula de la qibla','سلسلة':'Racha','يوم':'día','أيام':'días','آخر 7 أيام':'Los últimos 7 días','تحديد موقعي':'Determinar mi ubicación','اتجاه القبلة':'Dirección de la qibla','المسافة إلى مكة':'Distancia a La Meca','كلم':'km','يجب السماح بالموقع':'Se necesita permiso de ubicación','اجعل أعلى الهاتف نحو الشمال':'Apunta la parte superior del teléfono al norte','سجّل أداء كل صلاة في وقتها':'Marca cada oración que realices a tiempo'},
 'tr':{'متتبع الصلوات':'Namaz takibi','بوصلة القبلة':'Kıble pusulası','سلسلة':'Seri','يوم':'gün','أيام':'gün','آخر 7 أيام':'Son 7 gün','تحديد موقعي':'Konumumu bul','اتجاه القبلة':'Kıble yönü','المسافة إلى مكة':"Mekke'ye mesafe",'كلم':'km','يجب السماح بالموقع':'Konum izni gerekli','اجعل أعلى الهاتف نحو الشمال':'Telefonun üstünü kuzeye doğrult','سجّل أداء كل صلاة في وقتها':'Her namazı vaktinde kılınca işaretle'},
 'ur':{'متتبع الصلوات':'نماز کا ریکارڈ','بوصلة القبلة':'قبلہ کمپاس','سلسلة':'مسلسل','يوم':'دن','أيام':'دن','آخر 7 أيام':'پچھلے 7 دن','تحديد موقعي':'مقام معلوم کریں','اتجاه القبلة':'قبلہ کی سمت','المسافة إلى مكة':'مکہ کا فاصلہ','كلم':'کلومیٹر','يجب السماح بالموقع':'مقام کی اجازت ضروری ہے','اجعل أعلى الهاتف نحو الشمال':'فون کا اوپری حصہ شمال کی طرف رکھیں','سجّل أداء كل صلاة في وقتها':'ہر نماز اپنے وقت پر ادا کریں تو نشان لگائیں'}
}
def add_keys(h, lang, pairs):
    r0=h.find('const I18N={')
    start=h.find(lang+':{', r0)
    assert start>0, lang
    i=h.find('{', start)  # opening brace of the lang object
    depth=1; j=i+1; instr=False; esc=False
    while j<len(h) and depth>0:
        c=h[j]
        if instr:
            if esc: esc=False
            elif c=='\\': esc=True
            elif c=='"': instr=False
        else:
            if c=='"': instr=True
            elif c=='{': depth+=1
            elif c=='}': depth-=1
        j+=1
    end=j-1  # position of closing '}'
    block=h[start:end]
    assert block.rstrip().endswith('"'), (lang, block[-60:])
    addstr=','.join(json.dumps(k,ensure_ascii=False)+': '+json.dumps(v,ensure_ascii=False) for k,v in pairs.items())
    block2=block.rstrip()+','+addstr
    return h[:start]+block2+h[end:]
for lang,pairs in TR.items():
    h=add_keys(h,lang,pairs)
io.open('index.html','w',encoding='utf-8').write(h)
print('i18n patched OK', len(h))
