from tider import *
from itertools import groupby
import re
script=(Path(__file__).resolve().parents[1]/'manus-v9.txt').read_text()
dialogue=[(a[0],b) for a,b in re.findall(r'^(EMMA|INGRID)\n(.+)$',script,re.M)]
def passages(seq):return [(who,' '.join(b for _,b in parts)) for who,parts in groupby(seq,key=lambda r:r[0])]
captions=[(r[2],r[3].replace('|',' ')) for r in rows if len(r)>3]
assert passages(dialogue)==passages(captions)
assert re.findall(r'^    ANTON\n    (.+)$',script,re.M)==['du kände väl alexandra', 'kan du fixa lista?']
print(len(dialogue),'repliker,',len(captions),'textskyltar,',length,'bildrutor')
