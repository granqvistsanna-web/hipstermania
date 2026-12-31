"""Lägg in 16 AAC-paket från samma mix med den befintliga slutkonsonanten tydligare.
I övrigt är 3.31-versionens ljud oförändrat. Ändra varken klocka, gapless-info eller samplens placering.
"""
from pathlib import Path
import struct,json,subprocess as sp,sys,hashlib
import numpy as np
from cache import root
source=Path('tempo/Tempo2.m4a');out=Path('tempo/Toalettkon.m4a')
start,stop=7082,7098
def packets(file):
 p=json.loads(sp.check_output('ffprobe -v error -show_packets -of json'.split()+[file]))['packets']
 assert len(p)==9090
 data=file.read_bytes()
 return [(int(a['pos']),data[int(a['pos']):int(a['pos'])+int(a['size'])]) for a in p]
def adts(file):
 return sp.check_output(['ffmpeg','-v','error','-i',file,'-c:a','copy','-f','adts','-'])
def turn(file):
 return np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',file,'-f','f32le','-']),'<f4').reshape(-1,2)
def recover(wav,raw):
 """Exakt samma läsning från manus 5. Bara en nivåändring under slutet av ordet."""
 from scipy import signal
 from scipy.io import wavfile
 sr=44100
 # Samma tagning av vakten som ligger på stereomaster, mätt med korskorrelation.
 r,b=wavfile.read(wav);assert b.dtype==np.int16 and r==sr and len(b)==9306938
 off=6906649
 t0=round(sr*6.37);t1=round(sr*8.859)
 f=np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',raw,'-ar','44100','-ac','1','-f','s16le','-']),'<i2')[t0:t1].astype('float32')/32768
 m=b[t0+off:t1+off].astype('float32')/32768
 t=np.arange(t0,t1)/sr
 def smooth(z):
  z=np.clip(z,0,1)
  return z*z*(3-2*z)
 gain=smooth((t-7.826)/(7.943-7.826))*smooth((8.123-t)/(8.123-8.059))
 high=signal.sosfiltfilt(signal.butter(2,[80,4900],fs=44100,btype='bandpass',output='sos'),f)
 # Samma position och båda kanalerna. Den torra rösten får ingen ny rumsreflex.
 b[t0+off:t1+off]=((m+(high*1.64*gain)[:,None])*32768).round().astype('<i2')
 wavfile.write(root/'ny.wav',sr,b)
 sp.run(['ffmpeg','-v','error','-y','-i',root/'ny.wav','-c:a','aac','-b:a','256k','-movie_timescale','352800',root/'ny.m4a'],check=True)
def pick():
 orig=packets(source);new=packets(root/'ny.m4a')
 for i in [start-1,stop]:assert orig[i][1]==new[i][1]
 binary=b''.join(struct.pack('>I',len(b))+b for _,b in new[start:stop])
 Path('tempo/slutljud.bin').write_bytes(binary)
def build():
 assert hashlib.sha256(adts(source)).hexdigest()=='68a478d2cfb025bd933cd1bd607e0da3655665bbdbbe4a5f1a3dbe63573de224'
 old=packets(source)
 data=bytearray(source.read_bytes())
 def get(i):return struct.unpack_from('>I',data,i)[0]
 def put(i,v):struct.pack_into('>I',data,i,v)
 z=data.index(b'stsz');c=data.index(b'stco');m=data.index(b'mdat')
 assert get(z+8)==0 and get(z+12)==len(old) and m+4==old[0][0]
 i=old[start][0];j=old[stop][0];batch=b''
 with Path('tempo/slutljud.bin').open('rb') as src:
  for n in range(start,stop):
   size=struct.unpack('>I',src.read(4))[0]
   chunk=src.read(size);assert len(chunk)==size
   batch+=chunk;put(z+16+4*n,size)
  assert src.read()==b''
 delta=len(batch)-(j-i)
 put(m-4,get(m-4)+delta)
 for k in range(get(c+8)):
  p=c+12+4*k;offset=get(p);assert offset<=i or offset>=j
  if offset>=j:put(p,offset+delta)
 data[i:j]=batch
 out.write_bytes(data)
 a,b=turn(source),turn(out)
 assert len(b)==len(a)==9306938
 changed=np.where((a!=b).any(axis=1))[0]
 print('Ändrade sampel i avkodat ljud',len(changed),changed[[0,-1]],changed[[0,-1]]/44100,abs(a-b).max())
 print('ADTS',hashlib.sha256(adts(out)).hexdigest())
 assert changed[0]>164.4*44100 and changed[-1]<164.86*44100
if __name__=='__main__':
 if len(sys.argv)==3:
  recover(*sys.argv[1:]);pick()
 elif '--valj' in sys.argv:pick()
 build()
