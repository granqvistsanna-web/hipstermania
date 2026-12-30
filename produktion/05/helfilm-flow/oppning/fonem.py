import numpy as np

def shapes(v):
 x=v.reshape(-1,2000)
 rms=np.sqrt((x*x).mean(1))
 spectrum=abs(np.fft.rfft(x*np.hanning(2000),axis=1))**2
 def band(lo,hi):return spectrum[:,lo//24:hi//24].sum(1)
 power=band(80,10000)+1e-8
 hiss=np.clip(2*band(3400,10000)/power,0,1)
 low=band(120,480)/power
 vowel=np.clip(1.7*band(510,1300)/power,0,1)
 rounded=np.clip(low*1.6-2.8*band(1400,3200)/power,0,1)
 strength=np.clip((rms-.003)/.139,0,1)**.65
 opening=(3.9+3.4*vowel+1.1*(1-low))*strength*(1-.59*hiss)
 width=6+(3.8-5.3*rounded)*np.sqrt(strength)
 teeth=np.clip(.39+.62*hiss-.24*rounded,0,1)
 return np.column_stack([opening,width,teeth,.6*vowel,rounded]).round(3).tolist()
