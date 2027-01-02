"""Egna granskningsanteckningar knutna till de tre faktiska bildparen.
Läs enbart färdiga underlag. Spara filernas kontrollsummor för återkontroll."""
from pathlib import Path
import numpy as np,json
from leverera_v29 import digest
from korprov_v29 import compare
from montage_v21 import safe
date='2027-01-02'
root='prov/Lovisa-v07/'
def codes(paths):
 return {str(f):digest(f) for f in paths}
figure=codes([root+name for name in ['Lovisa.png','Lovisa-utan-ansikte.png','Huvud-01.png','Reglage.json','Armar.npz','Vrist.npz']]+sorted(Path(root,'Tyg').glob('*.png')))
files=['kod/leopard-v26.cjs','kod/parkas-v27.cjs','kod/vrist_v27.py','kod/rollspelsdata_v25.py','kod/armprov_v28.py','kod/kanter_v28.py','../../../../character-look.json']
def make(current,passno,observations,outcome):
 key=f'L{passno}-v{current}'
 spec=json.loads(Path('prov',key,'tid.json').read_text())
 assert spec==dict(start=2930,out=3389,A='v26',B=f'v{current}')
 plays=compare(key)
 form=min(current,28)
 script=files+[f'kod/figur_lovisa_v{form}.py',f'kod/rollbyte_v{current}.py']
 setup=codes(script)
 clip=codes([f'prov/{key}/A-v26.mp4',f'prov/{key}/B-v{current}.mp4',f'prov/v{current}/13.mp4',f'prov/v{current}/14.mp4',f'prov/v{current}/Kostymbyxorna-004-v{current}.mp4'])
 m=np.loadtxt(f'kontroll/tyg-v{current}.csv',delimiter=',',skiprows=1)
 for o in observations:
  o['bevis']=codes(['kontroll/'+p for p in o['bevis']])
 return dict(reviewer='self',date=date,omgang=passno-2,prov=key,uppstallning=setup,film=clip,intervall=spec,spelningar=plays,
             minsta_korrelation_mot_start=round(m[:,1:5].min(),6),minsta_korrelation_mellan_rutor=round(m[:,5:9].min(),6),
             bildpar=f'kontroll/steg-{key}.csv',observationer=observations,beslut=outcome)
def save():
 tests=[
  make(27,3,[
   dict(tid='02:05,833',ruta=3020,fokus='Placering',iakttagelse='I v26 ser två jämna ljusa snedstreck ut att ligga över handlederna. Även det första tygprovet når för långt över skjortan på bildens högra sida.',atgard='Fäll in fickorna och tona ut vecket mot ändarna. Lägg samma flanell i skjorta och ärmslut.',bevis=['ursprung-v27-klader.png','hand-v27a.png','hand-v27c.png','fickor-v27.jpg']),
   dict(tid='02:07,458',ruta=3059,fokus='Ärm',iakttagelse='Leopardtrycket ändrar form en aning i armbågsvecket under lutningen. Minsta korrelation mot första provet är 0,9586. Målet är över 0,96.',atgard='Förankra trycket tätare vid överarm och armbåge. Upprepa mätningen på de fyra tygpartierna i MP4.',bevis=['tyg-v27.csv','spel-L3-v27-1.jpg'])
   ],'Behåll materialet i nästa prov och justera följsamheten. Avstå från export av v27.'),
  make(28,4,[
   dict(tid='02:07,417',ruta=3058,fokus='Följsamhet',iakttagelse='Trycket följer ärmens böjning med högre lägstavärde än i v26. Fingrarna stannar inne i fickorna.',atgard='Behåll förankringen under båda tagningarna.',bevis=['plagg-v28.jpg','tyg-v28.csv','spel-L4-v28-1.jpg']),
   dict(tid='02:05,833',ruta=3020,fokus='Vrist',iakttagelse='Ingrids vänstra vrist i bild är fortfarande bar i första textrutan. Den andra foten har redan bytt kläder.',atgard='För den sista kanten förbi båda sulorna i ruta 3020. Behåll textrutan, kroppens rörelse och skornas läge.',bevis=['vrist-byte-v28.jpg','kanter-v28.png','kanter-v28.csv'])
   ],'Korrigera slutfasen innan leverans.'),
  make(29,5,[
   dict(tid='02:05,833',ruta=3020,fokus='Samspel med repliken',iakttagelse='Båda vrister är mörka i första rutan av frågan. I lutningen fortsätter båda händerna ner i fickorna. I helbild går det att skilja jeansfåll från skjortfåll.',atgard='Behåll klädbytet och de smala, dämpade ficköppningarna.',bevis=['forvandling-v29.jpg','vrist-byte-v29.jpg','kanter-v29.png','armveck-v29.png','spel-L5-v29-1.jpg']),
   dict(tid='02:09,083',ruta=3098,fokus='Närbild',iakttagelse='Skjortkragen ligger bakom flätorna. Ansikte, örhängen och blick fungerar genom klippgränsen. Tryckets läge är stilla under förhandlingen.',atgard='Behåll låst kropp. Ingen extra gest inför Emmas svar.',bevis=['krage-v29.jpg','oronkontakt-v29.jpg','plagg-nara-v29.jpg','lasning-v29-mp4.csv']),
   dict(tid='02:17,708',ruta=3305,fokus='Blinkning',iakttagelse='Parkasen går tillbaka till Ingrids blå jacka före ögonen öppnas. Bara en mun syns genom hela bytet.',atgard='Behåll sex rutor för återgången.',bevis=['ater-v29.jpg'])
   ],'Välj v29. Behåll v26 orörd som tidigare jämförelse.')]
 assert tests[0]['minsta_korrelation_mot_start']<.96<tests[2]['minsta_korrelation_mot_start']
 assert tests[2]['minsta_korrelation_mellan_rutor']>.99
 out=Path('kontroll/klader-v29.json')
 info=dict(reviewer='self',datum=date,figur=figure,visning='Stående 360 × 640 med text, två ordningar i normal fart följda av halvfart och mätning i full upplösning.',omgangar=tests)
 buf=json.dumps(info,ensure_ascii=False,indent=2)+'\n'
 if out.exists():assert out.read_text()==buf
 else:safe(out).write_text(buf)
 print(len(tests),'omgångar,',sum(len(t['spelningar']) for t in tests),'visningar')
if __name__=='__main__':save()
