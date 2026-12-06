import io,re
h=io.open('index.html',encoding='utf-8').read()
h2,n=re.subn(r'<button data-go="nasheed">.*?</button>\s*','',h,flags=re.S)
assert n==2,n
io.open('index.html','w',encoding='utf-8').write(h2)
print('removed',n,'nasheed buttons',len(h2))
