import numpy as np,subprocess
from scipy.io import wavfile
from scipy.signal import butter,sosfilt
sr=48000;D=23;n=int(sr*D);r=np.random.default_rng(3);t=np.arange(n)/sr;x=np.zeros(n)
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
wavfile.write('fx.wav',sr,(np.clip(x,-1,1)*32767).astype('int16'))
fc=("[0]atrim=0:13.12,aresample=48000,highpass=f=70,loudnorm=I=-16.5:TP=-2:LRA=7,aresample=48000,afade=t=out:st=13.02:d=0.1,adelay=1300:all=1,apad=whole_dur=23,aformat=channel_layouts=stereo,asplit=2[v][k];"
"[1]atrim=74:97,asetpts=PTS-STARTPTS,aresample=48000,loudnorm=I=-21:TP=-3,aresample=48000,afade=t=in:d=0.8,afade=t=out:st=15:d=3.2[m0];[m0][k]sidechaincompress=threshold=0.03:ratio=3:attack=50:release=600[m];"
"[2]aloop=loop=1:size=960000,atrim=0:23,aresample=48000,volume='if(lt(t,11.9),0.42,0.42*max(0,1-(t-11.9)/1.6))':eval=frame,afade=t=in:d=1[b];[3]aformat=channel_layouts=stereo,volume=0.62[f];"
"[v][m][b][f]amix=inputs=4:normalize=0:duration=longest,atrim=0:18.4,alimiter=limit=0.85:level=0[x]")
A='../video/au/'
subprocess.run(['ffmpeg','-v','error','-y','-i',A+'e5.mp3','-i',A+'mus.mp3','-i',A+'bat.mp3','-i','fx.wav','-filter_complex',fc,'-map','[x]','-ar','48000','pre.wav'],check=True)
subprocess.run(['ffmpeg','-v','error','-y','-i','pre.wav','-af','apad=pad_dur=5,loudnorm=I=-15:TP=-1.5:LRA=11,aresample=48000','-t','18.4','son.wav'],check=True)
