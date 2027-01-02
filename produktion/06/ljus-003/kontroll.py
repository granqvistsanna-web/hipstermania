"""Jämför slutfilernas bildklockor, ljud och SRT med källklippet."""
from pathlib import Path
import json
import subprocess

import sys

base = Path(__file__).resolve().parent
version = sys.argv[1] if len(sys.argv)>1 else 'v10'
count = {'v9':3324, 'v10':3636}[version]
out = base if version=='v9' else base/version
src = base.parent / ('review-'+version)


def check(movie):
    info = subprocess.check_output(['ffprobe','-v','error','-show_streams',
                                    '-of','json',movie])
    v, a = json.loads(info)['streams']
    assert (v['width'],v['height'],v['codec_name'],v['color_space'],v['avg_frame_rate'],
            v['nb_frames']) == (1080,1920,'h264','bt709','24/1',str(count))
    assert (a['codec_name'],a['channels'],a['sample_rate']) == ('aac',2,'48000')
    info = subprocess.check_output(['ffprobe','-v','error','-select_streams','v',
        '-show_packets','-show_entries','packet=pts','-of','json',movie])
    assert v['time_base']=='1/12288'
    assert sorted(p['pts'] for p in json.loads(info)['packets'])==list(range(0,count*512,512))
    digest = subprocess.check_output(['ffmpeg','-v','error','-i',movie,'-map','0:a',
                                      '-c','copy','-f','hash','-'])
    print(movie, v['duration'], digest.decode().strip())
    return a['start_time'], a['duration'], digest


if __name__ == '__main__':
    original = check(src/'003-Lista.mp4')
    for movie in [out/'003-Lista.mp4',out/'003-Lista-utan-text.mp4']:
        assert check(movie)==original
        subprocess.run(['ffmpeg','-xerror','-v','error','-i',movie,'-f','null','-'],check=True)
    assert (src/'003-Lista.srt').read_bytes()==(out/'003-Lista.srt').read_bytes()
    print('Bildtider, avkodning, AAC och SRT stämmer.')
