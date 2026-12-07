# -*- coding: utf-8 -*-
import io
h=io.open('index.html',encoding='utf-8').read()
marker='function booksSheet(){'
i=h.index('const BOOKS=[')
j=h.index(marker)
new=u'''const BOOKS=[
 {c:"العقيدة",items:[
  ["شرح الثلاثة الأصول — ابن باز","https://d1.islamhouse.com/data/ar/ih_books/single_01/ar_Shr7_thlatht_alasul_ibnbaz.pdf"],
  ["شرح القواعد الأربع والأصول الثلاثة ونواقض الإسلام — البراك","https://d1.islamhouse.com/data/ar/ih_books/single9/ar-the-three-princible.pdf"],
  ["كتاب التوحيد — محمد بن عبد الوهاب","https://d1.islamhouse.com/data/ar/ih_books/single_01/ar_The_Book_of_Tawheed.pdf"],
  ["كشف الشبهات — محمد بن عبد الوهاب","https://d1.islamhouse.com/data/ar/ih_books/single_01/ar_Kashf_Alshubuhat.pdf"]]},
 {c:"الحديث",items:[
  ["الأربعون النووية","https://d1.islamhouse.com/data/ar/ih_books/parts/Forty_Nawawi_Hadith/ar_Forty_Nawawi_Hadith_Dar_Alsalam.pdf"],
  ["متن الأربعين مع زيادات ابن رجب","https://islam.gov.qa/cdn/projects/muhadeth/material/nawawi40.pdf"],
  ["رياض الصالحين — النووي","https://archive.org/download/rsnawwy/rs.pdf"]]},
 {c:"الفقه",items:[
  ["فقه السنة — السيد سابق","https://d1.islamhouse.com/data/ar/ih_books/single_010/ar_Fiqh_AlSunnah.pdf"]]},
 {c:"التفسير",items:[
  ["التفسير الميسر — مجمع الملك فهد","https://www.muslim-library.com/books/ar_altafsier_almoiasar.pdf"]]},
 {c:"الأذكار",items:[
  ["حصن المسلم","https://d1.islamhouse.com/data/ar/ih_books/single_01/ar_Hisn_Almuslim1436.pdf"]]},
 {c:"السيرة النبوية",items:[
  ["الرحيق المختوم — المباركفوري","https://archive.org/download/sealed_nectar/sealed_nectar.pdf"]]}
];
'''
h=h[:i]+new+h[j:]
io.open('index.html','w',encoding='utf-8').write(h)
print('v51 OK',len(h))
