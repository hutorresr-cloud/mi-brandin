import numpy as np,json
from PIL import Image
from scipy.ndimage import gaussian_filter as G, zoom
import sys; sys.argv=['x']
exec(open('dem.py').read().split("loc=dem(")[0])
rng=np.random.default_rng(4)
def ruido(h,w,s):
    r=np.zeros((h,w))
    for q,a in s: 
        n=G(rng.standard_normal((h,w)),q);r+=a*n/n.std()
    return r
def sombra(Z,cell,az,el):
    # marcha hacia el sol; Z en km (ya exagerado)
    H,W=Z.shape;dx,dz=np.sin(np.radians(az)),-np.cos(np.radians(az));t=np.tan(np.radians(el));S=np.full(Z.shape,-9.)
    jj,ii=np.mgrid[0:H,0:W]
    st=1.5
    while st<340:
        i=np.clip((ii+dx*st).round().astype(int),0,W-1);j=np.clip((jj+dz*st).round().astype(int),0,H-1)
        S=np.maximum(S,Z[j,i]-Z-t*st*cell);st*=1.045;st+=.6
    return np.clip(1-S/(.035 if cell<.1 else .06),0,1)
def hornea(n,Z,kx,kz,ex,reg):
    H,W=Z.shape;Y=np.maximum(Z,0)/1000*ex
    gx=np.gradient(Y,axis=1)/kx;gz=np.gradient(Y,axis=0)/kz
    N=np.dstack([-gx,np.ones_like(Y),-gz]);N/=np.linalg.norm(N,axis=2,keepdims=True)
    ao=np.clip(1-sum((G(Y,s)-Y)/(s*kx)*a for s,a in[(3,.5),(10,.55),(30,.6)]),.35,1.15)/1.15
    S=[G(sombra(Y,kx,az,el),.8) for az,el in[(78,13),(120,42),(284,11)]]
    m=Z;sl=np.hypot(gx,gz)/ex
    c=lambda *a:np.array(a,float)
    def mix(a,b,t): t=np.clip(t,0,1)[...,None];return a*(1-t)+b*t
    n1=ruido(H,W,[(2.5,.25),(9,.5),(40,.8)]);n2=ruido(H,W,[(.8,1)]);n3=ruido(H,W,[(14,1)])
    if not reg:
        valle=mix(c(134,134,86),c(104,118,68),.5+.3*n1);bos=mix(c(46,70,44),c(66,88,50),.4+.25*n1);alt=mix(c(146,130,94),c(112,112,74),.5+.3*n1)
        A=mix(valle,bos,(sl-.10+.012*n1)/.16);seco=np.clip((m-2150)/250,0,1)*np.clip((np.linspace(1,0,W)[None,:]-.52)/.1,0,1)
        A=mix(A,alt,seco*np.clip(1-(sl-.2)/.3,.15,1));A=mix(A,c(120,112,90),(sl-1.25)/.5*.8);A*=(1+.07*n2+.05*n3)[...,None]
        # parcelas del valle
        q=9;par=np.kron(rng.random((H//q+1,W//(2*q)+1)),np.ones((q,2*q)))[:H,:W];A*= (1+(par-.5)*.22*np.clip(1-sl/.12,0,1))[...,None]
    else:
        A=mix(c(112,128,74),c(74,98,58),(m-100)/900);A=mix(A,c(60,84,54),(sl-.03)/.05);A=mix(A,c(162,144,102),(m-1900)/300*(1-np.clip((sl-.05)/.06,0,1)));A=mix(A,c(120,108,96),(m-3500)/500);A=mix(A,c(238,240,240),(m-4650)/300)
        A*=(1+.06*n1)[...,None];A=np.where((Z<=0)[...,None],c(38,92,112),A)
    Image.fromarray(np.clip(np.dstack([A,ao*255]),0,255).astype('uint8')[...,:3]).save(f'{n}_col.jpg',quality=93)
    Image.fromarray(np.clip(np.dstack([N[...,0]*.5+.5,N[...,2]*.5+.5,ao])*255,0,255).astype('uint8')).save(f'{n}_nor.png')
    Image.fromarray(np.clip(np.dstack(S)*255,0,255).astype('uint8')).save(f'{n}_som.jpg',quality=92)
    print(n,Y.max(),sl.mean())
KX,KZ=105.44,110.66
big=dem(-97.52,-97.04,18.57,18.90,13,3072,2224)
hornea('loc',big,.48*KX/3071,.33*KZ/2223,1.5,False)
br=dem(-100.6,-93.4,16.6,21.4,9,3072,2160)
hornea('reg',br,7.2*KX/10/3071,4.8*KZ/10/2159,.75,True)
def bin_(n,a,W,H):
    im=np.asarray(Image.fromarray(a.astype('float32')).resize((W,H),Image.BILINEAR));np.clip(im,-50,6000).astype('<i2').tofile(n+'.bin')
bin_('loc',np.load('loc.npy'),768,556);bin_('reg',br,1000,704)
