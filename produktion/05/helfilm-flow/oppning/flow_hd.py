"""Läs Flow 720p från ProRes 4444. Lagra varje bild förlustfritt separat för snabb åtkomst."""
import concurrent.futures, json, os, subprocess, zlib
from pathlib import Path
out = Path(os.environ['D']) / 'flow'
out.mkdir(exist_ok=True)
root = Path(__file__).resolve().parents[2] / 'flow-helkropp'
clips = json.loads((root / 'montage-05/kallor.json').read_text())
assert len(clips) == 16

def unpack(clip):
    _, w, h, name = clip
    key = name.split('-')[0] if name.startswith('F') else name.split('-720p')[0]
    source = root / 'prov/alfa-720p' / name
    target = out / key
    target.mkdir(exist_ok=True)
    info = subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0',
        '-show_entries','stream=width,height,r_frame_rate,nb_frames','-of','json',source])
    video = json.loads(info)['streams'][0]
    assert (video['width'],video['height'],video['r_frame_rate'],video['nb_frames']) == (w,h,'24/1','96'), name
    with subprocess.Popen(['ffmpeg','-nostdin','-v','error','-threads','2','-i',source,
        '-filter_threads','1','-pix_fmt','rgba','-f','rawvideo','-'], stdout=subprocess.PIPE) as proc:
        for index in range(96):
            raw = proc.stdout.read(w*h*4)
            assert len(raw) == w*h*4, (name,index)
            (target / str(index)).write_bytes(zlib.compress(raw,1))
        assert not proc.stdout.read(1) and proc.wait() == 0
    print(key, w, h, flush=True)

with concurrent.futures.ThreadPoolExecutor(4) as pool:
    list(pool.map(unpack,clips))
