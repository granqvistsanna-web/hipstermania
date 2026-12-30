from klipp import ff,concat,section,count,cuts,master,d,new
from pathlib import Path
import sys, subprocess as sp
out=Path('ingrid/finputs')
out.mkdir(parents=True,exist_ok=True)
if 'prov' in sys.argv:
 ff(*concat([5,18],'prov'),'-i',master.with_suffix('.wav'),'-filter_complex','[1:a]asplit=2[x][y];[x]atrim=start=18:end=24,asetpts=PTS-STARTPTS,afade=out:st=5.96:d=0.04[a];[y]atrim=start=106:end=108.5,asetpts=PTS-STARTPTS,afade=in:d=0.03,afade=out:st=2.46:d=0.04[b];[a][b]concat=n=2:v=0:a=1[s]','-map','0:v','-map','[s]','-c:v','copy','-c:a','aac','-b:a','224k','-movflags','+faststart',out/'Ingrid.mp4')
 assert count(out/'Ingrid.mp4')==204
 ff('-ss',26/24,'-i',section(18),'-frames:v',1,'-vf','scale=1104:-2','-q:v',2,out/'Leendet.jpg')
 ff('-ss',122/24,'-i',section(5),'-vf','crop=840:910:694:0,scale=630:-2','-frames:v',1,'-q:v',2,out/'Narbild.jpg')
if 'jamforelse' in sys.argv:
 labels=d/'markning.png'
 sp.run(['node','markning.cjs',str(labels)],check=True)
 graph=[]
 for n in range(2):
  graph.extend([f'[{n}:v]split=2[a{n}][b{n}]',
    f'[a{n}]trim=end_frame=144,setpts=PTS-STARTPTS,crop=860:946:688:0,scale=800:880:flags=lanczos,setsar=1[c{n}]',
    f'[b{n}]trim=start_frame=144,setpts=PTS-STARTPTS,crop=540:594:850:0,scale=800:880:flags=lanczos,setsar=1[d{n}]',
    f'[c{n}][d{n}]concat=n=2:v=1:a=0[v{n}]'])
 graph+=['[v0][v1]hstack=2[duo]','[duo][2:v]overlay,fps=24[v]']
 ff('-i','ingrid/Ingrid-B-plus.mp4','-i',out/'Ingrid.mp4','-i',labels,'-filter_complex',';'.join(graph),'-map','[v]','-map','0:a','-c:a','copy','-c:v','libx264','-preset','veryfast','-crf',14,'-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart',out/'Jamforelse.mp4')
 assert count(out/'Jamforelse.mp4')==204
 ff('-ss',170/24,'-i',out/'Jamforelse.mp4','-frames:v',1,'-vf','scale=1100:-2','-q:v',2,out/'Fore-efter.jpg')
if 'hel' in sys.argv:
 for n in range(1,len(cuts)):
  assert count(section(n))==cuts[n]-cuts[n-1],n
 file=out/'Balkongen-Ingrid.mp4'
 ff(*concat(range(1,len(cuts)),'allt'),'-i',master,'-i',master.with_suffix('.srt'),'-map','0:v','-map','1:a','-map','2:s','-c','copy','-c:s','mov_text','-metadata:s:s:0','language=swe','-disposition:s:0','0','-movflags','+faststart',file)
 assert count(file)==cuts[-1]
