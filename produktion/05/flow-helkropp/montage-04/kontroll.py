from pathlib import Path
import subprocess as sp,json,os
d=Path(os.environ['D'])
def stats(n):return json.loads((d/f'data{n}.json').read_text())
for n in (4,11,19):
 frames=stats(n)
 assert all(f['courtyard'] and 0<=f['phone']<=95 for f in frames)
assert [f['emmaRear'] for f in stats(9)]==list(range(96))+list(range(95,-1,-1))
def packets(f):
 data=json.loads(sp.check_output(['ffprobe','-v','error','-select_streams','v','-show_packets','-show_data_hash','SHA256','-show_entries','packet=pts,data_hash','-of','json',f]))['packets']
 return [x['data_hash'] for x in sorted(data,key=lambda x:int(x['pts']))]
old=packets('../montage-03/Balkongen-003.mp4')
new=packets('Balkongen-004.mp4')
assert len(old)==len(new)==3348
diff=[i for i in range(len(old)) if old[i]!=new[i]]
print('Ändrade bildpaket',len(diff))
from klipp import delar
assert all(any(a<=i<b for num,a,b in delar) for i in diff)
assert all(f['ingridRear'] for f in stats(4))
assert all('I' in f for f in stats(13) if f['t']>=1953)
print('Övriga bilder identiska med montage-03')
