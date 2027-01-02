from synth import *
BPM=128; S=60/BPM/4; BAR=16*S; T0=2.2; S0=4; LOOP=40
N=dict(C=0,Cs=1,D=2,Eb=3,E=4,F=5,Fs=6,G=7,Ab=8,A=9,Bb=10,B=11)
n=lambda s:N[s[:-1]]+12*(int(s[-1])+1)
sg=Song(T0+(S0+LOOP+1)*BAR+2.5); at=lambda b,s=0:T0+(b*16+s)*S
CH=dict(Dm=(38,[50,57,62,65,69]),Bb=(34,[46,53,58,62,65]),C=(36,[48,55,60,64,67]),F=(41,[53,57,60,65,69]),Gm=(43,[50,55,58,62,67]),A=(33,[49,52,57,61,64]))
L_A=[['A4 0 3','D5 3 3','F5 6 2','E5 8 3','D5 11 3','C5 14 2'],['D5 0 6','A4 8 2','C5 10 2','D5 12 4'],['F5 0 3','D5 3 3','Bb4 6 2','D5 8 3','F5 11 3','G5 14 2'],['E5 0 6','C5 8 2','D5 10 2','E5 12 4'],
     ['A5 0 3','F5 3 3','D5 6 2','F5 8 3','A5 11 3','G5 14 2'],['F5 0 6','C5 8 2','F5 10 2','A5 12 4'],['Bb5 0 3','A5 3 3','G5 6 2','F5 8 3','E5 11 3','D5 14 2'],['Cs5 0 3','E5 3 3','A5 6 2','G5 8 2','E5 10 2','Cs5 12 4']]
L_B=[['D5 0 4','F5 4 4','Bb5 8 6','A5 14 2'],['G5 0 8','E5 8 4','G5 12 4'],['A5 0 12','F5 12 2','G5 14 2'],['A5 0 4','D5 4 12'],['D5 0 4','F5 4 4','D6 8 6','C6 14 2'],['Bb5 0 4','G5 4 4','E5 8 4','C6 12 4'],['A5 0 8','C6 8 8'],['Cs6 0 4','A5 4 4','E5 8 4']]
def lead(b0,part,v=.5,inst='oc',shift=0,pan=.05,rev=.35):
    for i,bar in enumerate(part):
        for q in bar:
            p,s,d=q.split(); m=n(p)+shift; x=ocarina(m,int(d)*S*.92) if inst=='oc' else marimba(m,1.2) if inst=='ma' else kalimba(m); sg.add(at(b0+i,int(s)),x,v,pan,rev)
def osti(b,ch,v=.34,hi=True):      # two marimbas that interlock: 3-3-2 accents
    _,c=CH[ch]
    pa=[0,2,1,3,2,1,4,2,0,2,1,3,2,4,1,2]
    for s in range(16):
        acc=1.25 if s in (0,3,6,8,11,14) else .7
        sg.add(at(b,s),marimba(c[pa[s]]+(12 if s%2 else 0)),v*acc,-.45 if s%2==0 else .45,.18)
        if hi and s in (2,5,7,10,13,15): sg.add(at(b,s),kalimba(c[(pa[s]+2)%5]+24),v*.3,.65,.35)
def bas(b,ch,v=.62,busy=False):
    r=CH[ch][0]; 
    for s,d,o in ([(0,2.5,0),(3,2.5,0),(6,1.8,12),(8,2.5,0),(11,2.5,7),(14,1.8,12)] if busy else [(0,2.8,0),(3,2.4,0),(6,3,7),(11,2.4,0),(14,1.8,12)]): sg.add(at(b,s),bass(r+o,d*S,0.1),v*(1 if s in(0,6) else .85),0,.04)
def perc(b,lv=3,fill=False,v=1):
    for s,k,a in [(0,'dj_b',1),(3,'dj_t',.6),(4,'dj_s',.55),(6,'dj_t',.65),(7,'dj_b',.75),(10,'dj_b',.9),(12,'dj_s',.75),(13,'dj_t',.5),(14,'dj_t',.6)]: sg.add(at(b,s),drum(k),.62*a*v,-.1,.14)
    if lv>1:
        for s,k,a in [(2,'con_h',.5),(5,'con_h',.35),(8,'con_l',.55),(9,'con_l',.35),(11,'con_h',.5),(15,'con_l',.45)]: sg.add(at(b,s),drum(k),.42*a*v,.4,.16)
    if lv>2:
        for s in range(16): sg.add(at(b,s),drum('shk'),(.55 if s%4==2 else .28)*v,-.55,.05)
        for s in ((0,6,12) if b%2==0 else (4,8)): sg.add(at(b,s),drum('clv'),.22*v,.6,.25)
    if fill:
        for i,s in enumerate([8,9,10,11,12,13,14,15]): sg.add(at(b,s),drum(['con_h','con_h','con_l','con_h','tom','con_l','tom','tom'][i]),(.35+.05*i)*v,-.5+.14*i,.2)
def stop(b):        # stop-time bar: three unison hits, then a breath (the loop jumps inside that breath)
    for s in (0,3,6):
        for m in (33,45): sg.add(at(b,s),bass(m,1.6*S,.15),.6,0,.03,False)
        for m in (57,61,64,69): sg.add(at(b,s),marimba(m,1.3),.34,(m-63)*.05,.1,False)
        sg.add(at(b,s),drum('stone'),.6,0,.1,False); sg.add(at(b,s),drum('dj_b'),.6,0,.05,False)
    for s in (8,9): sg.add(at(b,s),drum('dj_s'),.35,.2,.08,False)
# pick-up: hand drums rolling in, band hits on FIGHT!
for i in range(16):
    k=['con_l','con_h','dj_t','con_h'][i%4]; sg.add(T0-BAR+i*S,drum(k),.16+.03*i,(-.5 if i%2 else .5),.2)
sg.add(at(0),drum('crash'),.3,.2,.2)
b=0
for i in range(3): osti(b+i,'Dm',.34,i>0); perc(b+i,1+i); bas(b+i,'Dm',.5); 
for s in (0,8): sg.add(at(0,s),drum('stone'),.6,0,.2)
stop(3)
A=['Dm','Dm','Bb','C','Dm','F','Gm','A']; BB=['Bb','C','Dm','Dm','Bb','C','F','A']
def sect(b0,chs,busy=False,v=.34):
    for i,c in enumerate(chs): osti(b0+i,c,v,True); bas(b0+i,c,.62,busy); perc(b0+i,3,i%8==7 or i%8==3)
b=S0                                     # A
sect(b,A); lead(b,L_A,.6); sg.add(at(b),drum('crash'),.3,-.2,.2)
b+=8                                     # A' : marimba doubles, kalimba answers
sect(b,A,True); lead(b,L_A,.52); lead(b,L_A,.3,'ma',0,-.3,.2); lead(b+4,L_A[4:],.2,'oc',-12,-.3)
for i,r in enumerate([[74,77,81,77],[76,79,84,79],[77,81,84,89]]):
    for j,m in enumerate(r): sg.add(at(b+1+i*2,8+j*2),kalimba(m+12),.28,.5,.4)
sg.add(at(b),drum('crash'),.26,.3,.2)
b+=8                                     # B: open, singing
for i,c in enumerate(BB):
    osti(b+i,c,.24,False); bas(b+i,c,.58); perc(b+i,2 if i<4 else 3,i==7,.85)
    for m in CH[c][1][1:4]: sg.add(at(b+i),choir(m,BAR*.95,0),.13,(m-60)*.06,.5)
lead(b,L_B,.58); lead(b+4,L_B[4:],.24,'ka',12,.4)
b+=8                                     # C: drums and marimba talk to each other, then climb
RF=[(0,62),(2,62),(3,65),(6,67),(8,69),(10,67),(11,65),(14,62)]
for i in range(4):
    perc(b+i,3,False,1.1); sg.add(at(b+i),drum('taiko'),.5,0,.25)
    if i%2==0:
        for s,m in RF:
            for o in (0,12): sg.add(at(b+i,s),marimba(m+o-(2 if i==2 and s>7 else 0),1.3),.36,-.2+.03*o,.2)
        for s,_ in RF: sg.add(at(b+i,s),bass(38,1.5*S,.1),.45,0,.03)
    else:
        for s,k in [(0,'stone'),(2,'stone'),(3,'tom'),(6,'stone'),(8,'tom'),(9,'con_h'),(10,'stone'),(11,'tom'),(12,'tom'),(14,'stone')]: sg.add(at(b+i,s),drum(k),.5,(-.4 if k=='tom' else .4),.25)
UP=['Dm','C','Bb','A']
for i,c in enumerate(UP):
    bas(b+4+i,c,.6,True); perc(b+4+i,3,i==3); c5=CH[c][1]
    for s in range(16): sg.add(at(b+4+i,s),marimba(c5[[0,1,2,3,4,3,2,1][s%8]]+(12 if s>7 else 0)+(12 if i>1 else 0),1+.1*i),.26+.03*i,-.5+s/16,.2)
    for m in c5[2:5]: sg.add(at(b+4+i),brass(m,BAR*.9,.25+.1*i),.07+.03*i,0,.35)
b+=8                                     # A'': everyone
sect(b,A[:7],True,.32); lead(b,L_A[:7],.56); lead(b,L_A[:7],.26,'ma',12,.3,.2); sg.add(at(b),drum('crash'),.32,-.2,.2)
CT=[['D4 0 8','F4 8 8'],['A4 0 8','G4 8 4','F4 12 4'],['D4 0 8','Bb4 8 8'],['G4 0 8','E4 8 8'],['F4 0 8','A4 8 8'],['C5 0 8','A4 8 8'],['Bb4 0 8','D5 8 8']]
for i,bar in enumerate(CT):
    for q in bar: p,s,d=q.split(); sg.add(at(b+i,int(s)),brass(n(p),int(d)*S*.9,.35),.17,-.35,.3)
stop(b+7)
b+=8; osti(b,'Dm'); perc(b,3); bas(b,'Dm')
x=sg.mix(.9,5600); finish(x,'ruin-rumble.mp3',eq='equalizer=f=1900:t=q:w=0.8:g=4.5,treble=g=6:f=3200,')
ls=at(S0-1,12); print('hit',T0,'start',T0-2.1,'loopStart',ls,'loopEnd',at(S0+LOOP-1,12),'bars',LOOP)
