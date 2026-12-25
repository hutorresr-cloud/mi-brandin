import numpy as np
from PIL import Image,ImageDraw,ImageFilter
from scipy.ndimage import gaussian_filter,binary_dilation
A=Image.open('a.png').convert('RGB');B=Image.open('b.png').convert('RGB');W,H=B.size
a=np.asarray(A.resize((W,H),Image.LANCZOS)).astype(float);b=np.asarray(B).astype(float)
# lejanos en el camino: se conservan sobre la placa vacía
m=np.zeros((H,W));m[425:668,690:1125]=1;red=((a[...,0]-a[...,1])>45)&((a[...,0]-b[...,0]+a[...,1]*0)<60)&(m>0)
m2=gaussian_filter(binary_dilation(red,iterations=9).astype(float),3);m2=np.clip(m2*1.3,0,1)*(m>0)
pl=b*(1-m2[...,None])+a*m2[...,None];Image.fromarray(pl.astype('uint8')).save('p_fondo.jpg',quality=94)
# tiradores de la cresta
d=np.abs(a-b).max(2);z=np.zeros((H,W),bool);z[0:330,1480:]=1
sky=gaussian_filter(b.mean(2),3)>195
k=np.clip((gaussian_filter(d,1.2)-14)/22,0,1)*z*(gaussian_filter(sky.astype(float),3))
men=k*(np.clip((205-gaussian_filter(a.mean(2),2.2))/40,0,1)>0)
L=np.dstack([a,np.clip(k*255,0,255)])[:330,1480:].astype('uint8');Image.fromarray(L).save('p_cresta.png')
# columna en tres piezas
c=np.asarray(Image.open('col.png')).astype(float);c[...,3]=np.clip(c[...,3]*1.5-20,0,255)
h,w=c.shape[:2]
def pol(p):
    i=Image.new('L',(w,h),0);ImageDraw.Draw(i).polygon(p,fill=255);return np.asarray(i.filter(ImageFilter.GaussianBlur(1)))/255.
P1=pol([(0,0),(385,0),(362,120),(330,190),(378,290),(376,330),(334,350),(332,515),(312,590),(262,650),(262,760),(200,850),(0,850)])
P2=pol([(335,120),(480,120),(478,370),(442,385),(456,505),(432,560),(415,680),(250,700),(300,560),(320,300)])*(1-P1)
P3=np.clip(1-P1-P2,0,1)
for i,P in enumerate((P1,P2,P3)):
    q=c.copy();q[...,3]*=P;Image.fromarray(q.astype('uint8')).save(f'p_col{i+1}.png')
# cañón sin oficial
g=np.asarray(Image.open('ca.png')).astype(float);of=g.copy()
gh,gw=g.shape[:2]
corte=np.zeros((gh,gw));i=Image.new('L',(gw,gh),0);ImageDraw.Draw(i).polygon([(966,140),(1500,140),(1500,700),(1500,866),(1320,872),(972,872),(966,760),(962,700),(950,664),(930,640),(912,628),(912,600),(966,596)],fill=255);corte=np.asarray(i)/255.
n=g.copy();n[...,3]*=1-corte
sh=352;src=g[700:1088,1262:1920].copy();x0=1262-sh
mm=np.ones(src.shape[:2]);mm[120:180,:62]=0;mm[:,:10]=0;mm=np.asarray(Image.fromarray((mm*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.5)))/255.
im=Image.fromarray(n.astype('uint8'));q=src.copy();q[...,3]*=mm
base=Image.new('RGBA',(gw,gh),(0,0,0,0));base.paste(Image.fromarray(q.astype('uint8')),(x0,700));base.alpha_composite(im);fx=Image.fromarray(g[785:905,1500:1650].astype('uint8')).transpose(Image.FLIP_LEFT_RIGHT);base.alpha_composite(fx,(1351,785));base.save('p_canon.png')
t=Image.new('RGBA',(gw,gh),(225,214,190,255));t.alpha_composite(base);t.convert('RGB').save('t1.jpg')
of[...,3]*=1-(np.arange(gw)[None]<966)*(np.arange(gh)[:,None]<640)
Image.fromarray(of.astype('uint8')).save('p_oficial.png')
t=Image.open('p_fondo.jpg').convert('RGBA');t.alpha_composite(Image.open('p_cresta.png'),(1480,0))
for i in (3,2,1): t.alpha_composite(Image.open(f'p_col{i}.png'),(0,260))
t.convert('RGB').save('t2.jpg')
