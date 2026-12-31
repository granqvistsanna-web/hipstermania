from pathlib import Path
import csv, json, os, subprocess as sp
os.chdir(Path(__file__).parent)
# Rutor räknas vid 24 b/s. Utpunkt ingår inte.
plan=json.loads(Path('../helfilm-hybrid/slut-johan/klipp.json').read_text())
slices=plan['cuts'][:22]+[2876,3008,3030]+plan['cuts'][22:]
ids=[f'{i:02}' for i in range(1,23)]+['22b','22c','22d','23','24']
stills=[33,114,250,389,502,673,868,1010,1180,1331,1430,1570,1710,1988,2180,2438,2522,2599,2648,2734,2798,2851,2954,3020,3046,3091,3158]
assert all(a<=n<b for a,n,b in zip(slices,stills,slices[1:]))
assert len(slices)==len(ids)+1 and slices[-1]==3184
def refs():
    frames=sorted(stills+[2362])
    sp.run(['ffmpeg','-v','error','-y','-i','../helfilm-flow/emma/Balkongen-Emma-Ingrid.mp4','-vf',"select='"+'+'.join(f'eq(n,{n})' for n in frames)+"',scale=800:450",'-fps_mode','passthrough','-q:v','2','scener/ref%02d.jpg'],check=True)
    for i,n in enumerate(frames,1):
        key='16a' if n==2362 else ids[stills.index(n)]
        Path(f'scener/ref{i:02}.jpg').replace(f'scener/{key}.jpg')
if __name__=='__main__':refs()

spec=json.loads(Path('plan.json').read_text())
rows=[]
for i,k in enumerate(ids):
    for sub in (['16a','16'] if k=='16' else [k]):
        a,b=slices[i:i+2]
        if sub=='16a':b=2383
        if sub=='16':a=2383
        rows.append([sub,a,b,*spec['scenes'][len(rows)]])
assert len(rows)==28 and all(x[2]==y[1] for x,y in zip(rows,rows[1:]))
with open('Klipplista.csv','w',encoding='utf-8-sig',newline='') as f:
    w=csv.writer(f,delimiter=';')
    w.writerow(['Bild','In','Ut exklusive','Flow','Regi'])
    w.writerows(rows)
for t in spec['takes']:
    Path('prompter',t['id']+'.txt').write_text(t['prompt']+'\n')
    for k in (t['a'],t['b']):
        assert Path('poser',k+'.png').exists()
    for k in t['scene']:assert Path('scener',k+'.jpg').is_file()
spec['rows']=rows
spec['clips']=sorted(p.stem for p in Path('klipp').glob('*.mp4'))
Path('plan.js').write_text('const data='+json.dumps(spec,ensure_ascii=False)+';\n')
