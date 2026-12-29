"""Street pre-roll for Burkarna. Only the ambience overlaps the picture cut."""
import json
import wave
from pathlib import Path
import numpy as np

root = Path(__file__).parent
rate = 44100
offset = 96
cut = offset * rate // 24
rng = np.random.default_rng(2014)


def sample(file):
    with wave.open(str(file)) as wav:
        raw = np.frombuffer(wav.readframes(wav.getnframes()), '<i2')
        mono = raw.reshape(-1, wav.getnchannels()).mean(axis=1) / 32768
        return np.interp(np.arange(0, len(mono), wav.getframerate()/rate),
                         np.arange(len(mono)), mono)


def rms(x):
    return x / np.sqrt(np.mean(x*x))


def low(x, width):
    return np.convolve(x, np.ones(width)/width, 'same')


scene = sample(root/'mix.wav')
t = np.arange(cut+rate//2)/rate
fade = np.interp(t, [0, .13, 3.91, 4.12], [0, 1, 1, 0])
noise = rng.normal(size=len(t))
# Tyres, engine and rail noise pass at different speeds.
road = .006*rms(low(noise, 280)) + .002*rms(low(noise, 22))
passby = np.exp(-((t-1.42)/.92)**2)
road += passby*(.008*rms(low(noise, 47)-low(noise, 140))
                 + .004*rms(low(noise, 9)-low(noise, 28))
                 + .007*np.sin(2*np.pi*(109*t-6*t*t)))
road += .002*np.sin(2*np.pi*(912*t-11*t*t)+.56*np.sin(24*t))*np.exp(-((t-1)/.54)**2)
# Inharmonic modes of the distant tram bell, two hammer strikes.
for start, gain in [(.48, .020), (.88, .012)]:
    u = np.maximum(0, t-start)
    for hz, amp, decay in [(804, 1, 3.7), (1301, .52, 4), (2069, .29, 6), (2872, .19, 9)]:
        road += gain*amp*np.sin(2*np.pi*(hz*u-4*u*u))*np.exp(-decay*u)*np.minimum(1, u*180)
for frame, hz, gain in [(11, 2431, .032), (12, 3400, .054), (38, 375, .034), (39, 114, .049),
                        (54, 138, .023), (66, 122, .026), (78, 118, .031)]:
    u = np.maximum(0, t-frame/24)
    road += gain*(np.sin(2*np.pi*hz*u)+.56*noise)*np.exp(-u*64)*np.minimum(1, u*1200)
room = sample(root/'../../../scenes/film/korridor.wav')[rate*11:rate*11+len(t)]
door = np.interp(t*24, [0, 38, 48, 69, 92, 96, 106], [0, .08, .27, .73, .85, 1, 1])
ambience = (1-door)*rms(low(room, 64))+door*rms(room)
room_gain = np.interp(t*24, [0, 38, 53, 78, 96, 100, 108], [0, .001, .009, .014, .017, .014, 0])
mixed = np.pad(scene, (cut, 0))
mixed[:len(t)] += road*fade + ambience*room_gain
with wave.open(str(root/'mix-pustervik.wav'), 'wb') as wav:
    wav.setparams((1, 2, rate, 0, 'NONE', 'NONE'))
    wav.writeframes(np.rint(mixed*32768).clip(-32768, 32767).astype('<i2').tobytes())


def stamp(n):
    ms = round((n+offset)*1000/24)
    return f'00:{ms//60000:02d}:{ms//1000%60:02d},{ms%1000:03d}'


subs = json.loads((root/'tider.json').read_text())['subs']
(root/'Pustervik.srt').write_text(''.join(
    f'{i+1}\n{stamp(a)} --> {stamp(b)}\n{line}\n\n' for i, (a, b, line) in enumerate(subs)).rstrip()+'\n')
