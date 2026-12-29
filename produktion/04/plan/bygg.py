"""Generate an offline prompt picker from the shot plan and saved short edit."""
import base64
import json
import subprocess
from pathlib import Path

here = Path(__file__).resolve().parent
cut = here.parent/'v4/kort'
source = (here/'ANIMATIONSPLAN.md').read_text()
timing = json.loads((cut/'tider.json').read_text())
common = source.split('## Gemensam instruktion\n\n')[1].split('\n## ')[0].strip()
final = source.split('## Slutmontering\n\n')[1].strip()
speakers = {'I':'Ingrid', 'E':'Emma', 'V':'Vakten', 'G':'Killen i jeansjacka',
            'B':'Tjejen i basker', 'K':'Tjejen i keps'}

def speaker(frame):
    for start, end in timing['shortEdit']['parts']:
        if frame < end-start:
            source_frame = frame+start
            for v in timing['shortEdit']['voices'] + timing['voices']:
                if v['f'] <= source_frame < v['end']:
                    return speakers[v['who']]
            break
        frame -= end-start
    raise ValueError('Repliken saknar talare')

shots = []
cursor = 380
for line in source.splitlines():
    if not line.startswith('| 4'):
        continue
    ident, span, name, acting, check = (v.strip() for v in line.strip('|').split('|'))
    first, last = map(int, span.split('–'))
    assert first == cursor and first <= last, ident
    cursor = last+1
    cues = []
    for a,b,words in timing['subs']:
        if a <= last and b > first:
            assert first <= a < b <= last+1, (ident, words)
            cues.append(f'K{a}–{b-1}   {speaker(a)} · {words}')
    prev = shots[-1]['id'] if shots else '4A'
    prompt = (f'Animera enbart {ident} · {name} i Hipstermania, scen 04. '
              f'Arbeta med kortversionens källrutor K{span}, inklusive båda ändpunkterna, vid 24 fps. '
              f'Utgå från slutposen i {prev}.\n\n')
    if not shots:
        prompt += ('Skapa den separata arbetskopian och renderingsvägen enligt avsnittet ”Klockor och kontinuitet”. '
                   'Utgå från senaste 4A på 514 rutor. Ta med slutet av skålen i visningsprovet, utan svarttoning eller upprepade burkljud.\n\n')
    prompt += 'Regi\n'+acting+'\n\n'
    prompt += 'Källans undertexter\n'+('\n'.join(cues) or 'Ingen replik. Behåll scenens ljud och pauser.')+'\n\n'
    prompt += 'Kontroll före klipp\n'+check+'\n\n'+common
    shots.append(dict(id=ident, name=name, first=first, last=last, cues=cues,
                      acting=acting, check=check, prompt=prompt))
assert cursor == timing['total'] == 5341
assert sum(len(s['cues']) for s in shots)==len(timing['subs'])-4
assert len(set(s['id'] for s in shots))==len(shots)==32
# Choose readable reference poses, away from shot transitions.
stills=[450,601,753,869,1011,1140,1401,1665,1870,1990,2207,2355,2554,2693,
        2752,2795,2917,3077,3286,3510,3639,3821,3893,3988,4143,4201,4432,4592,
        4708,4846,4976,5289]
for s,f in zip(shots,stills):
    assert s['first'] <= f <= s['last']
    s['still'] = f
expr = '+'.join(f'eq(n,{f})' for f in stills)
data = subprocess.check_output(['ffmpeg','-loglevel','error','-i',str(cut/'Toalettkon-v4.mp4'),
          '-vf',f"select='{expr}',scale=576:324",'-fps_mode','passthrough',
          '-c:v','mjpeg','-q:v','4','-f','image2pipe','-'])
images = data.split(b'\xff\xd9')
assert len(images)==len(shots)+1 and images[-1]==b''
for s,im in zip(shots,images):
    s['image']='data:image/jpeg;base64,'+base64.b64encode(im+b'\xff\xd9').decode()
shots.append(dict(id='Slut',name='Montera filmen',first=0,last=5340,cues=[],
                  check='5 475 rutor utan intro och 5 571 med intro vid oförändrad klippning.',
                  acting='Kontrollera alla skarvar och läs loggen innan du exporterar.',
                  prompt='Läs produktion/04/plan/ANIMATIONSPLAN.md och produktion/04/fortsattning/LOGG.md. Spara versionerna i produktion/04/fortsattning/ och lämna originalfilerna orörda.\n\n'+final))
template=(here/'mall.html.in').read_text()
(here/'Prompter.html').write_text(template.replace('/*LIST*/',json.dumps(shots,ensure_ascii=False).replace('</','<\\/')))
print('32 delar, 4 961 källrutor, 79 textintervall och en slutmontering')
