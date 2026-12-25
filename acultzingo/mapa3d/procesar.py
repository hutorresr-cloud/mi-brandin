"""Convierte los datos geográficos descargados en datos-mapa.js.
Uso: python3 procesar.py CARPETA   (dem.npz, a.csv, segment.json, water.json, division_area.json)"""
import sys,json,csv,re,heapq,io,base64,pathlib,math,collections
import numpy as np, shapely
from shapely.ops import linemerge
from PIL import Image
G=pathlib.Path(sys.argv[1]); R=pathlib.Path(__file__).parent
W,S,E,N=-97.374,18.612,-97.192,18.804               # recorte del mapa
KX,KY=111.320*math.cos(math.radians(18.708)),110.66  # km por grado
J=lambda f:json.load(open(G/f)); g=lambda o:shapely.from_wkt(o['wkt'])
A=next(g(o) for o in J('division_area.json') if o['names'].get('primary')=='Acultzingo')
D=shapely.box(W,S,E,N); AB=A.buffer(.004)
# --- relieve
z=np.load(G/'dem.npz'); M=z['M']; n=2**int(z['Z'])
px=lambda lo:((lo+180)/360*n-int(z['x0']))*256-.5
py=lambda la:((1-np.arcsinh(np.tan(np.radians(la)))/np.pi)/2*n-int(z['y0']))*256-.5
def alt(lo,la):
    x,y=px(np.asarray(lo,float)),py(np.asarray(la,float)); i,j=np.floor(x).astype(int),np.floor(y).astype(int); u,v=x-i,y-j
    return (M[j,i]*(1-u)+M[j,i+1]*u)*(1-v)+(M[j+1,i]*(1-u)+M[j+1,i+1]*u)*v
def malla(w):
    h=round(w*(N-S)*KY/((E-W)*KX)); return alt(*np.meshgrid(np.linspace(W,E,w),np.linspace(N,S,h)))
H=malla(320)
# --- textura: tinte por altitud, sombreado y curvas cada 100 m
T=malla(1280); c=(E-W)*KX*1000/1279
gy,gx=np.gradient(T,c); k=1.5; nz=1/np.sqrt(1+(k*gx)**2+(k*gy)**2)
L=np.array([-.55,-.55,.63]); L/=np.linalg.norm(L); sh=np.clip((-k*gx*L[0]-k*gy*L[1]+L[2])*nz,0,1)
P=[(1280,'8fb56a'),(1500,'a9bf74'),(1750,'cdbf7c'),(2050,'b99a63'),(2350,'7f8f5a'),(2700,'55774f'),(3150,'d9dccb')]
rgb=np.stack([np.interp(T,[a for a,_ in P],[int(h[i:i+2],16) for _,h in P]) for i in(0,2,4)],-1)*(.42+.80*sh)[...,None]
for paso,f in((100,.90),(500,.74)):
    q=np.floor(T/paso); e=np.zeros(T.shape,bool); e[:,1:]|=q[:,1:]!=q[:,:-1]; e[1:]|=q[1:]!=q[:-1]; rgb[e]*=f
jpg=io.BytesIO(); Image.fromarray(np.clip(rgb,0,255).astype('uint8')).save(jpg,'JPEG',quality=82)
# --- red vial
seg=[o for o in J('segment.json') if o['subtype']=='road']
CL={'motorway':'a','primary':'f','trunk':'f','secondary':'c','tertiary':'c','unclassified':'v','residential':'v','living_street':'v','track':'v','unknown':'v','service':'v'}
PESO={'a':3,'f':1,'c':1.1,'v':1.5}
gr=collections.defaultdict(list); km=lambda a,b:math.hypot((a[0]-b[0])*KX,(a[1]-b[1])*KY); vias=collections.defaultdict(list)
for o in seg:
    t=CL.get(o['class'])
    if not t: continue
    x=g(o); p=[(round(a,7),round(b,7)) for a,b in x.coords]
    for a,b in zip(p,p[1:]): d=km(a,b); gr[a].append((b,d,PESO[t])); gr[b].append((a,d,PESO[t]))
    i=x.intersection(D if t in'afc' else AB.intersection(D))
    vias[t]+=[y for y in getattr(i,'geoms',[i]) if y.geom_type=='LineString' and not y.is_empty]
def lin(gs,tol):
    m=linemerge(gs) if len(gs)>1 else gs[0]
    return [[[round(a,5),round(b,5)] for a,b in l.simplify(tol).coords] for l in getattr(m,'geoms',[m])]
# --- comunidades
def dms(s): a=[float(v) for v in re.findall(r'[\d.]+',s)]; v=a[0]+a[1]/60+a[2]/3600; return -v if 'W' in s else v
num=lambda s:int(s) if s.isdigit() else None
Cs=[]
for r in csv.DictReader(open(G/'a.csv',encoding='utf-8-sig')):
    if not r['LONGITUD'].strip(): continue
    x,y=dms(r['LONGITUD']),dms(r['LATITUD']); v=num(r['TVIVPARHAB']); p=int(r['POBTOT'])
    pc=lambda k:None if not v or num(r[k]) is None else round(100*num(r[k])/v)
    Cs.append(dict(id=r['LOC'].zfill(4),n=r['NOM_LOC'],x=round(x,5),y=round(y,5),alt=int(r['ALTITUD']),dem=int(alt(x,y)),p=p,m=num(r['POBFEM']),h=num(r['POBMAS']),
        n14=None if num(r['P_15YMAS']) is None else p-num(r['P_15YMAS']),m60=num(r['P_60YMAS']),li=num(r['P3YM_HLI']),p3=num(r['P_3YMAS']),esc=None if r['GRAPROES'] in'*N/D' else float(r['GRAPROES']),
        v=v,ag=pc('VPH_AGUADV'),dr=pc('VPH_DRENAJ'),lu=pc('VPH_C_ELEC'),net=pc('VPH_INTER'),auto=pc('VPH_AUTOM')))
assert sum(c['p'] for c in Cs)==23100
V=np.array(list(gr)); K=list(gr)
def cerca(x,y): d=np.hypot((V[:,0]-x)*KX,(V[:,1]-y)*KY); i=int(d.argmin()); return K[i],d[i]
cab=next(c for c in Cs if c['id']=='0001'); o0,_=cerca(cab['x'],cab['y'])
co,rl,pr={o0:0},{o0:0},{}; q=[(0,o0)]
while q:
    d,u=heapq.heappop(q)
    if d>co[u]: continue
    for w,l,f in gr[u]:
        if d+l*f<co.get(w,1e9): co[w]=d+l*f; rl[w]=rl[u]+l; pr[w]=u; heapq.heappush(q,(co[w],w))
con=[i for i,k in enumerate(K) if k in co]; Vc=V[con]
def ruta(x,y):
    d=np.hypot((Vc[:,0]-x)*KX,(Vc[:,1]-y)*KY); i=int(d.argmin()); u=K[con[i]]; f=u; p=[u]
    while u in pr: u=pr[u]; p.append(u)
    return p[::-1],rl[f],float(d[i])
for c in Cs:
    if c is cab: continue
    p,l,s=ruta(c['x'],c['y']); print(c['n'],round(l,1),'km; separación',round(s*1000),'m; INEGI',c['alt'],'DEM',c['dem'])
    if s<.35 and len(p)>1: c['km']=round(l,1); c['r']=[[round(a,5),round(b,5)] for a,b in shapely.LineString(p).simplify(.00006).coords]
# recorrido por la carretera: Ejido Tecamalucan -> Puerto del Aire
i1=next(c for c in Cs if c['id']=='0045'); i2=next(c for c in Cs if c['id']=='0026')
rec=i1['r'][::-1]+i2['r'][1:]
print('recorrido',round(sum(km(a,b) for a,b in zip(rec,rec[1:])),1),'km')
rios=[g(o).intersection(D) for o in J('water.json') if o['class']=='river']; rios=[y for x in rios for y in getattr(x,'geoms',[x]) if y.geom_type=='LineString' and not y.is_empty]
lag=[g(o) for o in J('water.json') if o['class'] in('lake','pond') and g(o).intersects(D)]
# punto más alto del municipio según el modelo de relieve
xs,ys=np.meshgrid(np.linspace(W,E,1280),np.linspace(N,S,T.shape[0])); ins=shapely.contains_xy(A,xs,ys); t=np.where(ins,T,0); j=np.unravel_index(t.argmax(),t.shape)
print('máx',T[j],xs[j],ys[j],'mín',np.where(ins,T,9e9).min(),'km2',A.area*KX*KY)
print({k:round(sum(l.length for l in v)*KY,1) for k,v in vias.items()})
out=dict(b=[W,S,E,N],kx=KX,ky=KY,w=H.shape[1],h=H.shape[0],z=base64.b64encode(np.round(H).astype('<i2').tobytes()).decode(),img='data:image/jpeg;base64,'+base64.b64encode(jpg.getvalue()).decode(),
 lim=[[[round(a,5),round(c,5)] for a,c in p.simplify(.00005).exterior.coords] for p in getattr(A,'geoms',[A])],
 vias={k:lin(v,.00004) for k,v in vias.items() if v},rios=lin(rios,.00004),lag=[[[round(a,5),round(b,5)] for a,b in l.exterior.coords] for l in lag if l.geom_type=='Polygon'],com=Cs,rec=rec)
(R/'datos-mapa.js').write_text('window.MAPA='+json.dumps(out,ensure_ascii=False,separators=(',',':'))+';\n',encoding='utf-8')
print((R/'datos-mapa.js').stat().st_size,H.shape,len(jpg.getvalue())); Image.open(jpg).save(G/'base.png')
