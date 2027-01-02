# "Clockwork Colossus": the theme of Old Stillstone (Tikko and the Harvest Grudge). Made for this game, every note from synth.py.
# D minor, 140 BPM. A slow stone march with a clock ticking somewhere inside it... and halfway through, the clock takes over.
from synth import *
BPM=140; S=60/BPM/4; BAR=16*S; T0=2.2; S0=4; LOOP=48
N=dict(C=0,Cs=1,D=2,Eb=3,E=4,F=5,Fs=6,G=7,Gs=8,A=9,Bb=10,B=11)
n=lambda s:N[s[:-1]]+12*(int(s[-1])+1)
sg=Song(T0+(S0+LOOP+1)*BAR+3); at=lambda b,s=0:T0+(b*16+s)*S
CH=dict(Dm=(26,[50,53,57]),Bb=(34,[46,50,53]),Gm=(31,[43,50,58]),A=(33,[45,49,52]),C=(36,[48,52,55]),F=(29,[45,48,53]),Eb=(27,[43,51,58]))
def tick(b,v=.3,both=True):                     # the clock inside the statue
    for s in range(0,16,2): sg.add(at(b,s),drum('wood' if s%4==0 else 'clv'),v*(1 if s%4==0 else .55),-.6 if s%4==0 else .6,.16)
    if both:
        for s in (3,7,11,15): sg.add(at(b,s),drum('rim'),v*.4,.2,.1)
def step(b,v=1):                                # the statue's footsteps
    for s,k,a in [(0,'taiko',1),(0,'stone',.7),(6,'taiko',.55),(8,'taiko',.85),(8,'stone',.5),(14,'tom',.45)]: sg.add(at(b,s),drum(k),.56*a*v,-.08,.2)
def drive(b,fill=False,v=1):
    for s,a in [(0,1),(3,.6),(6,.8),(10,.9),(14,.5)]: sg.add(at(b,s),drum('taiko'),.5*a*v,-.1,.14)
    for s in (4,12): sg.add(at(b,s),drum('snare'),.46*v,.08,.16); sg.add(at(b,s),drum('stone'),.28*v,.2,.12)
    for s in range(16): sg.add(at(b,s),drum('hat'),(.24 if s%4==2 else .12)*v,-.4,.03)
    if fill:
        for i in range(8): sg.add(at(b,8+i),drum('tom' if i%2 else 'snare'),(.2+.045*i)*v,-.5+.14*i,.2)
def low(b,c,v=.56,mode=0):
    r,_=CH[c]
    for s in ([0,3,6,10,14] if mode==0 else range(0,16,2)): sg.add(at(b,s),bass(r+12+(12 if mode and s%8==6 else 0),(2.6 if mode==0 else 1.6)*S,.75 if mode else .5),v*(1 if s%8==0 else .78),0,.03)
    sg.add(at(b),bass(r if r>27 else r+12,7*S,.3),v*.45,0,.03)
def gears(b,c,v=.3,up=12):                      # cogs: two marimbas and a kalimba that mesh, three against four
    _,t=CH[c]; pa=[0,1,2,0,2,1]
    for s in range(16):
        sg.add(at(b,s),marimba(t[pa[s%6]]+up+(12 if s%3==0 else 0),1.3),v*(1.25 if s%3==0 else .7),-.5 if s%2 else .5,.16)
        if s%3==1: sg.add(at(b,s),kalimba(t[pa[(s+2)%6]]+24),v*.5,.7 if s%2 else -.7,.3)
def lead(b0,part,f,v,pan=.08,shift=0,rev=.3):
    for i,bar in enumerate(part):
        for q in bar: p,s,d=q.split(); sg.add(at(b0+i,int(s)),f(n(p)+shift,int(d)*S*.93),v,pan,rev)
horn=lambda m,d:brass(m,d,.72)
CALL=[['D4 0 6','A4 6 4','G4 10 2','F4 12 4'],['E4 0 4','F4 4 2','D4 6 10'],['Bb4 0 6','A4 6 4','G4 10 2','F4 12 4'],['A4 0 12','Cs4 12 4'],
      ['D4 0 6','A4 6 4','C5 10 2','Bb4 12 4'],['A4 0 4','F4 4 4','D4 8 8'],['G4 0 4','Bb4 4 4','D5 8 6','C5 14 2'],['A4 0 8','E4 8 4','Cs4 12 4']]
CC=['Dm','Dm','Bb','A','Dm','F','Gm','A']
ANSW=[['D5 0 3','F5 3 3','A5 6 4','G5 10 2','F5 12 2','E5 14 2'],['F5 0 3','D5 3 3','A4 6 6','D5 12 4'],['Bb5 0 3','A5 3 3','F5 6 4','D5 10 2','F5 12 4'],['E5 0 6','Cs5 6 4','A4 10 6'],
      ['D5 0 3','F5 3 3','A5 6 4','C6 10 2','Bb5 12 2','A5 14 2'],['C6 0 4','A5 4 4','F5 8 8'],['G5 0 3','Bb5 3 3','D6 6 4','Bb5 10 2','G5 12 4'],['A5 0 6','E5 6 4','Cs5 10 6']]
def stop(b):
    for s in (0,4,7):
        for m in (26,38): sg.add(at(b,s),bass(m,1.5*S,.8),.6,0,.02,False)
        for m in (38,45,50,53,57): sg.add(at(b,s),brass(m,1.4*S,.85),.19,(m-48)*.03,.12,False)
        sg.add(at(b,s),drum('taiko'),.75,0,.1,False); sg.add(at(b,s),drum('stone'),.5,.1,.08,False)
    for s in (9,10): sg.add(at(b,s),drum('clv'),.34,-.5 if s==9 else .5,.06,False)
for i in range(8): sg.add(T0-BAR+i*2*S,drum('wood' if i%2==0 else 'clv'),.2+.03*i,-.5 if i%2==0 else .5,.2)      # tick, tock... then it wakes up
for i in range(4): sg.add(T0-BAR+(12+i)*S,drum('tom'),.26+.07*i,-.3+.2*i,.2)
sg.add(at(0),drum('gong'),.45,-.1,.35); sg.add(at(0),drum('crash'),.32,.2,.25)
for i in range(3): step(i); tick(i,.34); low(i,'Dm',.55); gears(i,'Dm',.16+.05*i)
for m in (50,57,62): sg.add(at(0),choir(m,BAR*2.6,1),.16,(m-56)*.05,.5)
stop(3)
b=S0                                            # A: the statue's march, horns low and broad
sg.add(at(b),drum('crash'),.34,-.2,.25); lead(b,CALL,horn,.6)
for i,c in enumerate(CC):
    step(b+i); tick(b+i,.3); low(b+i,c); 
    if i>3: drive(b+i,i==7,.6)
    for m in CH[c][1]: sg.add(at(b+i),choir(m+12,BAR*.98,0),.1,(m-50)*.07,.45)
b+=8                                            # A2: an ocarina answers, the cogs start to turn
lead(b,ANSW,lambda m,d:ocarina(m,d),.52,-.1); lead(b,CALL,horn,.3,.2,-12)
for i,c in enumerate(CC): drive(b+i,i in(3,7)); low(b+i,c,.56); gears(b+i,c,.24); tick(b+i,.2,False)
b+=8                                            # B: everything stops but the clock. Something is moving in there
for i,c in enumerate(['Dm','Dm','Eb','Eb','Bb','Bb','A','A']):
    tick(b+i,.42); gears(b+i,c,.15+.025*i,12 if i<4 else 24); 
    for m in CH[c][1]+[CH[c][1][0]+12]: sg.add(at(b+i),choir(m+12 if m<50 else m,BAR*1.02,1),.17,(m-54)*.06,.5)
    sg.add(at(b+i),bass(CH[c][0]+12,BAR*.6,.4),.55,0,.05); sg.add(at(b+i),drum('taiko'),.55,0,.25)
    if i%2: sg.add(at(b+i,10),drum('stone'),.5,.3,.25); sg.add(at(b+i,13),drum('stone'),.35,-.3,.25)
    if i>3:
        for s in range(16): sg.add(at(b+i,s),drum('snare'),.05+.02*(i-4)+(.05 if s%4==0 else 0),.1,.12)
sg.add(at(b),drum('gong'),.36,.2,.35)
b+=8                                            # C: the clockwork breaks loose
sg.add(at(b),drum('crash'),.42,.2,.3); sg.add(at(b),drum('gong'),.3,-.2,.3)
RUN=[['D5','F5','E5','Cs5','D5','A4','Bb4','G4'],['A4','D5','F5','A5','G5','E5','Cs5','E5']]
for i,c in enumerate(['Dm','Dm','C','C','Bb','Bb','A','A']):
    k=[0,0,-2,-2,-4,-4,-5,-5][i]; low(b+i,c,.6,1); drive(b+i,i in(3,7),1.05)
    for j,p in enumerate(RUN[i%2]): 
        sg.add(at(b+i,j*2),marimba(n(p)+k,1.6),.46,-.35 if j%2 else .35,.18); sg.add(at(b+i,j*2+1),kalimba(n(p)+k+12),.2,.5 if j%2 else -.5,.28)
    for s in (0,3,6,10):
        for m in CH[c][1]: sg.add(at(b+i,s),brass(m+12,1.3*S,.7),.14,(m-50)*.08,.16)
b+=8                                            # D: the march again over the machine
sg.add(at(b),drum('crash'),.42,-.2,.3); lead(b,CALL,horn,.56,-.1); lead(b,CALL,horn,.34,.22,12); lead(b,ANSW,lambda m,d:ocarina(m,d),.28,.35)
for i,c in enumerate(CC):
    low(b+i,c,.6,1); drive(b+i,i in(3,7),1.05); gears(b+i,c,.24); 
    for m in CH[c][1]: sg.add(at(b+i),choir(m+12,BAR*.95,1),.09,(m-50)*.07,.4)
b+=8                                            # E: hammers and ticks, winding up to the stop
for i in range(4):
    for s,k,a in [(0,'taiko',1),(0,'stone',.9),(3,'stone',.7),(4,'tom',.6),(6,'stone',.9),(8,'taiko',.9),(10,'stone',.8),(11,'tom',.7),(12,'taiko',.8),(14,'stone',.9),(15,'tom',.6)]: sg.add(at(b+i,s),drum(k),.64*a,(-.35 if s%4 else .15),.18)
    tick(b+i,.4); 
    if i>1: low(b+i,'Dm',.5,1); gears(b+i,'Dm',.2)
for i in range(3): low(b+4+i,['Bb','Gm','A'][i],.6,1); drive(b+4+i,i==2,1.05); gears(b+4+i,['Bb','Gm','A'][i],.27,12+0*i); lead(b+4+i,[[['D5 0 6','F5 6 6','A5 12 4'],['G5 0 6','Bb5 6 6','D6 12 4'],['Cs6 0 6','A5 6 6','E5 12 4']][i]],horn,.5,.1,-12)
stop(b+7)
b+=8; step(b); tick(b,.34); low(b,'Dm',.55); gears(b,'Dm',.2); sg.add(at(b),drum('crash'),.34,-.2,.25)
x=sg.mix(1.3,4800); finish(x,'clockwork-colossus.mp3',eq='bass=g=-4:f=75,equalizer=f=1000:t=q:w=0.7:g=3,treble=g=5:f=3000,')
print('hit',T0,'start',T0-2.1,'loopStart',at(S0-1,12),'loopEnd',at(S0+LOOP-1,12))
