import numpy as np, sys, wave
SR=44100; DUR=float(sys.argv[2]); BEAT=float(sys.argv[3]); OFF=float(sys.argv[4]); cuts=[float(x) for x in sys.argv[5].split(',')]
n=int(SR*DUR); L=np.zeros(n); R=np.zeros(n); rng=np.random.default_rng(7)
def add(sig,t0,pan=0.0,g=1.0):
    i=int(t0*SR); 
    if i<0 or i>=n: return
    s=sig[:n-i]*g; L[i:i+len(s)]+=s*(1-max(pan,0)); R[i:i+len(s)]+=s*(1+min(pan,0))
def tt(d): return np.arange(int(d*SR))/SR
def kick(): t=tt(.32); f=45+110*np.exp(-t*28); ph=2*np.pi*np.cumsum(f)/SR; return np.sin(ph)*np.exp(-t*9)
def hat(): t=tt(.07); x=rng.standard_normal(len(t)); x=np.diff(x,prepend=0); return x*np.exp(-t*70)*.35
def clap(): t=tt(.18); x=rng.standard_normal(len(t)); x=np.diff(x,prepend=0)*.6; return x*np.exp(-t*22)*.5
def tone(f,d,att=.01,rel=.25,harm=(1,.35,.15)):
    t=tt(d); s=sum(a*np.sin(2*np.pi*f*(k+1)*t) for k,a in enumerate(harm)); e=np.minimum(t/att,1)*np.exp(-t*1.2); e*=np.minimum((d-t)/rel,1); return s*e
def whoosh(d=.7):
    t=tt(d); x=rng.standard_normal(len(t)); y=np.zeros_like(x); a=0.0
    for i in range(len(x)):  # lowpass sweep upward
        c=0.01+0.45*(t[i]/d)**2; a+=c*(x[i]-a); y[i]=a
    return y*(t/d)**1.5*np.exp(-((t-d)/ (d*.5))**2*0)*1.6*np.minimum((d-t)/.05,1)
SHIFT=float(sys.argv[6]) if len(sys.argv)>6 else 0
midi=lambda m:440*2**((m+SHIFT-69)/12)
prog=[(57,[60,64,69]),(53,[57,60,65]),(48,[55,60,64]),(55,[59,62,67])]  # Am F C G
beats=int((DUR-OFF)/BEAT)
for b in range(beats):
    t0=OFF+b*BEAT; bar=b//4; root,ch=prog[bar%4]; pos=b%4
    add(kick(),t0,0,.95) if pos in (0,2) or (pos==3 and bar%2==1 and False) else None
    if pos in (1,3): add(clap(),t0,0,.6)
    add(hat(),t0+BEAT/2,.25,.7)
    if pos==0:
        for k,m in enumerate(ch): add(tone(midi(m),BEAT*4,.08,.5,(1,.3,.1)),t0,(-.3,0,.3)[k],.16)
    add(tone(midi(root-12),BEAT*.9,.01,.12,(1,.5,.2)),t0,0,.34 if pos in (0,2) else .22)
    if pos in (0,2) and b>=4:  # simple arp
        for k,m in enumerate(ch+[ch[0]+12]): add(tone(midi(m+12),.25,.005,.1,(1,.2)),t0+k*BEAT/4*1.0,.4,.09)
for c in cuts: add(whoosh(.7),max(c-.65,0),0,.22)
# master
env=np.ones(n); fi=int(.4*SR); fo=int(1.2*SR); env[:fi]=np.linspace(0,1,fi); env[-fo:]=np.linspace(1,0,fo)
L*=env; R*=env; peak=max(abs(L).max(),abs(R).max()); L/=peak; R/=peak
st=(np.stack([L,R],1)*0.85*32767).astype(np.int16)
w=wave.open(sys.argv[1],'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(st.tobytes()); w.close(); print('ok')
