"""Use the same timeline, sound validation and subtitle checks as Finish."""
from pathlib import Path
import sys,os
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'finish'))
from importlib.util import spec_from_file_location,module_from_spec
spec=spec_from_file_location("finish_export",here.parent/'finish/export.py')
master=module_from_spec(spec)
spec.loader.exec_module(master)
import motion,compare,retake
work=here.parents[4]/'renders/acting10'
work.mkdir(exist_ok=True,parents=True)
os.environ.update(ACTING10='1',GPU='1')
name='Toalettkon-Acting-9x16.mp4'
for mod in (master,motion,compare,retake):
    mod.here=here
    mod.work=work
motion.cuts=sorted(set(motion.cuts+[4038,4058]))
master.name=name
master.title='Acting'
master.sample.extend([3646,3660,3675,3681,3689,3699,3700,3982,4038,4043,4049,4053,4057,4058,4260,4294,4312,4742,4753,4757])
compare.labels=('BEFORE  /  FINISH','AFTER  /  ACTING')
compare.before=here.parent/'finish/Toalettkon-Finish-9x16.mp4'
compare.after=here/name
compare.chapters=[
 (572,615,'The cans meet and the elbows follow'),
 (991,1120,'Ingrid looks away before answering'),
 (2302,2405,'The fingers open with the gesture'),
 (2971,3064,'Emma hesitates, then reaches out'),
 (3600,3700,'The second hand takes the weight'),
 (3723,3773,'The latch resists the card'),
 (3947,4024,'Ingrid pulls back, then glances at Emma'),
 (4024,4106,'A heel lands before the interrupted kick'),
 (4247,4322,'The forearm follows the card down'),
 (4733,4763,'Ingrid takes her can back')
]
retake.base=work/'film-0-5377.mp4'
if __name__=='__main__':
    if '--repair' in sys.argv:
        bounds=[int(v) for v in sys.argv[1:] if v.isdecimal()]
        assert bounds and len(bounds)%2==0 and sorted(bounds)==bounds
        retake.patch(list(zip(bounds[::2],bounds[1::2])))
        sys.argv.append('--retake')
    if '--compare' not in sys.argv:master.build()
    if '--master' not in sys.argv:compare.build()
