import numpy as np,cv2
from PIL import Image
from rembg import remove,new_session
from scipy.ndimage import gaussian_filter,binary_dilation,binary_opening,label
A=Image.open('a.png').convert('RGB');B=Image.open('b.png').convert('RGB')
W,H=B.size
A2=A.resize((W,H),Image.LANCZOS)
# igualar tono de b a a
a=np.asarray(A2).astype(float);b=np.asarray(B).astype(float)
print('cielo a',a[20:80,900:1200].mean((0,1)),'b',b[20:80,900:1200].mean((0,1)))
# desplazamiento
ga=cv2.cvtColor(np.asarray(A2),cv2.COLOR_RGB2GRAY);gb=cv2.cvtColor(np.asarray(B),cv2.COLOR_RGB2GRAY)
for (x,y,w,h) in[(1000,650,500,400),(1500,500,500,400),(650,120,700,200)]:
    r=cv2.matchTemplate(cv2.GaussianBlur(gb,(0,0),2)[max(0,y-40):y+h+40,max(0,x-40):x+w+40],cv2.GaussianBlur(ga,(0,0),2)[y:y+h,x:x+w],cv2.TM_CCOEFF_NORMED);_,v,_,p=cv2.minMaxLoc(r);print('desfase',x,y,round(v,2),p[0]-40,p[1]-40)
# columna
s=new_session('isnet-general-use')
c=A2.crop((0,260,760,1110));m=np.asarray(remove(c,session=s,only_mask=True));Image.fromarray(m).save('mk.png')
im=np.dstack([np.asarray(c),m]);Image.fromarray(im.astype('uint8')).save('col.png')
im2=Image.new('RGB',c.size,(120,170,180));im2.paste(c,(0,0),Image.fromarray(m));im2.save('col_t.jpg')
