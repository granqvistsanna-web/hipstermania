"""Regi 2. Följ Emmas blick ner till seminariebordet och tillbaka till henne när hon spelar Lovisa."""
from minne_v02 import *
def scene(n,k,t):
 assert n==4
 return shot(k,t) if SEAT<=k<STOP else a.scene(n,k,t)
def write():
 assert SEAT==705 and STOP==760
 render('prov/v12/04.mp4',674,865,scene,15,extra=('-force_key_frames','expr:eq(n,31)+eq(n,86)'))
if __name__=='__main__':write()
