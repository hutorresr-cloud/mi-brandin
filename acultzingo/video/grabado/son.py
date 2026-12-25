# mezcla: voz grabada con dos pausas, música, ambiente y efectos sintetizados
import numpy as np,subprocess,json,sys
from scipy.io import wavfile
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.ndimage import uniform_filter1d as U
F=sys.argv[1];V=F=='v';sr=48000;D=49.4 if V else 168.4;n=int(sr*D);r=np.random.default_rng(3);t=np.arange(n)/sr;x=np.zeros(n);A='../video/au/'
P=[] if V else [(75.15,2.6),(94.05,4.3)];M=lambda q:q+sum(d for p,d in P if q>p)
f=lambda s,lo,hi:sosfilt(butter(2,[lo,hi],'band',fs=sr,output='sos'),s)
def mete(b,t0,g):
    i=int(t0*sr);e=min(n,i+len(b))
    if i<n and i>=0:x[i:e]+=b[:e-i]*g
def boom(t0,g):
    m=int(sr*3.2);u=np.arange(m)/sr;s=r.normal(size=m);b=f(s,30,140)*np.exp(-u*2.4)*3+f(s,120,900)*np.exp(-u*9)*1.6+f(s,900,6000)*np.exp(-u*45)*1.2+np.sin(2*np.pi*(38*u+26*(1-np.exp(-u*9))/9*4))*np.exp(-u*3.2)*1.3
    for d,k in((.31,.22),(.62,.13),(1.05,.07)):
        j=int(d*sr);b[j:]+=f(b.copy(),40,500)[:-j]*k*2
    mete(np.tanh(b*.9),t0,g)
def tiro(t0,g):
    m=int(sr*.5);u=np.arange(m)/sr;s=r.normal(size=m);mete(f(s,350,3500)*np.exp(-u*38)*2+f(s,120,600)*np.exp(-u*13)*.8,t0,g)
def hoja(t0,g=.13,d=.34):
    m=int(sr*d);u=np.arange(m)/sr;mete(f(r.normal(size=m),1500,7000)*np.sin(np.pi*u/d)**2,t0,g)
def casco(t0,g):
    m=int(sr*.12);u=np.arange(m)/sr;fr=r.uniform(700,1050);mete(np.sin(2*np.pi*fr*u)*np.exp(-u*70)+f(r.normal(size=m),500,2600)*np.exp(-u*60)*.9,t0,g*r.uniform(.6,1))
def paso(t0,g):
    m=int(sr*.16);u=np.arange(m)/sr;mete(f(r.normal(size=m),180,1500)*np.exp(-u*34)*1.6,t0,g*r.uniform(.6,1))
def piedra(t0,g):
    m=int(sr*.2);u=np.arange(m)/sr;mete((np.sin(2*np.pi*r.uniform(1500,2300)*u)*.4+f(r.normal(size=m),900,4200))*np.exp(-u*48),t0,g)
def pluma(a,b,g):
    m=int(sr*(b-a));u=np.arange(m)/sr;mete(f(r.normal(size=m),2500,8000)*(.35+.65*np.abs(np.sin(u*17+2*np.sin(u*5)))),a,g)
def olas(a,b,g):
    m=int(sr*(b-a));u=np.arange(m)/sr;mete(f(r.normal(size=m),150,1900)*(.45+.55*np.sin(u*1.5)**2)*np.clip(u/.6,0,1)*np.clip((b-a-u)/.6,0,1),a,g)
def grillos(a,b,g):
    m=int(sr*(b-a));u=np.arange(m)/sr;e=(np.sin(2*np.pi*17*u)>.2)*(np.sin(2*np.pi*1.4*u)>-.3);mete(np.sin(2*np.pi*4300*u)*U(e.astype(float),200)*np.clip(u/.5,0,1)*np.clip((b-a-u)/.5,0,1),a,g)
def tic(t0,g):
    m=int(sr*.05);u=np.arange(m)/sr;mete(np.sin(2*np.pi*2700*u)*np.exp(-u*170)+f(r.normal(size=m),2000,6000)*np.exp(-u*220),t0,g)
E=json.load(open(f'es_{F}.json'));S={}
for k,a,d in E:S.setdefault(k,[]).append((a,d))
for k,a,d in E[1:]:
    if k not in('canon','mulas','puente','rec','oficial','veredas','oriz','pue','paso','ataque'):hoja(a-.02)
def tr(k,i=0):return S[k][i] if k in S and i<len(S[k]) else None
for i in range(2):
    q=tr('canon',i)
    if q:
        if i==0:boom(q[0]+(.35 if V else .45),.95)
        else:boom(q[0]+.55,.27);boom(q[0]+1.6,.24)
for i,(a,d) in enumerate(S['cal']):
    if V and i==0:continue
    for k in range(7):hoja(a+(.25+k*.19 if V else M(7.25)-a+k*.17),.16,.15)
q=tr('mulas')
if q:
    for i in range(int(q[1]*7)):casco(q[0]+i/7+r.uniform(-.03,.03),.16)
q=tr('obra')
if q:
    for i in range(9):piedra(q[0]+.15+i*.1,.16)
    for i in range(12):piedra(q[0]+1.85+i*.088,.12)
q=tr('ver')
if q:olas(q[0],q[0]+q[1],.55)
for k,v in(('oriz',3.8),('ataque',3.5),('subida',3.6),('rep',3.4)):
    q=tr(k)
    if q:
        for i in range(int(q[1]*v)):
            for j in range(3):paso(q[0]+i/v+r.uniform(-.05,.05),.13)
q=tr('rep')
if q:grillos(q[0],q[0]+q[1],.035)
q=tr('ataque')
for i in range(8):
    if .3+i*.33<q[1]:tiro(q[0]+.3+i*.33,.12)
q=tr('veredas')
if q:
    for i in range(6):tiro(q[0]+.2+i*.4,.17)
for k,st,g in(('colorado',.27,.13),('pue',.14,.09)):
    q=tr(k)
    for i in range(int((q[1]-.3)/st)):tiro(q[0]+.15+i*st,g*r.uniform(.6,1.1))
q=tr('pue');boom(q[0]+.4,.4)
q=tr('colorado')
for i in range(8):tic(q[0]+q[1]-2.4+i*.27,.10)
q=tr('decreto')
if q:pluma(M(131.3),M(131.3)+.95,.1);pluma(M(132.2),M(132.2)+.95,.1)
q=tr('valle')
if q:
    for i in range(9):tiro(M(116.4)+i*.31,.08)
q=tr('seca')
if q:
    for i in range(10):tiro(q[0]+.2+i*.42,.07)
def lee(a,af='anull',ss=0,d=None):
    b=subprocess.run(['ffmpeg','-v','error','-ss',str(ss)]+(['-t',str(d)] if d else [])+['-i',A+a,'-af',af,'-ar','48000','-ac','2','-f','f32le','-'],capture_output=True,check=True).stdout
    return np.frombuffer(b,np.float32).reshape(-1,2).astype(float)
voz=np.zeros((n,2));W=json.load(open('palabras.json'))
def ponv(y,t0):
    i=int(t0*sr);e=min(n,i+len(y));voz[i:e]+=y[:e-i]
def nivel(y):
    m=np.abs(y).mean(1);k=m>.01;return y*(.105/np.sqrt((y[k]**2).mean()))
if V:ponv(nivel(lee('v.mp3','highpass=f=70')),.5)
else:
    T=2.2
    for i in range(1,10):
        y=nivel(lee(f'e{i}.mp3','highpass=f=70'));c=[p for p,d in P if T<p<T+len(y)/sr]
        if c:
            j=int((c[0]-T)*sr);h=int(.012*sr);a=y[:j].copy();b=y[j:].copy();a[-h:]*=np.linspace(1,0,h)[:,None];b[:h]*=np.linspace(0,1,h)[:,None];ponv(a,T);ponv(b,M(c[0]+1e-6))
        else:ponv(y,M(T))
        T+=W[f'e{i}'][-1]['end']+1.25
rms=np.sqrt(U(voz.mean(1)**2,int(.25*sr)));duck=1-.55*np.clip(U((rms>.012).astype(float),int(.5*sr))*1.3,0,1)
mu=lee('mus.mp3');L=len(mu)/sr;mu=mu[-(n+int(.3*sr)):-int(.3*sr)] if L>D+.5 else mu
m2=np.zeros((n,2));m2[:len(mu)]=mu[:n];m2*=.075/np.sqrt((m2[sr*5:]**2).mean())
ramp=lambda a,b:np.clip((t-a)/(b-a),0,1)
mus=m2*(duck*ramp(0,1.2)*(1-ramp(D-3.6,D-.1))**1.3)[:,None]
bl=lee('bat.mp3');bat=np.zeros((n,2))
def lecho(a,b,g):
    i,j=int(a*sr),min(n,int(b*sr));k=np.tile(bl,(1+(j-i)//len(bl),1))[:j-i];u=np.arange(j-i)/sr;bat[i:j]+=k*(np.clip(u/.8,0,1)*np.clip(((j-i)/sr-u)/1.2,0,1)*g)[:,None]
q0=tr('ataque')[0] if not V else 14.2;q1=S['colorado'][0];lecho(q0,q1[0]+q1[1]+.5,.42);q=tr('pue');lecho(q[0],q[0]+q[1],.4)
if not V:
    vi=lee('vie.mp3')
    for a,b,g in((8.85,17,.5),(147.3,160,.5)):
        i=int(a*sr);k=np.tile(vi,(2,1))[:int((b-a)*sr)];u=np.arange(len(k))/sr;bat[i:i+len(k)]+=k*(np.clip(u/2,0,1)*np.clip((b-a-u)/2,0,1)*g)[:,None]
for k,v in dict(voz=voz,mus=mus,amb=bat,fx=x[:,None]).items():print(k,round(20*np.log10(np.sqrt((v**2).mean())+1e-9),1))
y=voz*1.25+mus+bat+(x*.6)[:,None];y=np.tanh(y/.92)*.92
wavfile.write(f'pre_{F}.wav',sr,y.astype(np.float32))
subprocess.run(f'ffmpeg -v error -y -i pre_{F}.wav -af "apad=pad_dur=5,volume=2dB,alimiter=limit=0.84:level=0" -t {D} son_{F}.wav',shell=True,check=True)
print(subprocess.run(f"ffmpeg -hide_banner -i son_{F}.wav -af ebur128=peak=true -f null - 2>&1 | grep -E ' I:|Peak:|LRA:'",shell=True,capture_output=True,text=True).stdout)
