# Small numpy synth that made the two Drumstone Isle tunes (original, no samples). Needs numpy and ffmpeg.
# Run 'python3 rumble.py' or 'python3 topple.py' in this folder, then copy the .mp3 into music/. The loop points it prints go in TRACKS (index.html).
import numpy as np, os, wave, subprocess
SR=44100
rng=np.random.default_rng(7)
mf=lambda m:440*2**((m-69)/12)
def env(n,a,d,s=0.0,r=0.02,hold=None):
    t=np.arange(n)/SR; e=np.minimum(1,t/max(a,1e-4))*((1-s)*np.exp(-t/d)+s)
    k=int(r*SR); 
    if k and n>k: e[-k:]*=np.linspace(1,0,k)
    return e
def lp(x,f):      # one pole low pass twice (fft)
    X=np.fft.rfft(x); w=np.fft.rfftfreq(len(x),1/SR); return np.fft.irfft(X/(1+(w/f)**2),len(x))
def hp(x,f):
    X=np.fft.rfft(x); w=np.fft.rfftfreq(len(x),1/SR); g=(w/f)**2; return np.fft.irfft(X*g/(1+g),len(x))
NB=rng.standard_normal(SR*3)
def noise(n): i=rng.integers(0,len(NB)-n); return NB[i:i+n].copy()
class Song:
    def __init__(s,T): s.N=int(T*SR); s.dry=np.zeros((s.N,2)); s.wet=np.zeros((s.N,2))
    def add(s,t,x,v=1,pan=0,rev=0.2,hum=True):
        i=int((t+(rng.uniform(-.0035,.0035) if hum else 0))*SR); i=max(0,i)
        if hum: v*=rng.uniform(.92,1.06)
        n=min(len(x),s.N-i)
        if n<=0: return
        l=np.cos((pan+1)*np.pi/4)*1.2; r=np.sin((pan+1)*np.pi/4)*1.2; x=x[:n]*v
        s.dry[i:i+n,0]+=x*l; s.dry[i:i+n,1]+=x*r
        if rev: s.wet[i:i+n,0]+=x*l*rev; s.wet[i:i+n,1]+=x*r*rev
    def mix(s,rt=1.1,bright=5200,pre=.018):
        n=int(rt*1.6*SR); out=s.dry.copy(); t=np.arange(n)/SR
        for c in (0,1):
            ir=lp(rng.standard_normal(n)*np.exp(-t*6.9/rt),bright); ir=hp(ir,180); ir/=np.sqrt(np.sum(ir**2)); d=int(pre*SR)
            L=1<<int(np.ceil(np.log2(s.N+n))); w=np.fft.irfft(np.fft.rfft(s.wet[:,c],L)*np.fft.rfft(ir,L),L)[:s.N]
            out[d:,c]+=w[:s.N-d]
        return out
# ---- instruments ----
C={}
def cache(f):
    def g(*a):
        k=(f.__name__,)+a
        if k not in C: C[k]=f(*a)
        return C[k]
    return g
@cache
def marimba(m,hard=1.0):
    f=mf(m); d=.42*(220/f)**.45; n=int(min(1.4,d*4.5)*SR); t=np.arange(n)/SR
    x=np.sin(2*np.pi*f*t)*np.exp(-t/d)+.34*hard*np.sin(2*np.pi*f*3.93*t)*np.exp(-t/(d*.25))+.16*hard*np.sin(2*np.pi*f*9.6*t)*np.exp(-t/(d*.07))
    k=int(.006*SR); x[:k]+=lp(noise(k),3000)*np.linspace(.5,0,k)*hard; x[:40]*=np.linspace(0,1,40); return x*.8
@cache
def kalimba(m):
    f=mf(m); n=int(1.1*SR); t=np.arange(n)/SR
    x=np.sin(2*np.pi*f*t)*np.exp(-t/.38)+.35*np.sin(2*np.pi*f*2*t+.3)*np.exp(-t/.16)+.16*np.sin(2*np.pi*f*5.4*t)*np.exp(-t/.05); x[:30]*=np.linspace(0,1,30); return x*.6
@cache
def ocarina(m,d):
    f=mf(m); n=int((d+.09)*SR); t=np.arange(n)/SR; vib=1+.006*np.sin(2*np.pi*5.4*t)*np.clip((t-.14)/.2,0,1); sc=1-.03*np.exp(-t/.018)
    ph=2*np.pi*np.cumsum(f*vib*sc)/SR; x=np.sin(ph)+.30*np.sin(2*ph)+.20*np.sin(3*ph)+.08*np.sin(4*ph)+.06*np.sin(5*ph)
    br=hp(lp(noise(n),f*3.5),f*1.2)*(.05+.25*np.exp(-t/.03)); e=np.minimum(1,t/.016)*np.clip((d+.07-t)/.07,0,1)*(.85+.15*np.exp(-t/.12)); return (x*.72+br)*e*.6
def saws(f,n,det,hm,roll,seed=0):
    t=np.arange(n)/SR; x=np.zeros(n)
    for j,dt in enumerate(det):
        p=j*1.7+seed
        for h in range(1,hm+1):
            if f*h*dt>15000: break
            x+=np.sin(2*np.pi*f*h*dt*t+p*h)/h*np.exp(-h*roll)
    return x/len(det)
@cache
def brass(m,d,power):
    f=mf(m); n=int((d+.1)*SR); t=np.arange(n)/SR; hm=int(min(26,11000/f))
    dark=saws(f,n,(1,1.004),hm,.34); brt=saws(f,n,(1,1.004,.9965),hm,.025)
    sw=np.clip(t/.045,0,1)*(.45+.55*np.exp(-t/.16))*power; e=np.minimum(1,t/.022)*np.clip((d+.08-t)/.08,0,1)*(.8+.2*np.exp(-t/.1)); return np.tanh((dark*(1-sw)+brt*sw)*1.5)*e*.62
@cache
def bass(m,d,grit):
    f=mf(m); n=int((d+.05)*SR); t=np.arange(n)/SR; x=np.sin(2*np.pi*f*t)*.9+saws(f,n,(1,1.003),18,.16)*.6
    if grit: x=np.tanh(x*(1+2.6*grit))*.8
    x=lp(x,1100+1500*grit); e=np.minimum(1,t/.006)*np.clip((d+.03-t)/.03,0,1)*(.55+.45*np.exp(-t/.14)); return x*e*.72
@cache
def choir(m,d,vow):
    f=mf(m); n=int((d+.35)*SR); x=np.zeros(n); t=np.arange(n)/SR; w=np.fft.rfftfreq(n,1/SR)
    for dt in (.994,1,1.007): x+=saws(f*dt,n,(1,),40,.0,seed=dt*9)
    F=[(480,90,1),(800,110,.7),(2500,260,.16)] if vow else [(320,80,1),(640,100,.5),(2300,240,.08)]
    g=sum(a*np.exp(-((w-c)/b)**2) for c,b,a in F)+.02; x=np.fft.irfft(np.fft.rfft(x)*g,n); e=np.minimum(1,t/.09)*np.clip((d+.33-t)/.33,0,1); x/=np.abs(x).max()+1e-9; return x*e*.6
@cache
def shout(k):        # a crowd going HOH
    n=int(.42*SR); t=np.arange(n)/SR; w=np.fft.rfftfreq(n,1/SR); x=np.zeros(n)
    for i in range(7):
        f=(98+i*9.3+k*3)*(1+.16*np.exp(-t/.05)-.12*t/.42); x+=(np.cumsum(f)/SR%1)*2-1
    x+=noise(n)*1.6; g=np.exp(-((w-520)/160)**2)+.7*np.exp(-((w-880)/160)**2)+.13*np.exp(-((w-2600)/500)**2); x=np.fft.irfft(np.fft.rfft(x)*g,n); x*=np.minimum(1,t/.014)*np.exp(-t/.13); return x/np.abs(x).max()
def body(f0,f1,tc,d,n):
    t=np.arange(n)/SR; return np.sin(2*np.pi*np.cumsum(f1+(f0-f1)*np.exp(-t/tc))/SR)*np.exp(-t/d)
@cache
def drum(k):
    if k=='dj_b': n=int(.5*SR); x=body(132,68,.03,.17,n)+.25*lp(noise(n),900)*np.exp(-np.arange(n)/SR/.012)
    elif k=='dj_t': n=int(.3*SR); x=.8*body(262,222,.02,.085,n)+.3*body(520,470,.02,.04,n)+.3*lp(noise(n),2600)*np.exp(-np.arange(n)/SR/.01)
    elif k=='dj_s': n=int(.22*SR); x=.35*body(430,390,.01,.05,n)+.6*hp(lp(noise(n),5200),900)*np.exp(-np.arange(n)/SR/.028)
    elif k=='con_h': n=int(.35*SR); x=body(345,322,.02,.12,n)+.2*lp(noise(n),3000)*np.exp(-np.arange(n)/SR/.008)
    elif k=='con_l': n=int(.45*SR); x=body(232,208,.02,.16,n)+.2*lp(noise(n),2400)*np.exp(-np.arange(n)/SR/.008)
    elif k=='taiko': n=int(1.1*SR); x=1.1*body(118,54,.035,.34,n)+.5*body(190,120,.03,.09,n)+.45*lp(noise(n),1500)*np.exp(-np.arange(n)/SR/.018)
    elif k=='tom': n=int(.6*SR); x=body(190,108,.03,.17,n)+.35*lp(noise(n),2600)*np.exp(-np.arange(n)/SR/.014)
    elif k=='stone': n=int(.5*SR); t=np.arange(n)/SR; x=.9*body(180,150,.01,.11,n)+.4*np.sin(2*np.pi*415*t)*np.exp(-t/.05)+.25*np.sin(2*np.pi*1130*t)*np.exp(-t/.022)+.2*noise(n)*np.exp(-t/.004)
    elif k=='shk': n=int(.075*SR); t=np.arange(n)/SR; x=hp(noise(n),6000)*np.minimum(1,t/.018)*np.exp(-t/.022)*.6
    elif k=='clv': n=int(.1*SR); t=np.arange(n)/SR; x=np.sin(2*np.pi*2350*t)*np.exp(-t/.02)*.7
    elif k=='wood': n=int(.12*SR); t=np.arange(n)/SR; x=np.sin(2*np.pi*880*t)*np.exp(-t/.022)+.5*np.sin(2*np.pi*1420*t)*np.exp(-t/.015)
    elif k=='snare': n=int(.24*SR); t=np.arange(n)/SR; x=.5*body(240,186,.01,.06,n)+.75*hp(lp(noise(n),8500),1300)*np.exp(-t/.065)
    elif k=='rim': n=int(.06*SR); t=np.arange(n)/SR; x=hp(noise(n),2200)*np.exp(-t/.009)*.7+.3*np.sin(2*np.pi*1750*t)*np.exp(-t/.012)
    elif k=='hat': n=int(.05*SR); t=np.arange(n)/SR; x=hp(noise(n),7800)*np.exp(-t/.014)*.6
    elif k=='crash': n=int(1.9*SR); t=np.arange(n)/SR; x=hp(noise(n),4200)*np.exp(-t/.5)*.5
    elif k=='gong': n=int(2.6*SR); t=np.arange(n)/SR; x=sum(a*np.sin(2*np.pi*f*t+i)*np.exp(-t/d) for i,(f,a,d) in enumerate([(92,1,.9),(147,.6,.7),(211,.5,.6),(318,.35,.5),(467,.25,.35),(702,.15,.25)]))*.5
    x=x.copy(); x[:16]*=np.linspace(0,1,16); k2=int(.01*SR); x[-k2:]*=np.linspace(1,0,k2); return x
def finish(x,out,lufs=-15.5,br='96k',eq=''):
    x=x/np.abs(x).max()*.9; w=wave.open(out+'.a.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x,-1,1)*32767).astype('<i2').tobytes()); w.close()
    base='highpass=f=34,'+eq+'acompressor=threshold=-20dB:ratio=3:attack=14:release=170:makeup=2'
    def meas(f):
        r=subprocess.run(['ffmpeg','-hide_banner','-i',f,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr; return float(r.split('Integrated loudness:')[1].split('I:')[1].split('LUFS')[0])
    g=0
    for _ in range(4):
        subprocess.run(['ffmpeg','-y','-loglevel','error','-i',out+'.a.wav','-af',f'{base},volume={g}dB,alimiter=limit=0.89:attack=4:release=60:level=disabled',out+'.b.wav'],check=True); g+=lufs-meas(out+'.b.wav')
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',out+'.b.wav','-c:a','libmp3lame','-b:a',br,'-ar','44100',out],check=True); print(out,'LUFS',meas(out),'gain',round(g,1)); os.remove(out+'.a.wav'); os.remove(out+'.b.wav')
