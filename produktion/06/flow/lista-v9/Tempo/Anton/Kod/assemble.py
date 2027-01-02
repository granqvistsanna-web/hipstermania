"""Ett enda montage från huvudfilmen, dejten och de två sms:en."""
from edit import *
from detalj import brake,glance,final_look,eyebrow
from fix import extended
import ringar,mobil,reaktion,axel
from timing import AXEL,BLACK,TOTAL
def detail(a,b,source,fx):
 for i,raw in enumerate(source,a):
  yield fx(i,raw)
 assert i==b-1
# Alla slutrutor är exklusiva. Tidslinjen gäller den levererade filmen.
ranges=[(209,251,'ljus'),(514,587,'text'),(773,821,'bryn'),(2019,2054,'kort'),(2501,2509,'lang'),
        (3021,3044,'ogon'),(3044,mobil.START,'hopp'),(mobil.START,mobil.SLUT,'meddelanden'),
        (mobil.SLUT,3161,'omlasning'),(3161,AXEL,'sista'),(AXEL,BLACK,'axel')]+[(a,b,f'dejt{j}') for j,(a,b,_,_) in enumerate(dates)]
# De övriga tagningarna med Ingrid hämtas direkt ur huvudfilmen.
# Dela vid tidigare effektklipp för att bara koda varje bild en gång.
def source_offset(i):
 return 0 if i<2024 else 8 if i<2509 else 3
def extra_parts():
 covered=set(i for l,r,_ in ranges for i in range(l,r))
 for left,right in ringar.frames_in_scene:
  start=None
  for i in range(left,right+1):
   if i<right and i not in covered:
    if start is None:start=i
   elif start is not None:
    yield start,i,'guld'+str(start)
    start=None
extra={name:(a,b) for a,b,name in extra_parts()}
ranges.extend((a,b,name) for name,(a,b) in extra.items())
ranges.sort()
assert all(x[1]<=y[0] for x,y in zip(ranges,ranges[1:]))
assert ringar.visible<=set(i for a,b,_ in ranges for i in range(a,b))
ranges=[(a,b,name+'.mp4') for a,b,name in ranges]
def select(name):
 a,b=next((x,y) for x,y,part in ranges if part==name)
 for i,pic in enumerate(shot(name),a):
  yield mobil.surface(i,ringar.apply(i,reaktion.play(i,pic)))
 assert i==b-1
def shot(name):
 if name=='meddelanden.mp4':return mobil.messages()
 if name in ('hopp.mp4','omlasning.mp4'):
  a,b=(3044,mobil.START) if name=='hopp.mp4' else (mobil.SLUT,3161)
  return frames(f,a+3,b+3)
 if name.startswith('guld'):
  a,b=extra[name[:-4]]
  offset=source_offset(a)
  return frames(f,a+offset,b+offset)
 if name.startswith('dejt'):return story(int(name[4]))
 if name=='ljus.mp4':return detail(209,251,frames(f,209,251),brake)
 if name=='text.mp4':return text()
 if name=='bryn.mp4':return detail(773,821,frames(f,773,821),eyebrow)
 if name=='kort.mp4':return pause()
 if name=='lang.mp4':return extended()
 if name=='ogon.mp4':return detail(3021,3044,lips(),glance)
 if name=='sista.mp4':return ending()
 if name=='axel.mp4':return axel.continue_shot()
 raise ValueError(name)
def ending():
 # Byt endast textytan fram till ”Äntligen.” Behåll det färdiga originalets
 # färg, korn och skuggor utanför texten och använd befintligt blickskifte.
 clean=frames(p/'003-Lista-utan-text.mp4',3164,3210)
 for n,pic in enumerate(frames(f,3164,3234),3161):
  if n<3207:
   back=next(clean)
   for ch,(dst,src) in enumerate(zip(planes(pic),planes(back))):
    step=1 if ch==0 else 2
    dst[162//step:442//step]=src[162//step:442//step]
   caption(n,pic)
  yield final_look(n,pic)
 assert next(clean,None) is None
def segments():
 cursor=0
 for a,b,name in ranges:
  if cursor<a:
   offset=source_offset(cursor)
   yield cursor,a,f,cursor+offset
  yield a,b,name,0
  cursor=b
 assert cursor==BLACK
 yield BLACK,TOTAL,f,AXEL+3
def assemble():
 parts=[]
 for a,b,source,start in segments():
  if isinstance(source,Path):parts.append(cut(start,start+b-a,source))
  else:parts.append(source)
 join('ready',parts,'audio.m4a')
if __name__=='__main__':
 start=time.monotonic()
 for a,b,name in ranges:
  if sys.argv[1:] and name not in sys.argv[1:]:continue
  print(a,b,name,round(time.monotonic()-start,1),flush=True)
  encode(name,select(name))
 assemble()
