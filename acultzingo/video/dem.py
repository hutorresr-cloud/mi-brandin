import math,os,sys,numpy as np,urllib.request,concurrent.futures as cf
from PIL import Image
def tile(lo,la,z):
    n=2**z;return (lo+180)/360*n,(1-math.asinh(math.tan(math.radians(la)))/math.pi)/2*n
def get(z,x,y):
    f=f't{"9" if z<11 else "13"}/{z}_{x}_{y}.png'
    if not os.path.exists(f):
        d=urllib.request.urlopen(f'https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png',timeout=40).read();open(f,'wb').write(d)
    a=np.asarray(Image.open(f).convert('RGB')).astype(float);return a[...,0]*256+a[...,1]+a[...,2]/256-32768
def dem(w,e,s,n,z,W,H):
    x0,y0=tile(w,n,z);x1,y1=tile(e,s,z);X=range(int(x0),int(x1)+1);Y=range(int(y0),int(y1)+1)
    with cf.ThreadPoolExecutor(12) as p: r=list(p.map(lambda q:get(z,q[1],q[0]),[(y,x) for y in Y for x in X]))
    M=np.vstack([np.hstack(r[i*len(X):(i+1)*len(X)]) for i in range(len(Y))])
    lo=np.linspace(w,e,W);la=np.linspace(n,s,H)
    px=np.array([(tile(l,la[0],z)[0]-X[0])*256 for l in lo])-.5;py=np.array([(tile(w,l,z)[1]-Y[0])*256 for l in la])-.5
    from scipy.ndimage import map_coordinates,gaussian_filter
    k=(px[1]-px[0])
    if k>1.2: M=gaussian_filter(M,k*.45)
    g=np.meshgrid(py,px,indexing='ij');return map_coordinates(M,g,order=1,mode='nearest')
loc=dem(-97.52,-97.04,18.57,18.90,13,1536,1112);print('local',loc.min(),loc.max(),loc.shape)
reg=dem(-99.4,-95.7,18.0,20.0,9,1400,800);print('reg',reg.min(),reg.max())
np.save('loc.npy',loc);np.save('reg.npy',reg)
