"""Spåra automatiskt med skugga.py in.mp4 ut.mp4. 1 och 2 bygger ljusversionerna direkt från originalen."""
import json
from pathlib import Path
import shutil
import subprocess as sp
import sys
import tempfile

import numpy as np

HERE = Path(__file__).resolve().parent
PROD = HERE.parent
sys.path.insert(0, str(PROD))
from characterlook import emma_neck_shadow, shadow_rgb, neck_style

FILMS = {1: (21, 'Toalettkon-v21', 5077, 24000), 2: (14, 'Balkongen', 3412, 12288)}
CUTS = {1: [388, 1454, 2101, 2589, 3375, 4158], 2: [420, 1254, 1880, 2573]}
FF = ['ffmpeg', '-nostdin', '-y', '-v', 'error']


def ramp(x, low, high):
    t = np.clip((x - low) / (high - low), 0, 1)
    return t * t * (3 - 2 * t)


def shadow(frame, x, y, width, tilt, strength, zoom=3):
    if not emma_neck_shadow or not strength:
        return
    h, w = frame.shape[0]*2//3, frame.shape[1]
    x, y = (x+.5)*zoom-.5, (y+.5)*zoom-.5
    r = zoom*abs(width)
    left, top = max(0,int((x-1.42*r)//2)*2), max(0,int((y-.9*r)//2)*2)
    right, bottom = min(w,int((x+1.42*r)//2)*2), min(h,int((y+.76*r)//2)*2)
    if left >= right or top >= bottom or not r:
        return
    yy, xx = np.ogrid[top:bottom, left:right]
    dx = (xx.astype('f')-x)*np.sign(width)/r
    dy = (yy.astype('f')-y)/r
    c, s = np.cos(tilt), np.sin(tilt)
    u, v = c*dx+s*dy, c*dy-s*dx
    edge = v - .235*u - .055*u*u
    depth = .408 - .199*u*u
    penumbra = max(.045, 2/r)
    mask = ramp(edge, -penumbra*.48, penumbra)
    mask *= ramp(depth-edge, -.04, .09) * ramp(u, -1.14, -.68) * ramp(u, .045, -.025)
    mask *= strength * (.86 + .14*ramp(edge, .29, .01))
    # Ändra bara utsnittet i BT.709 med begränsat omfång och 4:2:0.
    Y = frame[top:bottom,left:right]
    U,V = frame[h:].reshape(2,h//2,w//2)[:,top//2:bottom//2,left//2:right//2]
    lum = (Y.astype('f')-16)*1.164
    cb,cr = [np.repeat(np.repeat(ch.astype('f')-128,2,0),2,1) for ch in (U,V)]
    red, green, blue = lum+1.793*cr, lum-.213*cb-.533*cr, lum+2.112*cb
    # Skydda hår, kläder, den gröna tuben och cigarettpaketet.
    mask *= ramp(red, 139, 201)*ramp(green, 65, 110)*ramp(red-green, 19, 46)
    r_gain, g_gain, b_gain = shadow_rgb
    dr, dg, db = -r_gain*red*mask, -g_gain*green*mask, -b_gain*blue*mask
    dl = .2126*dr + .7152*dg + .0722*db
    Y[:] = np.rint(Y + .859*dl).clip(0,255)
    for plane, delta in [(U,(db-dl)/2.112), (V,(dr-dl)/1.793)]:
        change = delta.reshape(plane.shape[0],2,plane.shape[1],2).mean(axis=(1,3))
        plane[:] = np.rint(plane + change).clip(0,255)


def parts(movie, folder, episode):
    # Behåll varje klipps egen ljudmix. 001 har sin mobilmix i de sju delarna.
    sources = HERE/'001-TikTok' if episode == 1 else PROD/'002-TikTok-v14'
    clips = sorted(sources.glob(f'{episode:03}-*.mp4'))
    cuts = CUTS[episode]
    if len(clips) != len(cuts)+1:
        raise ValueError(f'Saknar ljudunderlag i {sources}')
    with tempfile.TemporaryDirectory() as temp:
        sp.run(FF+['-i',movie,'-map','0:v','-c','copy','-f','segment','-segment_frames',
                   ','.join(map(str,cuts)),'-reset_timestamps','1',Path(temp)/'%d.mp4'],check=True)
        for k, source in enumerate(clips):
            sp.run(FF+['-i',Path(temp)/f'{k}.mp4','-i',source,'-map','0:v','-map','1:a',
                       '-c','copy','-movie_timescale','44100' if episode==1 else '48000',
                       '-movflags','+faststart',Path(temp)/source.name],check=True)
        for source in clips:
            shutil.move(str(Path(temp)/source.name), folder/source.name)
    if sources != folder:
        shutil.copytree(sources/'Text',folder/'Text',dirs_exist_ok=True)


def render(i, *, source=None, dest=None, split=True):
    ver, title, count, scale = FILMS[i]
    src = source or PROD/f'{i:03}-TikTok-Tempo-v{ver}-polerad.mp4'
    dest = dest or HERE/f'{i:03}-{title}.mp4'
    if not emma_neck_shadow:
        return src
    if src.resolve() == dest.resolve():
        raise ValueError("Håll ljusversion och original åtskilda.")
    if neck_style['tracking'] != 'auto':
        raise ValueError('Aktivera automatisk käkspårning i character-look.json.')
    return encode(src,dest,count,scale,episode=i,split=split,
                  movie_scale=44100 if i==1 else 48000)


def automatic(src, dest):
    """Samma ljussteg för nya filmer utan avsnittsspecifik klipplista."""
    src, dest = Path(src), Path(dest)
    if dest.exists() or dest.with_suffix('.srt').exists() or dest.suffix.lower()!='.mp4':
        raise ValueError('Välj ett nytt filnamn som slutar på .mp4.')
    if not emma_neck_shadow or neck_style['tracking']!='auto':
        raise ValueError('Välj polished med automatisk spårning i character-look.json.')
    info = json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',src]))
    v = next(s for s in info['streams'] if s['codec_type']=='video')
    audio_rate = next((int(s['sample_rate']) for s in info['streams'] if s['codec_type']=='audio'),48000)
    if (v['avg_frame_rate']!=v['r_frame_rate'] or v['pix_fmt']!='yuv420p'
            or v.get('color_space','bt709')!='bt709' or v.get('color_range','tv')!='tv'
            or int(v.get('start_pts',0)) != 0):
        raise ValueError('Använd ett BT.709-underlag med yuv420p, fast bildfrekvens och start på noll.')
    return encode(src,dest,int(v['nb_frames']),int(v['time_base'].split('/')[1]),
                  width=v['width'],height=v['height'],fps=v['avg_frame_rate'],movie_scale=audio_rate)


def encode(src, dest, count, scale, *, episode=None, split=False,
           width=1080, height=1920, fps='24', movie_scale=48000):
    import cv2 as cv
    from emmajaw import Tracker
    tracker = Tracker()
    zoom = max(1.,max(width,height)/640)
    applied = 0
    dec = FF+['-threads','4','-i',src,'-map','0:v','-pix_fmt','yuv420p','-f','rawvideo','-']
    enc = FF+['-f','rawvideo','-pix_fmt','yuv420p','-s',f'{width}x{height}','-r',fps,'-i','-',
              '-i',src,'-map','0:v','-map','1:a?','-map','1:s?','-c:s','copy','-c:a','copy','-c:v','libx264','-preset',
              'veryfast','-crf','12','-threads','6','-color_primaries','bt709','-colorspace',
              'bt709','-color_trc','bt709','-video_track_timescale',str(scale),'-movie_timescale',
              str(movie_scale),'-g','48','-movflags','+faststart']
    if episode in CUTS:
        enc += ['-force_key_frames','expr:'+ '+'.join(f'eq(n,{k})' for k in CUTS[episode])]
    with tempfile.TemporaryDirectory(dir=dest.parent) as tmp:
        movie = Path(tmp)/dest.name
        buf = bytearray(width*height*3//2)
        frame = np.frombuffer(buf,np.uint8).reshape(height*3//2,width)
        with sp.Popen(dec,stdout=sp.PIPE) as reader, sp.Popen(enc+[movie],stdin=sp.PIPE) as writer:
            for n in range(count):
                if reader.stdout.readinto(buf) != len(buf):
                    raise ValueError(f'För få rutor vid {n}')
                # Analysera bara en liten kopia. Ljussätt sedan originalets YUV-plan.
                bgr = cv.cvtColor(frame,cv.COLOR_YUV2BGR_I420)
                thumb = cv.resize(bgr,None,fx=1/zoom,fy=1/zoom,interpolation=cv.INTER_AREA)
                jaw = tracker.locate(thumb)
                if jaw is not None:
                    shadow(frame,*jaw,zoom=zoom)
                    applied += 1
                writer.stdin.write(buf)
                if n%480 == 0:
                    print(episode or src.name,n,count,flush=True)
            if reader.stdout.read(1):
                raise ValueError("Fler bildrutor än i klipplistan.")
        if reader.returncode or writer.returncode:
            raise RuntimeError('FFmpeg avbröts')
        if episode in CUTS and split:
            folder = HERE/f'{episode:03}-TikTok'
            folder.mkdir(exist_ok=True)
            if not applied:
                raise ValueError('Hittade ingen käke i helfilmen.')
            parts(movie,folder,episode)
        print(f'Automatisk halsskugga i {applied} av {count} rutor.')
        if not applied:
            shutil.copyfile(src,dest)
        else:
            movie.replace(dest)
        if src.with_suffix('.srt').is_file():
            shutil.copyfile(src.with_suffix('.srt'),dest.with_suffix('.srt'))
    return dest


if __name__ == '__main__':
    if len(sys.argv)==3:
        print(automatic(*sys.argv[1:]))
    elif len(sys.argv)==2 and sys.argv[1] in ('1','2'):
        print(render(int(sys.argv[1])))
    else:
        sys.exit('Kör skugga.py in.mp4 ut.mp4 för automatisk spårning.')
