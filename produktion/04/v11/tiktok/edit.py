"""Den stående originalklippningen och kortfilmen använder samma bild- och ljudklocka."""
from pathlib import Path
import json, os, sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
FILM = HERE.parents[1] / 'v10/helfilm'
WORK = Path(os.environ.get('TIKTOK_WORK',ROOT/'renders/tiktok11')).resolve()
SRC = ROOT / 'renders/mesh11'
WORK.mkdir(parents=True,exist_ok=True)
FPS, RATE = 24,44100
BEATS=json.loads((HERE/'beats.json').read_text())
REPLY, TAKE_PAUSE, EXTRA, CAUGHT, CAUGHT_HOLD, LATCH, LATCH_PAUSE, BLACK, END = (
    BEATS[k] for k in ('reply','originalHold','extraHold','caught','caughtHold','handle','handleHold','black','end'))

def source(i):
    """Gemensamt bildnummer till V11c, som har sex extra rutor före 'Ja, fast'."""
    return i + (TAKE_PAUSE if i>=REPLY else 0)

def from_source(t):
    return (t + (EXTRA if t>=source(REPLY) else 0)
              + (CAUGHT_HOLD if t>=source(CAUGHT) else 0)
              + (LATCH_PAUSE if t>=source(LATCH) else 0))

def master(i):return from_source(source(i))

def sample(frame):return round(frame*RATE/FPS)
def at(i):return sample(master(i))
def read(key):return json.loads((SRC/(key+'.json')).read_text())

# Första bilden i varje intervall ingår. Slutbilden hör till nästa klipp.
# Avsluta kortfilmen med jackorna ute på gatan. Behåll krogens efterspel i helfilmen.
CUTS={
 'Kort':[(2371,2520),(2903,3037),(3280,3337),(3510,3790),
         (3965,4315),(4489,4869),(5127,5204)],
 # Hela plastkortsscenen med råd, replik och Emmas uppmuntran.
 'Vinkla':[(2371,2520),(2903,3037),(3280,3337),(3510,4315),(4489,4869),(5127,5204)],
 'Helfilm':[(0,END)]
}
def frames(cut):return sum(master(b)-master(a) for a,b in CUTS[cut])
def segments():
    points={i for ranges in CUTS.values() for ends in ranges for i in ends}
    points.update([96,556,1180,1422,1670,2195,3043,3280,4692,4784,4833,5168])
    ordered=sorted(points)
    pairs=list(zip(ordered,ordered[1:]))
    # Kortfilmen kan granskas medan resterande scener renderas.
    return sorted(pairs,key=lambda ab:ab not in CUTS['Kort'])

def file(cut):return HERE/('Toalettkon-TikTok-'+cut)
if __name__=='__main__':
    if '--ranges' not in sys.argv:
        for name in CUTS: print(name,frames(name),round(frames(name)/FPS,3))
    print(' '.join(f'{a}:{b}'for a,b in segments()))
