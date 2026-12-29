"""Replikgränser i hela rutor. | är avsiktlig radbrytning."""
from pathlib import Path
import math
src=Path('../../../../renders/kontroll6/fore/Toalettkon-v6.srt')
def time(s):
 h,m,s=map(float,s.replace(',','.').split(':'))
 return round((3600*h+60*m+s)*24)
def fmt(f):
 m,s=divmod(round(f*1000/24),60000)
 return f'00:{m:02}:{s//1000:02},{s%1000:03}'
cues={}
for block in src.read_text().strip().split('\n\n'):
 i,t,*s=block.splitlines()
 cues[int(i)]=[*map(time,t.split(' --> ')),' '.join(s)]
lines={
2:'Femtiofem kronor för|en utspädd Norrlands?',
4:'Eh, du köpte en tröja|för niohundra i torsdags.',
5:'Ja, men det var|en investering.',
7:'Asså, var du tvungen att gilla|hans svar på min kommentar?',
9:'När Majas kille skrev|”Tråkigt att du känner så”.',
11:'När jag skrev att det|var problematiskt',
12:'att de hade bokat fyra indieband|och inte en enda tjej.',
13:'Men jag gillar den|ju ironiskt.',14:'Det var ju|konstigt skrivet.',15:'Alltså, på ett|roligt sätt typ.',
17:'Även det jättelånga|om att du saknade',18:'en intersektionell analys.',
19:'Jag hade 86 likes|och han hade en.',20:'Från dig,|min bästa kompis.',
22:'Ja, men jag kan|ta bort den.',
23:'Hörde du förresten att han sa|att han röstade',24:'på Folkpartiet för att han gillar|satsningar på skolan?',
25:'Och när han kallade sig|socialliberal.',
27:'Man får inte ha skägg|och vara socialliberal.',
28:'Det är typ kulturell|appropriering av vänstern.',
29:'Och hon som röstar på Fi|i EU-valet.',
30:'Hur ligger man ens|med varandra efter det?',
31:'Ja, det värsta är att de ligger|säkert jättebra med varandra.',
33:'Eh, har det varit låst|där hela tiden?',
35:'Hur lång tid tar det|att dra en lina?',
36:'Hallå?! Vissa av oss|känner faktiskt',37:'basisten i bandet|som spelar snart.',
41:'Tänk om det är typ|en överdos?',
43:'Det var jättemycket ångest|i luften under förbandet.',
46:'Vi vill bara veta|om du lever.',
48:'Det är någon där inne|som inte svarar.',
49:'Jag läser på andra terminen|av sjuksköterskeutbildningen.',
50:'Ja, det är helt låst.|Har du en hårnål?',
51:'Ehm, jag har en halv påse|mandlar och…',
52:'Försvarets läppbalsam?',
53:'Jag har ett sånt här|plastkort!',
54:'Genialt. Emma, håll min öl.',
57:'Vi behöver inte din|mansplaining nu.',
58:'Jag hör ingenting.|Det är helt tyst!',
59:'Herregud, vi måste rädda|den här personen!',
60:'Nej, ni behöver inte|försöka bryta er in där.',
61:'Låset hakade sig|för en timme sen.',
63:'Vi… vi trodde att|någon hade kollapsat.',
65:'Använd de andra toaletterna.',
66:'Eh, var har ni fått|ölen ifrån?',
68:'Ja, vi säljer inte|SLOTS på burk.',
71:'Men vi försökte ju|hjälpa någon?',
73:'Alltså, det hade faktiskt kunnat|ligga en död människa där inne.',
75:'Och då hade vi varit de enda|som gjorde någonting.'
}
for i,s in lines.items():cues[i][2]=s
for i,b in {1:217,8:825,11:986,17:1362,21:1591,22:1640,23:1712,30:2195,31:2274,37:2749,43:3053,44:3082,48:3312,49:3393,55:3787,59:4172,71:4985,72:5009}.items():
 if cues[i+1][0]==cues[i][1]:cues[i+1][0]=b
 cues[i][1]=b
# Retain the hesitation before the second half of a line.
for k,b,a,c in [(7,735,'Asså, var du tvungen','att gilla hans svar|på min kommentar?'),(50,3439,'Ja, det är helt låst.','Har du en hårnål?'),(56,3904,'Du måste vinkla det uppåt!','Nej, mer uppåt!'),(73,5052,'Alltså, det hade faktiskt kunnat','ligga en död människa där inne.')]:
 start,end,_=cues[k];cues[k]=[start,b,a];cues[k+.5]=[b,end,c]
out=[];last=0
for j,(k,(a,b,s)) in enumerate(sorted(cues.items()),1):
 assert last<=a<b,(k,last,a,b)
 last=b
 cps=len(s)*24/(b-a)
 if cps>18:print(k,a,b,round(cps,1),s)
 out.append(f'{j}\n{fmt(a)} --> {fmt(b)}\n'+s.replace('|','\n')+'\n')
Path('Toalettkon-v6.srt').write_text('\n'.join(out))
