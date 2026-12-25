# mapas a la manera de 1862: trazos de pendiente (hachures) calculados con el relieve real
import numpy as np,cv2
from scipy.ndimage import gaussian_filter as G,zoom,distance_transform_edt as edt
INK=(33,33+0,43)
def mapa(f,k,sig,paso,out,mar=False,fz=1.):
    z=np.load(f).astype(float);sea=G(z,1.0)<=0.5 if mar else np.zeros(z.shape,bool)
    if mar:
        n,l=cv2.connectedComponents(sea.astype('uint8'));c=np.bincount(l.ravel());c[0]=0;sea=l==c.argmax()
        tierra=~sea;n,l=cv2.connectedComponents(tierra.astype('uint8'));c=np.bincount(l.ravel());c[0]=0
        ok=(l==c.argmax());sea=~ok
    s=G(z,sig);gy,gx=np.gradient(s);sl=np.hypot(gx,gy);ref=np.percentile(sl[~sea],97)
    H,W=z.shape;S=k*2;im=np.full((H*S,W*S,3),(204,226,236),np.uint8)
    r=np.random.default_rng(1)
    # tinte leve por altura
    t=np.clip((G(z,sig*3)-np.percentile(z,5))/(np.percentile(z,99)-np.percentile(z,5)),0,1);T=cv2.resize(t.astype('float32'),(W*S,H*S))[...,None]
    im=(im*(1-T*.13)-T*np.array([26,10,0])*.5).clip(0,255).astype('uint8')
    M=cv2.resize(sea.astype('float32'),(W*S,H*S),interpolation=cv2.INTER_CUBIC)>.5
    if mar: im[M]=(196,212,212)
    g=paso
    for y in np.arange(0,H,g):
        for x in np.arange(0,W,g):
            a,b=x+r.uniform(-.45,.45)*g,y+r.uniform(-.45,.45)*g;i,j=int(np.clip(b,0,H-1)),int(np.clip(a,0,W-1))
            if sea[i,j]:continue
            q=sl[i,j]/ref
            if q<.07:continue
            dx,dy=-gx[i,j]/sl[i,j],-gy[i,j]/sl[i,j];luz=.5+.5*(dx*.7+dy*.7) # sombra al sureste
            w=min(q,1.15)**.8*(.35+1.25*luz)*k*.62*fz
            if w<.35:continue
            L=g*(.9+.5*min(q,1));al=int(255-min(1,.45+.6*w/k)*225)
            cv2.line(im,(int(a*S*16),int(b*S*16)),(int((a+dx*L)*S*16),int((b+dy*L)*S*16)),(max(al-25,33),max(al-8,33),max(al,43)),max(1,round(w)),cv2.LINE_AA,4)
    if mar:
        d=edt(sea);D=cv2.resize(d.astype('float32'),(W*S,H*S));D[~M]=0
        e=3.
        for n in range(16):
            l=np.abs(D-e)<(.62-.022*n)
            im[l&M]=(90,84,80) if n<9 else (130,126,122);e+=3+n*1.05
        c,_=cv2.findContours(M.astype('uint8'),cv2.RETR_LIST,cv2.CHAIN_APPROX_NONE);cv2.drawContours(im,c,-1,INK,k+1,cv2.LINE_AA)
    im=cv2.resize(im,(W*k,H*k),interpolation=cv2.INTER_AREA);cv2.imwrite(out,im,[1,93]);print(out,im.shape)
mapa('../video/reg.npy',3,1.6,3.1,'map_reg.jpg',True)
mapa('../video/loc.npy',3,2.2,5.2,'map_loc.jpg',False,1.5)
