import sys,re,subprocess,wave,numpy as np
for v in('smeraldo','blu','vasca'):
    w=wave.open(f'a_{v}.wav');x=np.frombuffer(w.readframes(w.getnframes()),'<i2').reshape(-1,2)/32768;SR=48000
    o=subprocess.run(['python3','suono.py',v],capture_output=True,text=True).stdout;ev=eval(o[o.index('suoni')+6:]);R={}
    F0=np.fft.rfftfreq(len(x),1/SR);hp=1/np.sqrt(1+(300/np.maximum(F0,1))**6);xf=np.fft.irfft(np.fft.rfft(x.mean(1))*hp,len(x));xm=np.fft.irfft(np.fft.rfft(np.load(f'mus_{v}.npy'))*hp,len(x))
    for t,s in ev:
        i=int(t*SR);a=xf[i:i+int(.14*SR)];b=xm[i:i+int(.14*SR)];F=np.abs(np.fft.rfft(a*np.hanning(len(a))))**2;f=np.fft.rfftfreq(len(a),1/SR)
        bb=[F[(f>=p)&(f<q)].sum() for p,q in((20,120),(120,500),(500,2000),(2000,16000))];R.setdefault(s,[]).append((20*np.log10(np.abs(a).max()+1e-6),20*np.log10(a.std()/(b.std()+1e-6)),np.array(bb)/sum(bb)*100))
    print(v,'clip',int((np.abs(x)>.985).sum()))
    for s,L in R.items():print('  %-10s x%-2d picco %5.1f dB  sopra la musica %5.1f dB  bassi/medi-bassi/medi/alti %s'%(s,len(L),np.mean([l[0] for l in L]),np.mean([l[1] for l in L]),np.round(np.mean([l[2] for l in L],0)).astype(int)))
