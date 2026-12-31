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
work=here.parents[4]/'renders/ica10'
work.mkdir(exist_ok=True,parents=True)
os.environ.update(ICA10='1',GPU='1')
name='Toalettkon-ICA-9x16.mp4'
for mod in (master,motion,compare,retake):
    mod.here=here
    mod.work=work
motion.cuts=sorted(set(motion.cuts+[4038,4058]))
master.name=name
master.title='ICA'
master.sample.extend([3646,3660,3675,3681,3689,3699,3700,3982,4038,4043,4049,4053,4057,4058,4260,4294,4312,4742,4753,4757])
compare.labels=('BEFORE  /  ACTING','AFTER  /  ICA')
compare.before=here.parent/'acting/Toalettkon-Acting-9x16.mp4'
compare.after=here/name
compare.chapters=[
 (570,615,'Relaxed shoulders through the toast'),
 (2302,2391,'The sleeve follows the gesture'),
 (3597,3646,'Ingrid takes the card in her right hand'),
 (3646,3700,'Her left hand passes the beer'),
 (3723,3773,'The right arm reaches across to the latch'),
 (3971,4024,'The card stays with the same hand'),
 (4058,4106,'Her left arm hangs free'),
 (4247,4322,'The card drops towards her hip'),
 (4691,4763,'The shoulders as Ingrid takes the can')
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
