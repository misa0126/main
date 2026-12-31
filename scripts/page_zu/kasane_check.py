"""kasane_check.py 作業フォルダ/ : 行ごとの画像(keep/)を区切り表(a_scenes.txt)の順に重ね、完成の見本(p番号.png)と比べる。あとから出る絵が前の文字を隠していれば知らせる"""
from PIL import Image,ImageChops;import re,glob,os,sys
P=sys.argv[1];g=-1;S=None;fs={re.sub(r'^\d+_','',os.path.basename(f)):f for f in glob.glob(P+'keep/*')}
def done():
    if S is None:return
    v=Image.open(f'{P}p{g}.png').convert('RGB').resize((1920,1080));d=ImageChops.difference(S,v).crop((330,0,1500,770)).convert('L').point(lambda x:255 if x>70 else 0)
    n=d.histogram()[255]
    if n>1500:print(g,name,n,d.getbbox());S.crop((211,0,1709,775)).resize((749,387)).save(f'{P}cmp{g}.png')
for l in open(P+'a_scenes.txt'):
    if m:=re.match(r'\d+: (図解の背景 (.+?))=',l):
        done();g+=1;name=m[2];S=Image.new('RGB',(1920,1080));b=Image.open([f for k,f in fs.items() if k.startswith('図解の背景_'+name.replace(' ','_')+'.')][0]).convert('RGB');S.paste(b,((1920-b.width)//2 if b.width<1900 else 0,0))
    elif m:=re.match(r'~\d+: 絵 (ページ .+?)=',l):
        i=Image.open(fs[m[1].replace(' ','_')+'.png']).convert('RGBA');S.paste(i,(0,0),i)
done();print(g+1,b.size)
