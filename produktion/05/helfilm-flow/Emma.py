"""Film och synkroniserad jämförelse mot den tidigare Ingrid-versionen."""
from pathlib import Path
import subprocess as sp
from klipp import ff, concat, section, count, cuts, master, d

out = Path('emma')
out.mkdir(exist_ok=True)
before = Path('ingrid/finputs/Balkongen-Ingrid.mp4')
film = out/'Balkongen-Emma-Ingrid.mp4'
for n in range(1,len(cuts)):
    assert count(section(n)) == cuts[n]-cuts[n-1], n
ff(*concat(range(1,len(cuts)),'emma'),'-i',master,'-i',master.with_suffix('.srt'),
   '-map','0:v','-map','1:a','-map','2:s','-c','copy','-c:s','mov_text',
   '-metadata:s:s:0','language=swe','-disposition:s:0','0','-movflags','+faststart',film)
assert count(film) == cuts[-1]
for n,frame,name in [(14,2068,'Narbild'),(18,2570,'Leendet'),(18,2602,'Mobilen')]:
    ff('-ss',(frame-cuts[n-1])/24,'-i',section(n),'-frames:v',1,'-vf','scale=1104:-2',
       '-q:v',2,out/(name+'.jpg'))

# Start, slut, utsnitt. Använd samma ruta och samma kameravinkel på båda sidor.
spans=[(168,278,0,0,900),(614,663,206,64,800),(1826,1903,144,0,960),(2544,2604,226,86,800)]
labels=d/'markning.png'
sp.run(['node','markning.cjs',str(labels),'Emma'],check=True)
parts=[]
audio=[]
for i,(a,b,x,y,w) in enumerate(spans):
    args=[]
    for src in (before,film):
        args+=['-ss',a/24,'-t',(b-a)/24,'-i',src]
    crop=f'crop={w}:{w*11//10}:{x}:{y},scale=800:880:flags=lanczos,setsar=1'
    graph=f'[0:v]{crop}[aa];[1:v]{crop}[bb];[aa][bb]hstack=2[duo];[duo][2:v]overlay[v]'
    clip=d/f'j{a}.mp4'
    ff(*args,'-i',labels,'-filter_complex',graph,'-map','[v]','-frames:v',b-a,
       '-c:v','libx264','-preset','veryfast','-crf',15,'-colorspace','bt709',
       '-color_trc','bt709','-color_primaries','bt709',clip)
    assert count(clip)==b-a
    parts.append(f"file '{clip}'\nduration {(b-a)/24:.9f}\n")
    audio.append(f'[1:a]atrim=start_sample={a*2000}:end_sample={b*2000},asetpts=PTS-STARTPTS,afade=in:d=0.02,afade=out:st={(b-a)/24-.03}:d=0.03[s{i}]')
lst=d/'compare.ffconcat'
lst.write_text(''.join(parts))
mix=';'.join(audio)+';'+''.join(f'[s{i}]' for i in range(len(parts)))+f'concat=n={len(parts)}:v=0:a=1[a]'
comparison=out/'Jamforelse.mp4'
ff('-f','concat','-safe',0,'-i',lst,'-i',master.with_suffix('.wav'),'-filter_complex',mix,
   '-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','224k','-movflags','+faststart',comparison)
assert count(comparison)==sum(b-a for a,b,*_ in spans)
