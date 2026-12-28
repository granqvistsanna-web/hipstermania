import numpy as np, wave
rate=48000
rng=np.random.default_rng(42)
t=np.arange(rate*20)/rate
noise=rng.normal(size=len(t))
def blur(n):
    return np.convolve(noise,np.ones(n)/np.sqrt(n),'same')
room=blur(180)*.007+blur(22)*.003
for center in [1.94,2.29,2.6,16.56,16.87,17.45,18.04]:
    room+=blur(11)*.014*np.exp(-((t-center)/.086)**2)
stereo=np.column_stack([room,room])
for start,pitch,pan in [(17.64,1,.28),(18.18,.92,.72)]:
    dt=t-start
    def decay(offset,tau):
        x=dt-offset
        return np.where(x>=0,np.exp(-np.maximum(x,0)/tau),0)
    snap=(noise*.18+.2*np.sin(2*np.pi*1870*pitch*dt)+.13*np.sin(2*np.pi*3880*pitch*dt))*decay(0,.014)
    snap+=.19*np.sin(2*np.pi*841*pitch*dt)*decay(.048,.026)+.08*noise*decay(.048,.009)
    hiss=(noise-blur(6)*.41)*(.089*decay(.013,.146)+.014*decay(.05,.46))
    sound=snap+hiss
    sound+=.13*np.roll(sound,1970)+.07*np.roll(sound,3382)
    stereo+=sound[:,None]*np.array([1.23-pan,.23+pan])
stereo*=np.clip(np.minimum(t,20-t)*5,0,1)[:,None]
with wave.open('renders/4a.wav','wb') as f:
    f.setparams((2,2,rate,0,'NONE','NONE'))
    f.writeframes((np.clip(stereo,-1,1)*32000).astype('<i2').tobytes())
