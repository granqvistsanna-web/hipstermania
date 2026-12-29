"""Uppdatera V10:s källmaterial från Regi och Polering när de klipps om."""
from pathlib import Path
import gzip,json,wave,subprocess as sp
D=Path(__file__).resolve().parent
W=D.parents[3]/'renders'
base=D/'underlag'
base.mkdir(exist_ok=True)
for path,name in [('regi9/tider.json','regi'),('polish9/kurvor.json','kurvor')]:
 data=(W/path).read_bytes()
 assert len(json.loads(data))==6147
 (base/(name+'.json.gz')).write_bytes(gzip.compress(data,mtime=0))
# Spara enbart de stereopartier som används i den nya filmen.
# Fyll resten med digital tystnad för att behålla exakta tidskoder.
def n(f):return round(f*44100/24)
with wave.open(str(W/'regi9/mix.wav')) as f:
 assert (f.getframerate(),f.getsampwidth(),f.getnchannels(),f.getnframes())==(44100,2,2,n(6147))
 pcm=bytearray(n(6147)*4)
 for a,b in [(0,1963),(2722,2789),(2851,3504),(4081,6147)]:
  f.setpos(n(a))
  pcm[4*n(a):4*n(b)]=f.readframes(n(b)-n(a))
sp.run(['ffmpeg','-y','-v','error','-f','s16le','-ar','44100','-ac','2','-i','-','-compression_level','8',base/'regi.flac'],input=pcm,check=True)
