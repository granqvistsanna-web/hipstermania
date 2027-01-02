from effekter_v01 import *
def archive():
 files=[Path('Kallor.md'),Path('Effektlista.json'),Path('Kostymbyxorna-ljudprov-v02.mp3'),*sorted(Path('Effekter').glob('*.wav'))]
 assert len(files)==13
 ms=json.loads(Path('Effektlista.json').read_text())
 assert len(ms)==10
 for r in ms:assert hashlib.sha256(Path(r['fil']).read_bytes()).hexdigest()==r['sha256']
 zipname='Kostymbyxorna-004-effekter-v01.zip'
 with zipfile.ZipFile(zipname,'x',compression=zipfile.ZIP_DEFLATED,compresslevel=2) as z:
  for f in files:z.write(f,'004 Effekter/'+str(f))
 with zipfile.ZipFile(zipname,'r') as z:
  assert z.testzip() is None and len(z.namelist())==len(files)
  for f in files:assert z.read('004 Effekter/'+str(f))==f.read_bytes()
 print(len(files),'filer,',Path(zipname).stat().st_size,'byte. Alla zipfiler verifierade')
if __name__=='__main__':archive()

