from PIL import Image,ImageFilter;import numpy as np
P=__import__('sys').argv[1];D='/home/user/main/docs/'
A=Image.open(D+'zukai_examples/rui_mihon.jpg').convert('RGB');B=Image.open(D+'rui_delta_gamen.jpg').convert('RGB')
r=[A.crop((c*480,l*270,c*480+480,l*270+270)) for l in range(4) for c in range(4)]+[B.crop((c*480,l*270,c*480+480,l*270+270)) for l in range(3) for c in range(4)]
o=[Image.open(f'{P}p{i}.png').convert('RGB').resize((480,270),1) for i in range(46)]
def m(im):
    a=np.asarray(im.crop((60,0,420,150)) if 1 else im).astype(int);g=np.asarray(im.crop((60,0,420,150)).convert('L')).astype(int)
    e=(np.abs(np.diff(g,axis=1))[:-1]>40)|(np.abs(np.diff(g,axis=0))[:,:-1]>40)
    # 何も無い升(12x10px)の割合
    H,W=e.shape;c=e[:H//10*10,:W//12*12].reshape(H//10,10,W//12,12).any(axis=(1,3))
    mx=a.max(2);sa=(mx-a.min(2))/np.maximum(mx,1);v=(sa>.35)&(mx>140);h=np.asarray(im.crop((60,0,420,150)).convert('HSV'))[:,:,0][v]
    n=(np.histogram(h,bins=12,range=(0,256))[0]>120).sum()
    return e.mean()*100,(~c).mean()*100,n
for k,L in(('るーい',r),('今の図解',o)):
    x=np.array([m(i) for i in L]);print(k,len(L),'線の多さ%.1f 空き%.0f%% 色の種類%.1f'%tuple(x.mean(0)))
S=Image.new('RGB',(8*244,8*140))
for i,im in enumerate(r[:28]):S.paste(im.resize((240,135)),(i%4*244,i//4*140))
import random
for i in range(28):S.paste(o[int(i*46/28)].resize((240,135)),(4*244+i%4*244,i//4*140))
S.crop((0,0,1952,980)).save(P+'hik.png')
