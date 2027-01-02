"""Bygg en enda film från original och källtagningar i en tom arbetskatalog."""
from pathlib import Path
import tempfile,sys,os,subprocess,shutil
import argparse
def main():
 parser=argparse.ArgumentParser(description=__doc__)
 parser.add_argument('ut',type=Path,help='En ny sökväg för MP4. Befintliga filer lämnas i fred.')
 parser.add_argument('--kontroll',action='store_true',help='Kör bara kontroller mot befintlig film.')
 args=parser.parse_args()
 out=args.ut.expanduser().absolute()
 if out.suffix.lower()!='.mp4':parser.error('Ange en MP4-fil.')
 if not args.kontroll and out.exists():parser.error('Det finns redan en fil där.')
 if args.kontroll and not out.is_file():parser.error('Kontrollfilen saknas.')
 here=Path(__file__).resolve().parent
 env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1')
 with tempfile.TemporaryDirectory(prefix='Lista-Anton-') as name:
  root=Path(name)
  def run(file,*extra):
   subprocess.run([sys.executable,'-B',here/(file+'.py'),*extra],check=True,cwd=root,env=env)
  for cmd in ['plate','isolate','ljudmix','track']:run(cmd)
  if args.kontroll:run('verify',out)
  else:
   run('assemble')
   run('verify')
   with open(root/'ready.mp4','rb') as src,open(out,'xb') as dest:shutil.copyfileobj(src,dest)
  print(out)
if __name__=='__main__':main()
