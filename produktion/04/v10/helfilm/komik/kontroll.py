"""Läs alla rutor. Jämför varje svensk replik i båda kanalerna mot referensmixen."""
from komik import *
from PIL import Image,ImageDraw

assert times(OUT)[-1]==total
x=wav(W/'mix.wav')
y=np.frombuffer(sp.check_output(['ffmpeg','-nostdin','-v','error','-xerror','-i',OUT,'-map','0:a','-f','f32le','-']),'<f4').reshape(-1,2)
assert abs(len(x)-len(y))<1024
cues=subs()
corr=[np.corrcoef(x[n(a):n(b),i],y[n(a):n(b),i])[0,1] for a,b,_ in cues for i in [0,1]]
print(len(cues),'repliker, lägsta korrelation',min(corr),flush=True)
assert min(corr)>.98
picks=[445,460,470,1319,1351,1789,2366,2376,2390,2925,3968,4095,4106,4435,4450,4748,5084,5265,5345,5357]
w,h=180,320
panel=Image.new('RGB',(5*w,4*(h+20)))
draw=ImageDraw.Draw(panel)
black=[]
p=sp.Popen(['ffmpeg','-v','error','-xerror','-threads','4','-i',OUT,'-an','-vf','scale=180:320:flags=fast_bilinear','-pix_fmt','rgb24','-f','rawvideo','-'],stdout=sp.PIPE)
for f in range(total):
    buf=p.stdout.read(w*h*3)
    assert len(buf)==w*h*3,f
    if np.frombuffer(buf,np.uint8).max()<16:black.append(f)
    if f in picks:
        i=picks.index(f)
        left,top=(i%5)*w,(i//5)*(h+20)
        panel.paste(Image.frombytes('RGB',(w,h),buf),(left,top))
        draw.text((left+5,top+h+3),tc(f))
assert not p.stdout.read(1) and p.wait()==0
panel.save(W/'kontroll.jpg',quality=92)
print('Svarta rutor',black)
assert all(5089<=f<=5130 or f>=5374 for f in black)
