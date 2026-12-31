from PIL import Image,ImageDraw
from pathlib import Path
import sys,json
w=Path(sys.argv[1])
for role in ['e','i']:
 id='duo-'+role+'-2'
 d=Path(__file__).parent/'review'/role
 d.mkdir(parents=True,exist_ok=True)
 worksheet=json.load(open(next((Path('.rig-hero/reviews/rigs')/id).rglob('worksheet.json'))))
 frames=[[round(c['inspectAt']*24) for c in r['checks'][1:]] for r in worksheet['rounds']]
 for j,nums in enumerate(frames):
  out=Image.new('RGB',(1260,3*(360 if j==2 else 240)),'#f9e8d2')
  for k,clip in enumerate(['wave','point','peace']):
   n=nums[k]
   times=[n-1,n,n+1,25,42] if j==0 else [n-2,n-1,n,n+1,n+2] if j==1 else [70,71,0,1,2]
   for l,f in enumerate(times):
    a=Image.open(w/id/clip/'frames'/f'{f%72}.png')
    if j<2:a=a.crop((33,27,618,584)).resize((252,240))
    else:a=a.resize((240,360))
    x=l*252;y=k*a.height
    out.paste(a,(x,y),a)
    ImageDraw.Draw(out).text((x+3,y+1),str(f%72),fill='#4e232d',font_size=14)
  out.save(d/f'round{j+1}.png')
