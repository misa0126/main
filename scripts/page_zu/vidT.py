import json,re,subprocess,os
R=json.load(open('fT/rows.json'));Y={}
for l in open('/home/user/main/scripts/naze_ichimanen_yomi.txt'):
    m=re.match(r'(\d+): (.+)',l)
    if m:Y[int(m[1])]=m[2]
prev=None;I=[];D=[]
for r,_ in R:
    if r not in Y:continue
    y=Y[r];n=len(re.sub('[、。？ゃゅょぁぃぅぇぉ]','',y));D.append((n*.12+.2*len(re.findall('[、。？]',y))+.3)*.94);I.append(f'fT/{r:03d}.png')
T=sum(D);print(round(T),'秒',len(I),'セリフ')

from PIL import Image
F=15;p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r',str(F),'-i','-','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-movflags','+faststart','../順番/No15_最初の91行_動画の見本.mp4'],stdin=subprocess.PIPE)
a=None;t=0;done=0
for f,d in zip(I,D):
    b=Image.open(f).convert('RGB').resize((1280,720),1);t+=d;n=round(t*F)-done;done+=n;raw=b.tobytes()
    for k in range(n):p.stdin.write(raw if a is None or k>=4 else Image.blend(a,b,(k+1)/5).tobytes())
    a=b
p.stdin.close();assert p.wait()==0
