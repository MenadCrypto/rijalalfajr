# -*- coding: utf-8 -*-
import io
h=io.open('index.html',encoding='utf-8').read()
old=u'جهازك لا يرسل بيانات البوصلة هنا — أدر القرص بإصبعك حتى تصل الكعبة إلى السهم، أو افتح التطبيق في متصفح كروم'
new=u'جهازك لا يرسل بيانات البوصلة في هذا المتصفح — افتح التطبيق في كروم مباشرة (وليس من فيسبوك أو واتساب)، أو أدر القرص بإصبعك'
assert h.count(old)==6, h.count(old)
h=h.replace(old,new)
old2='},4500);'
assert h.count(old2)==1
h=h.replace(old2,'},3500);')
pairs={
 'fr':u"Votre appareil n'envoie pas de boussole ici — tournez le cadran avec le doigt, ou ouvrez l'app dans Chrome",
 'en':u"No compass data here — rotate the dial with your finger until the Kaaba reaches the arrow, or open the app in Chrome",
 'es':u"Sin datos de brújula aquí — gira el dial con el dedo, o abre la app en Chrome",
 'tr':u"Pusula verisi yok — kadranı parmağınla döndür veya uygulamayı Chrome'de aç",
 'ur':u"قطب نمے کا ڈیٹا نہیں — انگلی سے گھمائیں یا ایپ Chrome میں کھولیں"}
repl={
 'fr':u"Votre appareil n'envoie pas de boussole dans ce navigateur — ouvrez l'app directement dans Chrome (pas depuis Facebook ou WhatsApp), ou tournez le cadran avec le doigt",
 'en':u"Your device sends no compass data in this browser — open the app directly in Chrome (not from Facebook or WhatsApp), or rotate the dial with your finger",
 'es':u"Tu dispositivo no envía datos de brújula en este navegador — abre la app directamente en Chrome (no desde Facebook o WhatsApp), o gira el dial con el dedo",
 'tr':u"Cihazın bu tarayıcıda pusula verisi göndermiyor — uygulamayı doğrudan Chrome'de aç (Facebook veya WhatsApp'tan değil), veya kadranı parmağınla döndür",
 'ur':u"آپ کا آلہ اس براؤزر میں قطب نمے کا ڈیٹا نہیں بھیج رہا — ایپ براہ راست Chrome میں کھولیں، یا انگلی سے گھمائیں"}
for lang in pairs:
    oldk=u'"جهازك لا يرسل بيانات البوصلة هنا — أدر القرص بإصبعك حتى تصل الكعبة إلى السهم، أو افتح التطبيق في متصفح كروم": "%s"'%pairs[lang]
    newk=u'"جهازك لا يرسل بيانات البوصلة في هذا المتصفح — افتح التطبيق في كروم مباشرة (وليس من فيسبوك أو واتساب)، أو أدر القرص بإصبعك": "%s"'%repl[lang]
    if oldk in h:
        h=h.replace(oldk,newk); print(lang,'updated')
    else:
        print(lang,'NOT FOUND')
io.open('index.html','w',encoding='utf-8').write(h)
print('v41 OK',len(h))
