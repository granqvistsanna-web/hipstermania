"""Montera 002 Tempo med textkontroll, ljudprov och fullständig avkodning."""
import argparse, subprocess, wave, collections, os
from schema import (np, read, base, prod, order, original, v5, parts, cache, out,
                    source, cues, texter, json, stamp, subs, snitt, svar, aktiva, first, last, repfirst, replast,
                    dorrstart, dorrbyte, kalltid, here)
from mix import ref_omtag
from export import ff, test, probe, deliver, digest
from ljud import read as pcm

version='002-TikTok-Tempo-v8'
variant={'paper':'','clean':'-utan-figurtextur','polished':'-polerad'}[os.environ.get('CHARACTER_LOOK','paper')]
name=version+variant
target=cache/(name+'.mp4')

def assemble():
    rows=[]
    clips=[]
    for k,n,a,b in parts:
        clip=cache/f'film{k}.mp4'
        data=read(f'data{k}.json')
        info=probe(clip)[0]
        assert [f['tick'] for f in data]==list(range(a,b)),(k,'tider')
        assert [f['frame'] for f in data]==order[a:b],(k,'källa')
        assert len(data)==int(info['nb_frames']) and info['r_frame_rate']=='24/1',info
        assert (info['width'],info['height'],info['codec_name'])==(1080,1920,'h264')
        for f in data:
            i=f['frame']
            orig=i-40 if i<90 else v5['rows'][i][0] if i<4000 else 3784+i-4000
            rig={23:21,24:22,25:20,26:23,27:24}.get(n,n)
            if out[3324]<=f['tick']<dorrbyte:
                assert f['dorrFortsattning']==i and rig==17
                orig=v5['rows'][3323][0]
            assert f['source']==orig and f['shot']==rig,(i,f['source'],orig,rig,f['shot'])
            assert all(0<=idx<96 for idx in f['sources'].values())
            if f.get('take',[None])[0] in ('11','17','32','46') and (i<4000 or 4026<=i<4090):
                j=i if i<4000 else i-26
                _,_,_,who,mouth=v5['rows'][j]
                assert abs(f['mun'+who][0]-mouth[0])<.001,(i,who,f['mun'+who],mouth)
            if 'text' in f:
                pt,x0,y0,x1,y1,lines=f['text']
                assert 1<=len(lines)<=2 and pt>=54,(i,f['text'])
                assert 72<=x0<x1<=931 and 204<=y0<y1<=409,(i,f['text'])
                A,B,text=f['cue']
                assert A<=i<B and ' '.join(lines)==text,(i,lines,text)
            else:assert 'cue' not in f,i
        clips.append(f"file '{clip.name}'\nduration {len(data)/24:.9f}\n")
        rows+=data
    assert len(rows)==len(set(f['frame'] for f in rows))==len(order)
    assert np.all(np.diff(source)>0) and sum(np.diff(source)>1)==len(snitt)
    assert len({key for f in rows for key in f['sources']})==17
    assert {f.get('textfarg') for f in rows if 'text' in f}=={'#fff7e7'}
    assert {f.get('markering') for f in rows if 'tally' in f}=={'#fff7e7'}
    assert all(('lugg' in f)==('ringar' in f) for f in rows)
    for f,g in zip(rows,rows[1:]):
        if g['frame']!=f['frame']+1 or f['shot']!=g['shot'] or f.get('klipp')!=g.get('klipp'):continue
        if max(abs(x-y) for x,y in zip(f['view'][:3],g['view'][:3]))>=28:continue
        for who in 'EI':
            a,b=f.get(who),g.get(who)
            if not isinstance(a,list) or not isinstance(b,list) or a[-2]!=b[-2]:continue
            assert np.hypot(a[0]-b[0],a[1]-b[1])<10,(g['frame'],who,a,b)
    F={r['frame']:r for r in rows}
    assert [F[j]['count'] for j in (281,303,321,4000,4018,4025)]==[2,2,2,1,1,1]
    # Samma paket i handen, under båda öppningarna och när hon räcker
    # fram det. Locket får aldrig studsa tillbaka under själva öppningen.
    assert {r['frame'] for r in rows if 'askHand' in r}=={
        r['frame'] for r in rows if r.get('lederE',[None])[0] in ('Emma-paket','F10')}
    assert {r['askHand'][1] for r in rows if 'askHand' in r}==set(range(11))
    for a,b,n in [(281,325,2),(4000,4026,1)]:
        lid=[F[j]['ask'][2] for j in range(a,b)]
        assert all(F[j]['ask'][:2]==[n,1] and F[j]['count']==n for j in range(a,b))
        assert lid[0]==0 and lid[12]==1 and min(np.diff(lid))>=0
    # Efter närbilden kommer båda ärmar och fingrar från Emma-paket.
    # Ingen andra arm eller extra hand ovanpå källan.
    for j in range(4026,4096):
        f=F[j]
        ix=min(95,47+j-4026)
        assert f['ask']==[1,0,1] and f['askHand'][0]==ix
        assert f['sources']['Emma-paket']==ix and len(f['sources'])==2
        assert f['lederE']==['Emma-paket',ix,0,0]
        assert 'offer' not in f and 'held' not in f
    # Låt rörelsen ensam berätta mellan ”Ja.” och frågan om fönstret.
    drop=[r for r in rows if 'fimpTid' in r]
    assert len(drop)==30 and [f['tick'] for f in drop]==list(range(cues[72][1],cues[73][0]))
    assert not any('text' in r for r in drop)
    assert min(np.diff([r['fimpTid'] for r in drop]))>0
    assert [next(j for j,r in enumerate(drop) if r[h]['Y']>=303) for h in 'BA']==[8,22]
    assert drop[8]['A']['Y']==185 and drop[22]['B']['Y']==257
    assert len([r for r in rows if 'rear' in r])==40
    assert {r['tally'] for r in rows if 'tally' in r}==set(range(10))
    assert all(F[j]['hallen'][0]==F[j]['sources']['F12']==j-1204 for j in range(1207,1275))
    assert any('hals' in F[j] for j in range(72,90))
    assert 'lugg' in F[165] and 'ringar' in F[1435]
    assert [F[i]['citatFingrar'] for i in [1445,1451,1467]]==[21,29,21]
    assert not any('handoff' in f for f in rows)
    tagning=read('tempo.json')['omtag']
    for key,a,b,poses in [('ingridNy',first,last,tagning['mouth']),
                           ('repar',repfirst,replast,tagning['repar']['mouth'])]:
        assert [f['tick'] for f in rows if key in f]==list(range(a,b))
        assert [f[key] for f in rows[a:b]]==[[k,*m[:4]] for k,m in enumerate(poses)]
        assert all(f['munI'][0]==f[key][1] for f in rows[a:b])
    assert all(f['sources']['F03']==f['citatFingrar'] for f in rows if 'citatFingrar' in f)
    # Samma, obrutna cigarett från mungipan under båda luftcitaten.
    hold=[f for f in rows if 'cigg' in f]
    assert [f['tick'] for f in hold]==list(range(first+42,first+88))
    x,y,u,v,a=np.array([f['cigg'] for f in hold]).T
    assert np.allclose(np.hypot(u-x,v-y),47.6)
    assert np.max(np.hypot(np.diff(x),np.diff(y)))<2.1
    assert np.all((x>138)&(x<151)&(y>180)&(y<190)&(a>157)&(a<170))
    guests=read('gaster.json')
    assert [g['j'] for g in guests]==list(range(96))
    for g in guests:
        assert len(g['noses'])==2 and all(len(p)==3 for p in g['noses'])
        assert all(p[0][0]<p[1][0]>p[2][0] and p[0][1]<p[1][1]<p[2][1] for p in g['noses'])
        assert .74<g['hat'][-1]<1.26
    assert F[1661]['spar'][3]==F[1668]['spar'][3]==1
    assert all(F[j]['vagn']==[315,11,'Saltholmen',57] for j in range(1646,1680))
    assert all('phone' in F[j] for j in range(1847,1926))
    assert all(F[j]['insta'][1:]==[0,0,42,140] for j in range(1847,1899))
    assert all(F[j]['ig2014']==[1,0] for j in range(1847,1899))
    assert all(F[j]['ig2014']==[0,1] for j in range(1910,1926))
    assert all(F[j]['grepp'][1]>43 for j in range(1847,1898))
    assert all(F[j+1]['insta'][1]>F[j]['insta'][1] for j in range(1898,1910))
    assert F[1910]['insta'][1]==1 and 'pixels' not in F[1909]
    assert F[1925]['pixels']==26 and F[2057]['arm']>F[2037]['arm']
    assert not any('duva' in f for f in rows)
    assert F[2205]['ratta'][0]<F[2227]['ratta'][0]==F[2238]['ratta'][0]<F[2262]['ratta'][0]
    assert F[2228]['ratta'][2]>.9
    assert all(f.get('smsKontakt')=='Basisten' for f in rows if f['shot'] in (4,19))
    # Direkt till inandningen före P3. Endast en blinkning över skarven.
    assert not set(range(*svar)).intersection(F)
    assert F[2787]['tick']+1==F[2876]['tick']==aktiva[67][0]==aktiva[64][1]
    assert F[2781]['rummet']==1 and F[2787]['rummet']==0
    assert F[2787]['poseE'][:2]==F[2876]['poseE'][:2]
    assert F[2784]['munE'][3]==1 and all(F[j]['munE'][3]==0 for j in range(2876,2886))
    assert F[3242]['dorr'][0]==0 and F[3257]['dorr'][0]>180
    assert all(F[i]['dorr'][3]==F[i]['dorr'][4] for i in range(3242,3324))
    assert F[3313]['dorr'][-1]==1 and 'text' not in F[3313]
    door=rows[dorrstart:dorrbyte]
    assert len(door)==101 and all(f['shot']==17 for f in door)
    # 26 rutor i full förvåning, med två blickskiften innan dörren går.
    assert [f['dorr'][-1] for f in door[69:95]]==[1]*26
    assert [door[j]['forvanad'][0] for j in (73,78,87)]==[0,1,0]
    assert door[89]['forvanad'][1]==1 and all(f['forvanad'][3]==0 for f in door[69:94])
    assert all(f['dorr'][0]==181 for f in door[69:93])
    assert door[92]['view'][1]<door[73]['view'][1]
    assert all(f['dorr'][3]==f['dorr'][4] for f in door)
    assert all(f['view'][-1]=='J' and 'text' not in f for f in door[71:])
    assert all(a['dorr'][0]>b['dorr'][0] for a,b in zip(door[92:99],door[93:100]))
    assert F[3341]['dorr'][0]==F[3342]['dorr'][0]==0 and F[3343]['shot']==18
    assert [f['tick'] for f in rows if f.get('knack',[0,0])[1]]==[out[3572],out[3584]]
    assert [f['knack'][0] for f in rows if 'knack' in f]==list(range(22))
    for f in rows:
        assert ('knack' in f)==('knackHand' in f)
        if 'knackHand' in f:
            person,x,y,d=f['knackHand']
            assert person=='Emma' and f['sources']['F09']==95
            assert d>=0 and (d==0)==bool(f['knack'][1])
            if d==0:assert 190<x<238 and 365<y<405
    assert F[3575]['knackHand'][3]>=1
    assert F[3572]['knack'][4]<F[3584]['knack'][4] and F[3592]['knack'][2]<F[3584]['knack'][2]
    assert [F[i]['lyssnat'][:2] for i in (2948,2949,2973,2982,3000)]==[[0,0],[1,0],[1,1],[0,1],[0,1]]
    assert F[2949]['tryck'][0]==F[2982]['tryck'][0]==1
    assert max(np.diff([r['rear'] for r in rows if 'rear' in r]))<=3
    assert [F[j]['sms'] for j in (3384,3385,3386,3419,3420,3455)]==[0,0,1,1,2,2]
    assert not any('text' in f for f in rows if f['shot']==19)
    assert all('kitchen' in F[j] for j in [3506,3862])
    assert max(F[i]['ansats'][0] for i in range(3755,3816))==20
    assert F[3783]['ansats'][0]>F[3803]['ansats'][0]<F[3815]['ansats'][0]
    assert all(F[i]['give']<=F[i+1]['give'] for i in range(3880,3920))
    for i in range(3854,3866):
        x,y,u,v,*_=F[i]['jacka']
        assert (x,y)==(u,v)
    assert F[3854]['jacka'][1]-F[3865]['jacka'][1]>60
    assert F[3938]['spricka']<.01 and F[3953]['spricka']>.9 and F[3999]['spricka']<.12
    assert F[4026]['head3'][1]>190 and F[4095]['head3'][1]<170
    assert F[4094]['humorI'][1]>6 and F[4094]['humorE'][1]>5
    with wave.open(str(cache/'Tempo.wav')) as wav:
        assert wav.getframerate()==48000 and wav.getnchannels()==2
        assert len(rows)*2000==wav.getnframes()
    actual=[]
    for ix,r in enumerate(rows):
        if 'cue' not in r:continue
        if actual and actual[-1][3]==r['cue'] and actual[-1][1]==ix:
            assert r['text'][-1]==actual[-1][2]
            actual[-1][1]=ix+1
        else:actual.append([ix,ix+1,r['text'][-1],r['cue']])
    assert [[a,b,lines] for a,b,lines,_ in actual]==texter
    assert len(texter)==88 and [(a,b,lines) for a,b,lines in texter]==subs(cache/'Tempo.srt')
    assert [i for i in aktiva if kalltid(i)[0]!='Dela']==[31,32,33,34,36,41]
    assert len(aktiva)==87 and [r[0] for r in read('orden.json')]==list(aktiva)
    seq=cache/'Tempo.ffconcat'
    seq.write_text('ffconcat version 1.0\n'+''.join(clips))
    (cache/'bilder.json').write_text(json.dumps(rows,ensure_ascii=False))
    count=collections.Counter(f['klipp'] for f in rows if 'klipp' in f)
    print(len(rows),'rutor',len(parts),'delar',len(texter),'textblock',dict(count),flush=True)
    return seq

def build(seq):
    if variant:
        # Varje scen är redan kodad i full upplösning. Kopiera bild och
        # den godkända mixen utan en extra komprimering av hår och konturer.
        original=prod/(version+'.mp4')
        assert digest(original.with_suffix('.srt'))==digest(cache/'Tempo.srt')
        ff('-f','concat','-safe',1,'-i',seq,'-i',original,
           '-map','0:v','-map','1:a','-c','copy',
           '-bsf:v','h264_metadata=colour_primaries=1:transfer_characteristics=1:matrix_coefficients=1:video_full_range_flag=0',
           '-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-color_range','tv',
           '-movie_timescale',48000,'-movflags','+faststart+write_colr',
           '-metadata','title=Hipstermania 002 · Balkongen · Tempo 8 '+variant[1:].replace('-',' '),
           '-metadata:s:a:0','language=swe',target)
        return
    # De färdiga scenerna är BT.709. Låt inte en äldre jpeg-profil ta över.
    ff('-f','concat','-safe',1,'-i',seq,'-i',cache/'Tempo.wav',
       '-map','0:v','-map','1:a',
       '-vf','sidedata=mode=delete:type=ICC_PROFILE,setparams=range=limited:color_primaries=bt709:color_trc=bt709:colorspace=bt709',
       '-c:v','libx264','-preset','medium','-threads',4,'-crf',18,
       '-profile:v','high','-level','4.1','-maxrate','13500k','-bufsize','27000k',
       '-pix_fmt','yuv420p','-g',48,'-c:a','aac','-b:a','224k',
       '-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-color_range','tv',
       '-movie_timescale',48000,'-movflags','+faststart+write_colr','-progress',cache/'kodning.log',
       '-metadata','title=Hipstermania 002 · Balkongen · Tempo','-metadata:s:a:0','language=swe',target)

def verify():
    test(target,len(order))
    # Avkoda AAC. Jämför varje textblocks ljud med den använda tagningen,
    # inklusive det första och sista aktiva talet, efter att bilden komprimerats.
    aac=cache/'kontroll.pcm'
    ff('-i',target,'-map','0:a:0','-f','f32le','-c:a','pcm_f32le',aac)
    mixed=np.fromfile(aac,dtype='<f4').reshape(-1,2)
    assert 0<=len(mixed)-len(order)*2000<1024
    mixed=mixed[:len(order)*2000].reshape(-1,2000,2)
    reference=pcm(cache/'Balkongen.wav').reshape(-1,2000,2)
    master=pcm(cache/'Tempo.wav').reshape(-1,2000,2)
    missing=set(range(len(base)))-set(source)
    levels=20*np.log10(1e-8+np.sqrt(np.mean(reference**2,axis=(1,2))))
    # Lyssna även efter körens faktiska klang i den kodade filmen.
    start=out[3386]
    choir=pcm(here/'omtag/Anglakor.wav')
    sound=mixed[start:out[3458]].reshape(-1,2)[:len(choir)]
    similarity=np.corrcoef(choir.ravel(),sound.ravel())[0,1]
    assert similarity>.948 and len(choir)==129600,(similarity,len(choir))
    print('Kör vid första sms',stamp(start),round(similarity,5),flush=True)
    fresh=ref_omtag()
    results=[]
    # Lyssna även efter ett för tidigt dörrslag under Johans tysta blick.
    quiet=mixed[dorrstart+73:dorrstart+97]
    assert np.max(np.std(quiet,axis=(1,2)))<.009
    assert np.max(abs(mixed[dorrstart+98:dorrbyte+1]))>.05
    for n,(a,b,lines) in aktiva.items():
        a0,b0,script=original[n-1]
        take,left,right=kalltid(n)
        if n in fresh:
            ref_audio=fresh[n]
            assert take.startswith('Ingrid 1') and len(ref_audio)==b-a==right-left
        else:
            assert lines==script and take=='Dela'
            if n==74:
                # S-et leder över klippet före skylten. Testa också de fyra
                # rutorna här där ansatsen ligger kvar i den färdiga mixen.
                assert left-a0==4 and source[a-4:a]==list(range(a0,left))
                lead=reference[a0:left].ravel()
                assert np.corrcoef(lead,mixed[a-4:a].ravel())[0,1]>.95
            if n==35:assert np.max(levels[right:b0])<-41
            if n==77:
                assert base[right]==3384 and np.max(levels[right:right+2])<-41
            if n==76:
                # Därefter börjar bara klicket i dörren som följer Johan.
                assert base[right]==3313 and np.max(levels[right:right+3])<-41
            kept=source[a:b]
            removed=sorted(missing.intersection(range(left,right)))
            assert all(levels[t]<-41 for t in removed),(n,removed,levels[removed])
            assert kept==sorted(set(range(left,right))-set(removed))
            ref_audio=reference[kept]
        ref=ref_audio.reshape(-1,2).mean(axis=1)
        dst=mixed[a:b].reshape(-1,2).mean(axis=1)
        enc=master[a:b].reshape(-1,2).mean(axis=1)
        sim=float(np.corrcoef(ref,dst)[0,1])
        encSim=float(np.corrcoef(enc,dst)[0,1])
        voice=np.flatnonzero(20*np.log10(1e-8+np.sqrt(np.mean(ref_audio**2,axis=(1,2))))>-32.5)
        assert len(voice)>0,(n,script)
        ends=[]
        for edge in [voice[0],voice[-1]]:
            sl=slice(2000*edge,2000*(edge+1))
            ends.append(float(np.corrcoef(ref[sl],dst[sl])[0,1]))
        assert sim>.964 and encSim>.985 and min(ends)>.77,(n,script,sim,encSim,ends)
        results.append([n,stamp(a),stamp(b),' '.join(lines),round(sim,5),round(encSim,5),*[round(v,5) for v in ends]])
    (cache/'verifierat.json').write_text(json.dumps(results,ensure_ascii=False,indent=1))
    print('Avkodad AAC mot respektive tagning och mot nya mastern. Lägsta likhet per block samt orddelar',
          [min(x[j] for x in results) for j in (4,5,6,7)],flush=True)
    aac.unlink()
if __name__=='__main__':
    args=argparse.ArgumentParser()
    args.add_argument('--kontroll',action='store_true')
    args.add_argument('--leverera',action='store_true')
    opts=args.parse_args()
    seq=assemble()
    if not opts.kontroll:build(seq)
    verify()
    if opts.leverera:
        for path,filename in [(target,target.name),(cache/'Tempo.srt',name+'.srt')]:
            deliver(path,prod/filename)
            print(filename,digest(path))
