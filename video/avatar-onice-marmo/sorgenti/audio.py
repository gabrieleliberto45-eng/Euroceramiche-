import numpy as np,subprocess,wave
from scipy.signal import butter,sosfilt
from piano import *
sr=48000; D=T[-1]; n=int(D*sr); rng=np.random.default_rng(2)
subprocess.run(['python3','musica.py',str(D)])
m=np.frombuffer(wave.open('musica.wav').readframes(10**9),'<i2').reshape(-1,2)[:n]/32768; m=np.pad(m,((0,n-len(m)),(0,0)))
v=np.zeros(n)
def flt(x,c,k): return sosfilt(butter(2,c,k,fs=sr,output='sos'),x)
for i,s in enumerate(S):
    if s[0][0]!='c': continue
    a=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',s[0]+'.mp4','-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float)
    e=np.sqrt(np.convolve(a**2,np.ones(2400)/2400,'same')); g=10**(-17/20)/e[e>e.max()*.15].mean()
    if s[0]=='c4': g*=.35
    x=a[int(s[1]*sr):int((s[1]+T[i+1]-T[i])*sr)]*g; x=flt(x,85,'high'); f=int(.015*sr); x[:f]*=np.linspace(0,1,f); x[-f:]*=np.linspace(1,0,f); k=int(T[i]*sr); v[k:k+len(x)]+=x[:n-k]
# compressore leggero sulla voce
e=np.sqrt(np.convolve(v**2,np.ones(1200)/1200,'same'))+1e-6; v=v*np.minimum(1,(.2/e))**.45
duck=np.convolve((e>.02).astype(float),np.ones(int(.25*sr))/int(.25*sr),'same'); mus=m*(.34-.22*np.clip(duck*1.6,0,1))[:,None]
fx=np.zeros(n)
def put(x,at,g): k=max(0,int(at*sr)); x=x[:n-k]; fx[k:k+len(x)]+=x*g
def whoosh(d=.34):
    q=np.arange(int(d*sr))/sr; r=rng.normal(size=len(q)); o=np.zeros(len(q)); 
    for c in (600,1200,2400): o+=flt(r,[c*.7,c*1.4],'band')*np.exp(-((q/d-(.35+c/6000))/.2)**2)
    return o/abs(o).max()
def click():
    q=np.arange(int(.05*sr))/sr; x=flt(rng.normal(size=len(q)),[1800,9000],'band')*np.exp(-q*160); return x/abs(x).max()
def pop():
    q=np.arange(int(.09*sr))/sr; return np.sin(2*np.pi*(520*q+900*q*q))*np.exp(-q*45)
for k in (2,4,6,9): put(whoosh(),T[k]-.17,.16)
put(click(),T[2]+.03,.22); put(click(),T[2]+.11,.16)
for c in C: put(pop(),T[c[0]]+c[1][0][1]-S[c[0]][1]-.03,.035)
q=np.arange(int(1.6*sr))/sr; put(sum(np.sin(2*np.pi*f*q)*np.exp(-q*3)/(i+1) for i,f in enumerate((880,1318.5,1760))),T[9]+.2,.06)
x=mus+(v+fx)[:,None]; x=np.tanh(x*1.05)/1.05; x*=10**(-1.2/20)/abs(x).max()
w=wave.open('audio.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes((x*32767).astype('<i2').tobytes())
a=e>.05; r=lambda y:20*np.log10(np.sqrt((y**2).mean())); print('voce-musica dB',round(r(v[a])-r(mus[a]),1))
