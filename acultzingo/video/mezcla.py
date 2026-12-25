import json,subprocess
W=json.load(open('palabras.json'))
def run(out,voces,DUR,bat,viento,fin):
    ins=[];f=[];n=0
    def add(p,loop=False):
        nonlocal n
        ins.extend((['-stream_loop','-1'] if loop else [])+['-i',p]);n+=1;return n-1
    vs=[]
    for k,t in voces:
        i=add(f'au/{k}.mp3');f.append(f'[{i}]aresample=48000,highpass=f=70,loudnorm=I=-16.5:TP=-2:LRA=7,aresample=48000,adelay={int(t*1000)}:all=1,apad=whole_dur={DUR}[v{i}]');vs.append(f'[v{i}]')
    f.append(''.join(vs)+f'amix=inputs={len(vs)}:normalize=0:duration=longest,atrim=0:{DUR},aformat=channel_layouts=stereo,asplit=2[voz][key]')
    m=add('au/mus.mp3')
    # la música termina con la pieza: se toma el final para que resuelva con los créditos
    f.append(f'[{m}]aresample=48000,atrim=0:{DUR},asetpts=PTS-STARTPTS,loudnorm=I=-23:TP=-3:LRA=11,aresample=48000,afade=t=in:d=1.5,afade=t=out:st={DUR-3.5}:d=3.4[m0]')
    f.append('[m0][key]sidechaincompress=threshold=0.03:ratio=3.2:attack=60:release=700[mus]')
    ex=[]
    for a,b,vol in bat:
        i=add('au/bat.mp3',True);d=b-a;f.append(f'[{i}]aresample=48000,atrim=0:{d},afade=t=in:d=1,afade=t=out:st={d-1.8}:d=1.8,volume={vol}dB,adelay={int(a*1000)}:all=1[b{i}]');ex.append(f'[b{i}]')
    for a,b,vol in viento:
        i=add('au/vie.mp3',True);d=b-a;f.append(f'[{i}]aresample=48000,atrim=0:{d},afade=t=in:d=1.5,afade=t=out:st={d-3}:d=3,volume={vol}dB,adelay={int(a*1000)}:all=1[b{i}]');ex.append(f'[b{i}]')
    f.append('[voz][mus]'+''.join(ex)+f'amix=inputs={2+len(ex)}:normalize=0:duration=longest,atrim=0:{DUR},alimiter=limit=0.8:level=0[x]')
    subprocess.run(['ffmpeg','-v','error','-y',*ins,'-filter_complex',';'.join(f),'-map','[x]','-ar','48000','-c:a','pcm_s16le','tmp.wav'],check=True)
    subprocess.run(['ffmpeg','-v','error','-y','-i','tmp.wav','-af','loudnorm=I=-15:TP=-1.5:LRA=11,aresample=48000',out],check=True)
    print(subprocess.run(f"ffmpeg -hide_banner -i {out} -af ebur128=peak=true -f null - 2>&1 | grep -E 'I:|Peak:|LRA:' ; ffprobe -v 0 -show_entries format=duration -of csv=p=0 {out}",shell=True,capture_output=True,text=True).stdout)
I={};t=2.2
for i in range(1,10): I[i]=t;t+=W[f'e{i}'][-1]['end']+1.25
run('a_h.wav',[(f'e{i}',I[i]) for i in I],161.4,[(I[5]+1,I[6]+.5,-7),(I[7]+6.5,I[8]-.2,-11)],[(0,17,24),(I[9]-1,161.4,24)],0)
run('a_v.wav',[('v',.5)],48.64,[(13.9,24.6,-7)],[(5,14.5,22),(38,48.6,24)],0)
