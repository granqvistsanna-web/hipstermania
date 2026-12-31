from read import *
# Borttagna intervall i publicerade 001. Exklusiv utpunkt. Jämnt antal
# bildrutor ger hela ljudsampel i 44,1 kHz även vid 24 b/s.
gaps=[(48,70),(95,121),(375,383),(418,438),(466,480),
 (675,683),(805,825),(887,891),(925,929),(1015,1019),(1057,1061),(1107,1111),(1219,1223),(1294,1298),(1321,1327),
 (1434,1438),(1652,1658),(1813,1817),(1849,1861),(1935,1939),(2063,2067),(2146,2154),(2173,2183),
 (2318,2324),(2353,2359),(2417,2427),(2499,2515),(2652,2660),
 (2854,2858),(2885,2895),(2914,2924),(2974,2984),(3013,3031),(3107,3119),
 (3260,3280),(3403,3407),(3679,3685),(3871,3875),(3975,3979),(4027,4031),(4148,4152),
 (5176,5180),(5192,5220),(5260,5272),(5322,5324),
 (5346,5362),(5418,5426),(5483,5517)]
# Redigeringen startar i gatudörren. Pauserna efter telefonen och nicken får andas.
keep=[];prev=0
for u,v in gaps+[(5529,5529)]:
 assert u>=prev and (v-u)%2==0
 keep.append((prev,u));prev=v
timeline=[j for a,b in keep for j in range(a,b)]
N=len(timeline)
def dest(j):
 return j-sum(max(0,min(j,v)-u) for u,v in gaps)
def ms(k):
 t=round(k*1000/24)
 return f'{t//3600000:02}:{t//60000%60:02}:{t//1000%60:02},{t%1000:03}'
# Inledande konsonant, upptakt eller svarsljud, per textblock.
starts=[147,189,245,314,362,523,575,628,649,687,716,769,831,854,893,932,984,1020,1062,1113,1130,1167,1226,1273,1299,1332,1368,1400,1439,1488,1584,1668,1696,1744,1822,1864,1941,1987,2030,2068,2115,2186,2239,2261,2327,2362,2449,2478,2518,2579,2636,2664,2689,2737,2779,2831,2900,2927,2987,3035,3073,3121,3159,3200,3283,3311,3352,3410,3466,3525,3557,3592,3662,3688,3715,3814,3878,3940,3980,4001,4057,4077,4106,4125,4155,4173,4238,4288,4335,4406,4454,4522,4610,4648,4707,4742,4782,4804,4846,4886,4928,4954,4994,5042,5075,5142,5224,5278,5370,5437]
assert len(starts)==110
ends={5:381,12:809,31:1626,34:1795,35:1850,41:2151,51:2656,59:3016,61:3103,64:3231,68:3466,85:4173,97:4800,98:4827,109:5417,110:5457}
cues=[]
for n,a,b,s in rows:
 u=starts[n-1]
 v=ends.get(n,b)
 if n<110 and rows[n][2] and abs(b-rows[n][1])<=1 and n not in ends:
  v=min(starts[n],b+3)
 assert u<v and s.count('\n')<=1
 cues.append((n,dest(u),dest(v),s))
assert all(a[2]<=b[1] for a,b in zip(cues,cues[1:]))
out=Path('001-TikTok-Tempo')
if __name__=='__main__':
 e,ef=np.load('env.npy')
 for u,v in gaps:print((u,v),e[u:v].max().round(1),ef[u:v].max().round(1))
 print('frames',N,'duration',N/24)
 out.with_suffix('.srt').write_text(''.join(f'{n}\n{ms(u)} --> {ms(v)}\n{s}\n\n'for n,u,v,s in cues))
