import io
h=io.open('index.html',encoding='utf-8').read()
old='const Q_AUDIO={hafs:[["مشاري العفاسي","https://server8.mp3quran.net/afs/"],["عبد الباسط","https://server7.mp3quran.net/basit/"],["ماهر المعيقلي","https://server12.mp3quran.net/maher/"]],warsh:'
assert h.count(old)==1
new='const Q_AUDIO={hafs:[["مشاري العفاسي","https://server8.mp3quran.net/afs/"],["عبد الباسط","https://server7.mp3quran.net/basit/"],["ماهر المعيقلي","https://server12.mp3quran.net/maher/"],["عبدالرحمن السديس","https://cdn.mp3quran.net/audio/abdulrahman-sudais/r1/"],["سعود الشريم","https://cdn.mp3quran.net/audio/saud-shuraim/r1/"],["ياسر الدوسري","https://cdn.mp3quran.net/audio/yasser-dosari/r1/"],["إدريس أبكر","https://cdn.mp3quran.net/audio/idrees-abkar/r1/"],["أحمد بن علي العجمي","https://cdn.mp3quran.net/audio/ahmad-ajmi/r1/"],["فارس عباد","https://cdn.mp3quran.net/audio/fares-abbad/r1/"],["محمود خليل الحصري","https://cdn.mp3quran.net/audio/mahmoud-husary/r1/"],["محمد صديق المنشاوي","https://cdn.mp3quran.net/audio/muhammad-minshawi/r1/"]],warsh:'
h=h.replace(old,new)
io.open('index.html','w',encoding='utf-8').write(h)
print('v37 OK',len(h))
