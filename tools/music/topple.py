from synth import *
BPM=150; S=60/BPM/4; BAR=16*S; T0=2.2; S0=4; LOOP=48
N=dict(C=0,Cs=1,D=2,Ds=3,E=4,F=5,Fs=6,G=7,Gs=8,A=9,Bb=10,B=11)
n=lambda s:N[s[:-1]]+12*(int(s[-1])+1)
sg=Song(T0+(S0+LOOP+1)*BAR+3); at=lambda b,s=0:T0+(b*16+s)*S
RT=dict(Em=28,C=24,D=26,G=31,Am=33,B=35,F=29,E5=28)
TR=dict(Em=[52,55,59],C=[48,52,55],D=[50,54,57],G=[50,55,59],Am=[52,57,60],B=[51,54,59],F=[48,53,57])
RIFF=[[(0,40,2),(3,40,2),(6,41,2),(8,40,2),(11,38,1),(12,40,2),(14,43,2)],[(0,40,2),(3,40,2),(6,46,2),(8,45,2),(10,43,2),(12,41,2),(14,39,2)]]
MEL=[['E4 0 4','B4 4 6','A4 10 2','G4 12 2','A4 14 2'],['B4 0 8','G4 8 2','Fs4 10 2','E4 12 4'],['G4 0 4','C5 4 6','B4 10 2','A4 12 2','G4 14 2'],['A4 0 8','Fs4 8 4','D4 12 4'],
     ['E4 0 4','B4 4 6','C5 10 2','B4 12 2','A4 14 2'],['B4 0 4','D5 4 8','B4 12 4'],['C5 0 3','B4 3 3','A4 6 2','C5 8 3','E5 11 3','D5 14 2'],['Ds5 0 6','B4 6 2','Fs4 8 4','B4 12 4']]
MCH=['Em','Em','C','D','Em','G','Am','B']
def riff(b,i,v=.5,hi=False,shift=0):
    for s,m,d in RIFF[i%2]:
        sg.add(at(b,s),brass(m+shift,d*S*.85,.75),v*.85,-.28,.16); sg.add(at(b,s),brass(m+12+shift,d*S*.85,.6),v*.62,.3,.18)
        if hi: sg.add(at(b,s),brass(m+24+shift,d*S*.7,.6),v*.4,.1,.2)
def pump(b,r,v=.55,grit=.8):
    for s in range(0,16,2): sg.add(at(b,s),bass(r+12+(12 if s in (6,14) else 0),1.7*S,grit),v*(1 if s%4==0 else .78),0,.02)
    sg.add(at(b),bass(r,6*S,.3),v*.5,0,.02); sg.add(at(b,8),bass(r,6*S,.3),v*.45,0,.02)
def war(b,lv=3,fill=False,v=1):
    for s,a in [(0,1),(6,.7),(8,.85),(11,.6),(14,.7)]: sg.add(at(b,s),drum('taiko'),.5*a*v,-.12,.16)
    for s in (4,12): sg.add(at(b,s),drum('snare'),.44*v,.08,.16); sg.add(at(b,s),drum('stone'),.3*v,.2,.14)
    if lv>1:
        for s,a in [(2,.3),(3,.5),(7,.3),(10,.5),(13,.3),(15,.45)]: sg.add(at(b,s),drum('tom'),.44*a*v,.42,.16)
    if lv>2:
        for s in range(16): sg.add(at(b,s),drum('hat'),(.26 if s%4==2 else .13)*v,-.45,.03)
        for s in (1,5,7,9,15): sg.add(at(b,s),drum('rim'),.13*v,.55,.1)
    if fill:
        for i in range(8): sg.add(at(b,8+i),drum('snare' if i%2 else 'tom'),(.24+.045*i)*v,-.5+.14*i,.2)
def mel(b0,part,v=.42,shift=0,pan=.1,pw=.7):
    for i,bar in enumerate(part):
        for q in bar: p,s,d=q.split(); sg.add(at(b0+i,int(s)),brass(n(p)+shift,int(d)*S*.93,pw),v,pan,.28)
def xyl(b,c,v=.3,oct=24):
    t=TR[c]; 
    for s in range(16): sg.add(at(b,s),marimba(t[[0,1,2,1][s%4]]+oct+(12 if s%8>5 else 0),1.4),v*(1.2 if s%4==0 else .8),.5 if s%2 else -.5,.18)
def stop(b):
    for s in (0,3,6):
        for m in (28,40): sg.add(at(b,s),bass(m,1.5*S,.8),.6,0,.02,False)
        for m in (40,47,52,55,59): sg.add(at(b,s),brass(m,1.4*S,.9),.2,(m-50)*.03,.12,False)
        sg.add(at(b,s),drum('taiko'),.75,0,.1,False); sg.add(at(b,s),drum('snare'),.4,0,.08,False); sg.add(at(b,s),shout(0),.3,0,.12,False)
    sg.add(at(b,8),drum('stone'),.5,.1,.06,False); sg.add(at(b,9),drum('stone'),.35,-.1,.06,False)
for i in range(16): sg.add(T0-BAR+i*S,drum('taiko' if i%4==0 else 'tom'),.16+.035*i,-.4+.05*i,.2)      # chest beating into FIGHT!
sg.add(at(0),drum('crash'),.4,.2,.25); sg.add(at(0),drum('gong'),.4,-.1,.3)
for i in range(3): riff(i,i,.5); pump(i,28,.5); war(i,1+i)
stop(3)
b=S0                                     # A: the riff
sg.add(at(b),drum('crash'),.36,-.2,.25)
for i in range(8):
    riff(b+i,i,.52,i>3,0 if i<4 or i>5 else 5); pump(b+i,28 if i<4 or i>5 else 33); war(b+i,3,i in(3,7))
    if i%2==1: sg.add(at(b+i,12),shout(i%3),.34,.2,.25); sg.add(at(b+i,14),shout(1),.28,-.2,.25)
b+=8                                     # A': the General's march
sg.add(at(b),drum('crash'),.36,.2,.25); mel(b,MEL,.6)
for i,c in enumerate(MCH):
    pump(b+i,RT[c],.56); war(b+i,3,i in(3,7))
    for s in (0,3,6,11): 
        for m in TR[c]: sg.add(at(b+i,s),brass(m,1.5*S,.6),.16,(m-54)*.07,.16)
b+=8                                     # B: half time, a choir in the falling dust
for i,c in enumerate(['C','D','Em','Em','C','Am','F','B']):
    for m in TR[c]+[TR[c][0]+12]: sg.add(at(b+i),choir(m+12 if m<58 else m,BAR*1.02,1),.19,(m-56)*.05,.5)
    sg.add(at(b+i),bass(RT[c],BAR*.5,.5),.6,0,.05); sg.add(at(b+i,10),bass(RT[c],3*S,.5),.5,0,.05)
    for s,a in [(0,1),(3,.5),(10,.8)]: sg.add(at(b+i,s),drum('taiko'),.7*a,-.1,.25)
    sg.add(at(b+i,8),drum('snare'),.5,.05,.3); 
    for s in range(0,16,2): sg.add(at(b+i,s),drum('hat'),.17,-.4,.05)
    if i%4==0: sg.add(at(b+i),drum('gong'),.34,.2,.3)
    if i in (3,7): 
        for k in range(8): sg.add(at(b+i,8+k),drum('tom'),.25+.04*k,-.4+.1*k,.2)
    if i>3: xyl(b+i,c,.2)
mel(b,[['G4 0 12','A4 12 4'],['A4 0 12','Fs4 12 4'],['G4 0 8','B4 8 8'],['E4 0 14'],['C5 0 12','B4 12 4'],['A4 0 8','C5 8 8'],['C5 0 8','A4 8 8'],['B4 0 8','Ds5 8 6']],.46,0,-.1,.5)
b+=8                                     # C: the floor gives way, climbing by half steps
for i in range(8):
    k=i//2
    for s in range(16): sg.add(at(b+i,s),marimba(52+k+[0,1,0,-1,0,1,3,1][s%8]+(12 if s>=8 else 0),1.5),.3,-.35 if s%2 else .35,.14)
    pump(b+i,28+k,.54); war(b+i,2+(i>3),i in(3,7))
    for s in ((4,7,12) if i%2==0 else (2,4,7,10,12)):
        for m in (52,55,58): sg.add(at(b+i,s),brass(m+k,1.2*S,.85),.16,(m-55)*.09,.18)
    if i>3:
        for s in range(0,16,1): sg.add(at(b+i,s),drum('snare'),.07+.018*(i-4)+(.06 if s%4==0 else 0),.1,.12)
b+=8                                     # D: the march again, higher, with runs all round it
sg.add(at(b),drum('crash'),.42,-.2,.3); sg.add(at(b),drum('gong'),.3,.2,.3); mel(b,MEL,.55,0,-.12); mel(b,MEL,.36,12,.2,.55)
for i,c in enumerate(MCH):
    pump(b+i,RT[c],.58,.9); war(b+i,3,i in(3,7),1.05); xyl(b+i,c,.3)
    for m in TR[c]: sg.add(at(b+i),choir(m+12,BAR*.95,1),.1,(m-54)*.07,.4)
    if i%2==0: sg.add(at(b+i),shout(2),.34,0,.25)
b+=8                                     # E: drums only, then the riff builds up to the stop
for i in range(4):
    for s,k,a in [(0,'taiko',1),(2,'taiko',.5),(3,'taiko',.8),(6,'taiko',.9),(8,'stone',.9),(10,'taiko',.8),(11,'tom',.7),(12,'stone',.9),(13,'tom',.6),(14,'taiko',.8),(15,'tom',.7)]: sg.add(at(b+i,s),drum(k),.68*a,(-.4 if k=='tom' else .3 if k=='stone' else 0),.2)
    for s in (4,12) if i%2==0 else (4,10,12): sg.add(at(b+i,s),shout(i%3),.48,(-.3 if s==4 else .3),.3)
    for s in range(0,16,2): sg.add(at(b+i,s),drum('hat'),.16,-.4,.03)
    if i>1: pump(b+i,28,.4)
for i in range(3): riff(b+4+i,i,.5+.03*i,True); pump(b+4+i,28,.58,.9); war(b+4+i,3,i==2)
stop(b+7)
b+=8; riff(b,0); pump(b,28); war(b,3)
x=sg.mix(1.25,4800); finish(x,'temple-topple.mp3',eq='bass=g=-4:f=75,equalizer=f=1000:t=q:w=0.7:g=3,treble=g=5:f=3000,')
print('hit',T0,'start',T0-2.1,'loopStart',at(S0-1,12),'loopEnd',at(S0+LOOP-1,12))
