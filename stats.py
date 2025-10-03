import random

att=int(input("hur många attacker har du? "))
tohit=int(input("vad är din to hit? "))
towound=int(input("vad är din to wound? "))
rend=int(input("vad är din rend? "))
dam=int(input('Vad är din damage?'))
save=int(input('Vad är din mostastådares save? '))
ward=int(input('Vad är din mostastådares ward save? '))
critmortal=str(input("har du crit mortal? [ja/nej] "))
autowound=str(input("har du auto wound? [ja/nej] "))
crit2hit=str(input("har du crit 2hits? [ja/nej] "))
roll1m=0
if tohit==2:
    tohitout=5
if tohit==3:
    tohitout=4
if tohit==4:
    tohitout=3
if tohit==5:
    tohitout=2
if tohit==6:
    tohitout=1

if towound==2:
   towoundout=5
if towound==3:
    towoundout=4
if towound==4:
    towoundout=3
if towound==5:
    towoundout=2
if towound==6:
    towoundout=1

if save==2:
   saveout=5
if save==3:
    saveout=4
if save==4:
    saveout=3
if save==5:
    saveout=2
if save==6:
    saveout=1
if ward!=2 or 3 or 4 or 5 or 6:
    wardout=0
if ward==2:
   wardout=5
if ward==3:
    wardout=4
if ward==4:
    wardout=3
if ward==5:
    wardout=2
if ward==6:
    wardout=1

if critmortal and autowound and crit2hit != "ja":
    roll1=att/6*tohitout
    roll2=roll1/6*towoundout
    save1=(roll2-roll2/6*saveout)*dam
    print("Du kommer göra så här mycket skada",save1)
elif critmortal == "ja":
     roll1=att/6*tohitout-1
     roll1m=att/6
     roll2=roll1/6*towoundout
     save1=(roll2/6*saveout+roll1m)*dam
     print("Du kommer göra så här mycket skada",save1)
elif autowound == "ja": 
    roll1=att/6*tohitout
    roll1a=att/6
    roll2=roll1/6*towoundout+roll1a
    save1=(roll2-roll2/6*saveout)*dam
    print("Du kommer göra så här mycket skada",save1)
elif crit2hit == 'ja':
    roll1=att/6*tohitout
    explohit=att/6
    roll2=(roll1+explohit)/6*towoundout
    save1=(roll2-roll2/6*saveout)*dam
    print("Du kommer göra så här mycket skada",save1)
    

