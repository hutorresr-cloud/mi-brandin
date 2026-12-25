import numpy as np,subprocess
from scipy.io import wavfile
from scipy.signal import butter,sosfilt
sr=48000;D=18.4;n=int(sr*D);r=np.random.default_rng(3);t=np.arange(n)/sr;x=np.zeros(n)
def f(s,lo,hi):
    return sosfilt(butter(2,[lo,hi],'band',fs=sr,output='sos'),s)
def boom(t0,g):
    m=int(sr*3.2);u=np.arange(m)/sr;s=r.normal(size=m)
    b=f(s,30,140)*np.exp(-u*2.4)*3+f(s,120,900)*np.exp(-u*9)*1.6+f(s,900,6000)*np.exp(-u*45)*1.2+np.sin(2*np.pi*(38*u+26*(1-np.exp(-u*9))/9*4))*np.exp(-u*3.2)*1.3
    for d,k in((.31,.22),(.62,.13),(1.05,.07)):  # eco de la barranca
        j=int(d*sr);b[j:]+=f(b.copy(),40,500)[:-j]*k*2
    i=int(t0*sr);e=min(n,i+m);x[i:e]+=np.tanh(b[:e-i]*.9)*g
def tiro(t0,g):
    m=int(sr*.5);u=np.arange(m)/sr;s=r.normal(size=m);b=f(s,350,3500)*np.exp(-u*38)*2+f(s,120,600)*np.exp(-u*13)*.8;i=int(t0*sr);e=min(n,i+m);x[i:e]+=b[:e-i]*g
boom(9.98,.9);boom(11.05,.75)
for i in range(9):tiro(.7+i*.36,.13)
for i in range(5):tiro(7.4+i*.42,.17)
def hoja(t0):
    m=int(sr*.34);u=np.arange(m)/sr;b=f(r.normal(size=m),1500,7000)*np.sin(np.pi*u/.34)**2;i=int(t0*sr);x[i:i+m]+=b*.13
for k in(3.88,7.13,11.93):hoja(k)


A='../video/au/'
def lee(f,a,d,af):
    b=subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-t',str(d),'-i',A+f,'-af',af,'-ar','48000','-ac','2','-f','f32le','-'],capture_output=True,check=True).stdout
    return np.frombuffer(b,np.float32).reshape(-1,2).astype(float)
def pon(y,t0=0):
    o=np.zeros((n,2));i=int(t0*sr);e=min(n,i+len(y));o[i:e]=y[:e-i];return o
from scipy.ndimage import uniform_filter1d
voz=pon(lee('e5.mp3',0,13.1,'highpass=f=70,volume=7dB'),1.3)
rms=np.sqrt(uniform_filter1d(voz.mean(1)**2,int(.25*sr)));duck=1-.6*np.clip(uniform_filter1d((rms>.02).astype(float),int(.4*sr))*1.3,0,1)
ramp=lambda a,b:np.clip((t-a)/(b-a),0,1)
mus=pon(lee('mus.mp3',74,18.4,'volume=-3dB'))*((1-.55*ramp(13,14.6))*duck*ramp(0,.8)*(1-ramp(15.4,18.2))**1.4)[:,None]
bat=pon(lee('bat.mp3',0,18.4,'anull'))*(.42*ramp(0,1)*(1-ramp(11.9,13.5)))[:,None]
y=voz+mus+bat+(x*.62)[:,None]
for k,v in dict(voz=voz,mus=mus,bat=bat).items():print(k,round(20*np.log10(np.sqrt((v[int(2*sr):int(9*sr)]**2).mean())),1))
y=np.tanh(y*1.0/.9)*.9
wavfile.write('pre.wav',sr,y.astype(np.float32))
subprocess.run('ffmpeg -v error -y -i pre.wav -af "apad=pad_dur=5,volume=2.5dB,alimiter=limit=0.84:level=0" -t 18.4 son.wav',shell=True,check=True)
