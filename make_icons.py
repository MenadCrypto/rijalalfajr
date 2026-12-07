from PIL import Image
im=Image.open('mosque_src.png').convert('RGB')
w,hh=im.size
s=min(w,hh)
left=(w-s)//2; top=(hh-s)//2
sq=im.crop((left,top,left+s,top+s))
sq.resize((512,512),Image.LANCZOS).save('icon-512.png')
sq.resize((192,192),Image.LANCZOS).save('icon-192.png')
im.save('mosque.png')
print('icons done',im.size)
