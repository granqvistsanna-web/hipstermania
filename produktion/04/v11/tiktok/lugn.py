"""Bygg en fristående version av 001 utan att ändra originalets klipp eller ljud."""
import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess as sp

root = Path(__file__).resolve().parents[4]
os.environ['TIKTOK_WORK'] = str(root/'renders/001-lugn')
from edit import ROOT, WORK, HERE, master, segments, file
from finish import probe

original = file('Helfilm').with_suffix('.mp4')
baseline = ROOT/'renders/tiktok11'
output = ROOT/'produktion/001-lugn.mp4'
# Intervallen följer renderarens befintliga klippgränser.
retakes = {(556,1180), (1180,1422), (1422,1670), (1670,2195),
           (2195,2371), (2903,3037), (3043,3280)}

def render():
    env=dict(os.environ, LUGN='1', WIDTH='1080')
    env.setdefault('PAGES','3')
    nodepath=ROOT/'renders/en-blick/node-path'
    if nodepath.exists():
        env['NODE_PATH']=nodepath.read_text().strip()+'/node_modules:'+env.get('NODE_PATH','')
    shutil.copyfile(baseline/'text.json',WORK/'text.json')
    sp.run(['node',HERE/'render.cjs','film',*[f'{a}:{b}' for a,b in sorted(retakes)]],
           cwd=ROOT,env=env,check=True)

def assemble():
    rows=['ffconcat version 1.0']
    assert retakes.issubset(segments())
    for a,b in sorted(segments()):
        src=WORK if (a,b) in retakes else baseline
        name=f'{a}-{b}.mp4'
        log=f'poses-{a}-{b}.json'
        if src!=WORK:
            shutil.copyfile(src/log,WORK/log)
        n=master(b)-master(a)
        video=probe(src/name)[0]
        assert int(video['nb_frames'])==n and int(video['width'])==1080,name
        rows.extend([f"file '{os.path.relpath(src/name, WORK)}'",f'duration {n/24:.9f}'])
    script=WORK/'lugn.ffconcat'
    script.write_text("\n".join(rows)+"\n")
    temp=WORK/'001-lugn.mp4'
    sp.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',script,
            '-i',original,'-map','0:v:0','-map','1:a:0','-map_metadata','1',
            '-c','copy','-bsf:v','h264_metadata=colour_primaries=1:transfer_characteristics=1:matrix_coefficients=1:video_full_range_flag=0',
            '-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',
            '-video_track_timescale','24000','-movie_timescale','352800',
            '-movflags','+faststart+write_colr',temp],check=True)
    import qa
    shutil.copyfile(file('Helfilm').with_suffix('.srt'),temp.with_suffix('.srt'))
    qa.file=lambda cut:temp.with_suffix('')
    # Samma paket och tidsstämplar i hela ljudspåret, inklusive pauser.
    def audio(path):
        return sp.check_output(['ffmpeg','-v','error','-i',path,'-map','0:a',
                                '-c','copy','-f','framemd5','-'])
    assert audio(temp)==audio(original)
    timeline,data=qa.take('Helfilm')
    results=dict(**qa.textcheck('Helfilm',timeline,data),**qa.performance(data),
                 **qa.movie('Helfilm'),ljud_identiskt=True,
                 vakt=qa.reaction(data),grepp=qa.beer(data,True),kort=qa.card(data))
    (WORK/'kontroll.json').write_text(json.dumps(results,indent=2,ensure_ascii=False)+'\n')
    print(results['bildrutor'],results['sekunder'],results['ljud_identiskt'],flush=True)
    temp.replace(output)

if __name__=='__main__':
    args=argparse.ArgumentParser()
    args.add_argument('--reuse',action='store_true',help='Återanvänd färdiga omtagningar')
    if not args.parse_args().reuse:
        render()
    assemble()
