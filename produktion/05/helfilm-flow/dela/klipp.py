"""Två klippningar av Balkongen. Alla slutpunkter är exklusiva vid 24 b/s."""
import json, os
from pathlib import Path

here = Path(__file__).resolve().parent
cache = Path(os.environ["D"]).resolve()
def read(name): return json.loads((cache / name).read_text())
v5 = read("v5.json")
# I omtag 5 är ett dialognummer knutet till var och en av de nya tagningarna.
assert [row[1] for row in v5['rows'] if len(row)>1 and not row[2]]==['11','17','19','32','39b','46']
assert v5['cuts'][1:]==[72,184,521,587,733,1391,1460,1614,1787,1847,1948,2332,2524,2728,3122,3242,3324,3384,3480,3552,3584,3668,3824,3846,3880,3927,4071]
assert v5["rows"][4000][1:] and v5["rows"][4000][1]=='46'
# Vi klipper på ljudklockan. Varje intervall får ett eget id, så att båda
# versionerna kan dela videoström utan ytterligare komprimering.
# id, scen, första/sista ruta i omtag 5. Källan till glöden är bild 32–49.
clips=[
 [ 1, 1,  72,  90],
 [ 2, 2,  90, 177],
 [ 3, 3, 184, 517],
 [ 4, 4, 521, 577],
 [ 5, 5, 587, 728],
 [ 6, 6, 733,1391],
 [ 7, 7,1391,1456],
 [ 8, 8,1460,1520],
 [81, 8,1520,1610],
 [ 9, 9,1614,1749],
 [10,10,1807,1847],
 [11,11,1847,1948],
 [12,12,1948,2321],
 [13,13,2332,2524],
 [14,14,2524,2728],
 [15,15,2728,3120],
 [16,16,3122,3242],
 [17,17,3242,3324],
 [18,18,3324,3384],
 [19,19,3384,3480],
 [20,20,3480,3552],
 [21,21,3552,3584],
 [22,22,3584,3668],
 [23,23,3668,3824],
 [24,24,3824,3846],
 [25,25,3846,3880],
 [26,26,3880,3927],
 [27,27,3927,4000],
 [28, 2,4000,4096]
]
# "Han repar" följs direkt av att Johan öppnar dörren i kortfilmen.
films={"Balkongen":[row[0] for row in clips],"Kort":[1,2,3,4,81,*range(17,29)]}
def playlist(name):
    for k in films[name]:yield next(r for r in clips if r[0]==k)
if __name__=="__main__":
    for name in films:
        total=sum(b-a for _,_,a,b in playlist(name))
        print(name,total,round(total/24,3))
    (cache/'klipp.json').write_text(json.dumps(dict(clips=clips,films=films)))
