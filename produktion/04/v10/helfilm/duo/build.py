"""Re-use the film's validation and comparison tools. Keep the approved audio packets."""
import json,shutil,sys,subprocess as sp
from layers import verify
from pathlib import Path
from importlib.util import spec_from_file_location,module_from_spec
here=Path(__file__).resolve().parent
work=here.parents[4]/'renders/duo10'
work.mkdir(exist_ok=True,parents=True)
base=here.parent/'ica'/'Toalettkon-ICA-9x16.mp4'
film=here/'Toalettkon-Duo-9x16.mp4'
sys.path.insert(0,str(here.parent/'finish'))
spec=spec_from_file_location('quality',here.parent/'finish/export.py')
qa=module_from_spec(spec);spec.loader.exec_module(qa)
import motion,compare
for module in (qa,motion,compare):
    module.work=work
    module.here=here
motion.cuts=sorted(set(motion.cuts+[4038,4058]))
compare.before=base
compare.after=film
compare.labels=('FÖRE   /   ICA','EFTER   /   DUO')
compare.chapters=[
 (329,389,'Ingrid synar tröjan'),
 (620,705,'Emma ställer frågan'),
 (991,1118,'Ingrid öppnar handen på ”ironiskt”'),
 (1398,1465,'Blicken faller'),
 (1662,1759,'Emma ändrar sig'),
 (2310,2395,'Ett leende före poängen'),
 (2998,3064,'Från skämt till oro'),
 (3646,3699,'Ingrid behåller kortet och räcker över ölen'),
 (3812,3871,'Ingrid säger ifrån'),
 (4689,4763,'Från mina till våra'),
 (5255,5365,'Sista blicken på Sejdeln')]
qa.sample.extend([650,658,665,681,1012,1027,1039,1089,1194,1206,1219,1335,1538,1552,1580,1684,1712,1726,1739,1931,2418,2917,3045,3055,3515,3682,3838,3989,4289,4705,4908,5043,5195,5300,5338])
def audiohash(file):
    return sp.check_output(['ffmpeg','-nostdin','-v','error','-i',file,'-map','0:a','-c:a','copy','-f','hash','-'])
def master():
    cues=json.loads(sp.check_output(['node',here/'kontroll.cjs']))
    assert cues==json.loads(sp.check_output(['node',here.parent/'ica/kontroll.cjs']))
    source=work/'film-0-5377.mp4'
    qa.v10.validate(source)
    temp=work/film.name
    compare.run('-i',source,'-i',base,'-map','0:v:0','-map','1:a:0','-c','copy','-movflags','+faststart',
                '-movie_timescale','352800','-metadata:s:a:0','language=swe','-metadata','title=Hipstermania • Toalettkön och Sejdeln • Duo',temp)
    qa.v10.validate(temp)
    assert audiohash(temp)==audiohash(base)
    print('Identiskt AAC-spår och samma 90 textskyltar.',flush=True)
    shutil.copy(qa.v10.W/'klipp.json',work/'klipp.json')
    qa.v10.W=work
    qa.v10.soundcheck(temp)
    qa.check_video(temp,cues)
    verify(base,temp,work)
    shutil.copy(base.with_name('Toalettkon-ICA.srt'),here/'Toalettkon-Duo.srt')
    temp.replace(film)
if __name__=='__main__':
    shutil.copy(work.parent/'ica10/mix.wav',work/'mix.wav')
    if '--compare' not in sys.argv:master()
    if '--master' not in sys.argv:compare.build()
