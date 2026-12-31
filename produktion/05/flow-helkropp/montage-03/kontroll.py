from pathlib import Path
import subprocess as sp,json,os
d=Path(os.environ['D'])
def stats(n):return json.loads((d/f'data{n}.json').read_text())
for n in (4,11,19):
 frames=stats(n)
 assert all(f['courtyard'] and 0<=f['phone']<=95 for f in frames)
assert [f['emmaRear'] for f in stats(9)]==list(range(96))+list(range(95,-1,-1))
assert all('I' in f for f in stats(13) if f['t']>=1953)
assert all('E' in f for f in stats(13) if f['t']<1953)
print('Godkända data för 04, 09, 11, 13, 19')
def packets(f):
 data=json.loads(sp.check_output(['ffprobe','-v','error','-select_streams','v','-show_packets','-show_data_hash','SHA256','-show_entries','packet=pts,data_hash','-of','json',f]))['packets']
 return [x['data_hash'] for x in sorted(data,key=lambda x:int(x['pts']))]
old=packets('../montage-02/Balkongen-002-sex-nya-klipp.mp4')
new=packets('Balkongen-003.mp4')
assert len(old)==len(new)==3348
diff=[i for i in range(len(old)) if old[i]!=new[i]]
print('Ändrade bildpaket',len(diff))
assert all(any(a<=i<b for a,b in [(396,468),(1176,1368),(1464,1667),(1772,1990),(2768,2864)]) for i in diff)
print('Övriga bilder identiska med montage-02')
