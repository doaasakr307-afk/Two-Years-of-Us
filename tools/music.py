# Original instrumental composed for Aly & Doaa (synthesised, so there are no licence limits)
import numpy as np, subprocess, wave
from scipy.signal import fftconvolve, butter, lfilter
SR=44100; BEAT=60/66; BARS=16; N=int(SR*BEAT*4*BARS); mix=np.zeros((N,2))
hz=lambda m:440*2**((m-69)/12)
def add(sig,t,pan):
    i=(int(t*SR)+np.arange(len(sig)))%N   # tails wrap round, so the loop is seamless
    np.add.at(mix[:,0],i,sig*(1-pan)); np.add.at(mix[:,1],i,sig*pan)
def piano(m,dur,v):
    t=np.arange(int(SR*(dur+1.5)))/SR; f=hz(m); s=0
    for k,a in enumerate([1,.45,.2,.09,.04],1):
        s=s+a*np.sin(2*np.pi*f*k*(1+.0004*k*k)*t)*np.exp(-t*(1.1+.7*k)*(f/330)**.35)
    e=np.minimum(1,t/.008)*np.where(t>dur,np.exp(-(t-dur)*3.5),1)
    return s*e*v
def pad(m,dur,v):
    t=np.arange(int(SR*(dur+1.2)))/SR; f=hz(m)
    s=sum(np.sin(2*np.pi*f*d*t) for d in (0.997,1,1.003))/3
    return s*np.minimum(1,t/1.1)*np.clip((dur+1.2-t)/1.2,0,1)*v
# D major: D  A/C#  Bm  G  D/F#  G  Em  A
ch=[(38,[62,66,69]),(37,[61,64,69]),(35,[59,62,66]),(31,[59,62,67]),(42,[62,66,69]),(31,[59,62,67]),(40,[59,64,67]),(33,[61,64,69])]
mel=[[(78,2),(76,1),(74,1)],[(76,3),(73,1)],[(74,2),(73,1),(71,1)],[(71,3),(74,1)],[(81,2),(78,2)],[(79,1.5),(78,.5),(74,2)],[(76,2),(79,2)],[(76,4)]]
for bar in range(BARS):
    bass,c=ch[bar%8]; t0=bar*4*BEAT
    add(piano(bass+12,BEAT*3.6,.22),t0,.45)
    for n in c: add(pad(n,BEAT*4,.035),t0,.5)
    for i,n in enumerate([c[0],c[1],c[2],c[0]+12,c[1]+12,c[0]+12,c[2],c[1]]):
        add(piano(n,BEAT*.9,.085),t0+i*BEAT/2,.32+.05*i%1)
    b=0
    for n,d in mel[bar%8]:
        add(piano(n if bar<8 else n,BEAT*d,.17 if bar<8 else .2),t0+b*BEAT,.58)
        if bar>=8: add(piano(n-12,BEAT*d,.05),t0+b*BEAT+.02,.4)
        b+=d
rng=np.random.default_rng(2); L=int(SR*2.4); t=np.arange(L)/SR
b,a=butter(1,4000/(SR/2))
for c in range(2):
    ir=lfilter(b,a,rng.standard_normal(L))*np.exp(-t*2.6); ir/=np.sqrt((ir**2).sum())
    wet=fftconvolve(mix[:,c],ir); tail=wet[N:]; wet=wet[:N]; wet[:len(tail)]+=tail
    mix[:,c]=mix[:,c]*.8+wet*.28
mix*=0.6/np.abs(mix).max()
with wave.open('/tmp/song.wav','wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype('<i2').tobytes())
subprocess.run(['ffmpeg','-y','-loglevel','error','-i','/tmp/song.wav','-b:a','128k','public/audio/our-song.mp3'],check=True)
print(round(N/SR,1),'s')
