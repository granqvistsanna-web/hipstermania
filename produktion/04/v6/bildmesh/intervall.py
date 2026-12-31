"""Logga exakt vilka rutor som förekommer i kontrollernas bildserier."""
from pathlib import Path
import csv,json,os
src=Path(__file__).parent.resolve()
os.chdir(src)
spans=json.loads(Path('utsnitt.json').read_text())
report=json.loads(Path('Kontroll.json').read_text())
assert len(report)==2
for x,y in zip(*report.values()):
 assert x['range']==y['range']==[0,5284]
 assert x['sha256']==y['sha256'] and x['picture']==y['picture']
with open('../granskning/Intervall.csv') as fp:
 cuts={int(row[0]) for row in list(csv.reader(fp))[1:]}
limits=sorted(cuts|{v for ab in spans for v in ab}|{5285,1224,1261})
assert limits[0]==0
series1=[v for a,b in spans for v in (a-1,a,a+1,b-2,b-1,b)]
series2=[round(j*5284/59) for j in range(60)]
series2.extend([1224,1229,1235,1244,1251,1258,676,740,788,800,812,824,825,865,900,930,1066,1090,1186,1261,1300,1360,2537,2544,3215,3237,3323,3364,3614,3626,3634,3652,3656,3657,4996,5110])
def tc(i):return f'{i//1440:02}:{i//24%60:02}:{i%24:02}'
with open('Intervall.csv','w',encoding='utf-8-sig',newline='') as fp:
 out=csv.writer(fp)
 out.writerow(['Från ruta','Till ruta','Start mm:ss:ff','Sista mm:ss:ff','Bildkälla','Maskinellt avkodad i båda formaten','Bildserie 1 i båda formaten','Bildserie 2 i båda formaten'])
 for a,b in zip(limits,limits[1:]):
  origin='Bildmesh, omtag' if any(x<=a<y for x,y in spans) else 'Granskad sexa'
  def selection(nums):return ' '.join(map(str,sorted({i for i in nums if a<=i<b})))
  out.writerow([a,b-1,tc(a),tc(b-1),origin,'Två gånger',selection(series1),selection(series2)])
print(len(limits)-1,len(set(series1)),len(set(series2)))
