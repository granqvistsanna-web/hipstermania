"""Läs de färdiga leveransfilerna, texten och de ledpositioner som ritades."""
import argparse, json, math, re, subprocess as sp
from collections import Counter, defaultdict
from pathlib import Path
import numpy as np
from captions import mapped, subtitles, timestamp
from edit import WORK, HERE, RATE, FPS, CUTS, frames, file, master, sample, segments, read, source, BLACK, END, REPLY, EXTRA, TAKE_PAUSE, CAUGHT_HOLD, from_source
from finish import probe


def movie(cut):
    path=file(cut).with_suffix('.mp4')
    n=frames(cut)
    v,a=probe(path)
    assert (v['codec_name'],v['width'],v['height'],v['pix_fmt'])==('h264',1080,1920,'yuv420p')
    assert all(v.get(k)=='bt709' for k in ('color_space','color_transfer','color_primaries'))
    assert v['time_base']=='1/24000' and v['r_frame_rate']==v['avg_frame_rate']=='24/1'
    assert int(v['nb_frames'])==n and int(v['duration_ts'])==n*1000
    assert (a['codec_name'],int(a['sample_rate']),a['channels'])==('aac',RATE,2)
    assert int(a['duration_ts'])==sample(n) and not float(a['start_time']) and not float(v['start_time'])
    with path.open('rb') as src:
        head=src.read(1048576)
        assert 0<head.index(b'moov')<head.index(b'mdat')
    cmd=['ffprobe','-v','error','-select_streams','v','-show_entries','packet=pts,duration','-of','csv=p=0',path]
    packets=sp.check_output(cmd,text=True).splitlines()
    pts=sorted(tuple(map(int,x.split(',')[:2]))for x in packets)
    assert pts==[(i*1000,1000)for i in range(n)]
    # Avkoda varje bild och alla ljudpaket. Leta även efter svarta rutor
    # och kontrollera att nivån håller efter omvandlingen till AAC.
    cmd=['ffmpeg','-hide_banner','-nostats','-xerror','-threads','3','-i',path,
         '-filter_threads','2','-vf','scale=144:256,blackdetect=d=0:pic_th=0.98:pix_th=0.06',
         '-af','ebur128=peak=true:framelog=verbose','-f','null','-']
    log=sp.run(cmd,check=True,stderr=sp.PIPE,text=True).stderr
    black=re.findall(r'black_start:([0-9.]+) black_end:([0-9.]+)',log)
    if cut=='Helfilm':
        assert len(black)==1 and round(float(black[0][0])*FPS)==master(BLACK),black
        assert abs(round(float(black[0][1])*FPS)-n)<=1,black
    else:assert not black,black
    assert int(re.findall(r'frame=\s*(\d+)',log)[-1])==n
    summary=log.split('Summary:')[-1]
    measure=lambda key:float(re.search(rf'{key}:\s+([-0-9.]+)',summary).group(1))
    db,peak=measure('I'),measure('Peak')
    assert -16.7<=db<=-15.5 and peak<=-1,(db,peak)
    return dict(bildrutor=n,sekunder=round(n/FPS,6),format='1080 × 1920, H.264, 24 fps, BT.709',
                tidssteg_ms=round(1000/FPS,6),svarta_rutor=END-BLACK if black else 0,
                ljud='AAC, stereo, 44.1 kHz',LUFS=db,dBTP=peak,LU=measure('LRA'),
                ljudfel_i_sampel=round(int(a['duration_ts'])-n*RATE/FPS,3),
                byte=path.stat().st_size)


def take(cut):
    # Pauserna har egna delrutor på skådespelarnas tidslinje.
    data=defaultdict(list)
    timeline=[]
    ranges=sorted(segments())
    for a,b in ranges:
        if not any(start<=a<b<=end for start,end in CUTS[cut]):continue
        n=master(b)-master(a)
        order=[round(j+t/length,4) for j in range(a,b)
               for length in (master(j+1)-master(j),)for t in range(length)]
        assert len(order)==n
        timeline+=order
        for tag,i,*row in json.loads((WORK/f'poses-{a}-{b}.json').read_text()):
            data[tag].append((i,*row))
    assert len(set(timeline))==len(timeline)==frames(cut)
    return timeline,data


def textcheck(cut,timeline,data):
    seen={i:row for i,*row in data['text']}
    assert len(seen)==len(data['text'])
    lines=mapped(cut,subtitles())
    srt=file(cut).with_suffix('.srt').read_text().strip().split('\n\n')
    assert len(lines)==len(srt)
    limits=[]
    for index,(a,b,spoken) in enumerate(lines):
        nr,clock,copy=srt[index].split('\n',2)
        assert int(nr)==index+1 and clock==timestamp(a)+' --> '+timestamp(b)
        assert spoken.split()==copy.split()
        for i in timeline[a:b]:
            size,x,y,right,bottom,line=seen.pop(i)
            assert size>=58 and x>=80 and right<=922 and y>=220 and bottom<=400,(i,line)
            assert 0<len(line)<=2 and '\n'.join(line)==copy,(i,line,copy)
            limits.append([size,x,y,right,bottom])
    assert not seen
    s,x,y,_,_=np.min(limits,axis=0).tolist()
    _,_,_,right,bottom=np.max(limits,axis=0).tolist()
    return dict(texter=len(lines),textade_rutor=len(limits),minsta_grad_px=s,
                textomraade_px=[x,y,right,bottom])


def performance(data):
    dist=math.dist
    hoses=data['hose']
    # ramarna har världskoordinater. Mät mot den riktiga manschettpunkten.
    err=max(row[-2] for row in hoses)
    span=max(dist(row[3:5],row[7:9])for row in hoses)
    assert err<=.0001 and span<=187.01
    assert all(.01<r[-3]<=187.01 for r in hoses)
    for i,angle,wx,wy,hx,hy in data['handle']:
        co,si=math.cos(math.radians(angle)),math.sin(math.radians(angle))
        assert dist((wx,wy),(618-72*co+4*si,246-72*si-4*co))<.001
        assert dist((hx,hy),(618-50*co,246-50*si))<.001
    angles=[a for i,a,*_ in data['handle']]
    # Samma bild som de två metallslagen i ljudeffekterna.
    press=master(3335)-master(3327)
    assert angles[0]==0 and angles[press]==-17 and angles[press+9]==-19.04
    pulls=[r[1]<-11 for r in data['handle']]
    assert sum(a and not b for a,b in zip(pulls,[False]+pulls))==2
    assert sum(k==m==1 for i,x,y,k,m,*_ in data['two'])>=22
    contacts=defaultdict(int)
    for i,kind,x,y,angle,left,right in data['pass']:
        if left[3]==right[3]==1:
            for grip in (left,right):assert dist(grip[:3],[x,y,angle])<.001
            contacts[kind]+=1
    assert contacts['håll']>=8 and contacts['våra']>=6
    return dict(armkurvor=len(hoses),max_fel_handled=err,max_axel_handled=round(span,3),
                tryck_paa_handtaget=2,gemensamma_grepp=dict(contacts))


def beer(data,full):
    # -1 är skådespelarens högerarm. Använd ritade handlovar och
    # ärmarnas tangenter, oberoende av styrpunkterna för armbågen.
    arms={(i,role,d):row for i,role,d,*row in data['hose'] if 2527<=i<2903 or 4784<=i<4833}
    def locate(i,role,d,x,y,angle,level):
        wx,wy,_,_,axis=arms[i,role,d][-5:]
        t=math.radians(angle)
        pos=(x+d*27*math.cos(t)-level*math.sin(t),y+d*27*math.sin(t)+level*math.cos(t))
        err=math.dist((wx,wy),pos)
        assert err<.001,(i,role,d,err)
        return err,abs((axis-angle-(180 if d==1 else 0)+180)%360-180)

    shared=[(i,x,y,a,low,high) for i,kind,x,y,a,low,high in data['pass'] if kind=='våra']
    assert [r[0] for r in shared]==list(range(4804,4833))
    errors,flex,steps=[],[],[]
    both=[]
    for i,x,y,a,low,high in shared:
        assert max(low[3],high[3])==1
        if low[3]==high[3]==1:
            both.append(i)
            assert low[4]-high[4]>=32
        for role,d,pose in [('E',-1,low),('I',1,high)]:
            tx,ty,tilt,grip,level=pose
            err,angle=locate(i,role,d,tx,ty,tilt,level)
            errors.append(err)
            if grip==1:
                assert math.dist((tx,ty,tilt),(x,y,a))<.001
                flex.append(angle)
            if i>4804:
                steps.append(math.dist(arms[i,role,d][4:6],arms[i-1,role,d][4:6]))
    assert both==list(range(4812,4819)) and max(flex)<32 and max(steps)<16
    assert all(arms[i,r,d][3]>arms[i,r,d][5] for i in both for r,d in [('E',-1),('I',1)])
    # En enda lätt knack med vänster hand före ”Hallå?”. Ölen stannar i höger.
    first={(i,d):kind for i,role,d,kind,*_ in data['arm'] if role=='I' and 2439<=i<2512}
    assert all(first[i,-1]=='can' for i in range(2439,2512))
    hits=[]
    assert [r[0] for r in data['enkelknack']]==list(range(2439,2512))
    for i,d,x,y,angle,axis,gap in data['enkelknack']:
        assert d==1 and first[i,d]=='knock' and gap>=-.001
        if gap<.001:hits.append(i)
    assert hits==[2452]
    assert all(y>380 for i,d,x,y,*_ in data['enkelknack'] if i>=2492)
    for i,role,d,kind,*_ in data['arm']:
        if 4869<=i<5129 and role in ('E','I'):
            assert kind==('can' if d==1 else 'rest'),(role,i,d,kind)
    result=dict(gemensamt_grepp_rutor=len(both),max_greppfel=round(max(errors),5),
                max_vinkel_handled_grader=round(max(flex),2),max_steg_handled=round(max(steps),2))
    if full:
        assert [r[0] for r in data['byte']]==list(range(2527,2570))
        change=[]
        for i,x,y,a,left,right in data['byte']:
            assert left[0]==1 and right[0]==-1 and max(left[3],right[3])==1
            if left[3]==right[3]==1:change.append(i)
            for d,_,_,k,level in (left,right):
                if k==1:locate(i,'I',d,x,y,a,level)
        assert change==list(range(2546,2552))
        strikes=[]
        assert [r[0] for r in data['slag']]==list(range(2588,2903))
        for i,r,l,wx,wy,pose,axis,cx,cy,angle,hit,gap in data['slag']:
            assert (r,l)==(-1,1)
            locate(i,'I',l,cx,cy,angle,42)
            assert math.dist(arms[i,'I',r][4:6],(wx,wy))<.001
            if hit:
                assert abs(gap)<.001 and pose==0
                strikes.append(i)
            else:assert gap<0
        assert strikes==[2633,2641,2882,2892]
        result['knackningar']=dict(traeffar_sekunder=[round(master(i)/FPS,3)for i in strikes],
                                    dubbelt_grepp_vid_handbyte_rutor=len(change))
    return result


def card(data):
    sleeves={i:row for i,*row in data['sleeve']}
    fingers={i:row for i,*row in data['pinch']}
    assert sleeves.keys()==fingers.keys()==set(range(3526,3670))
    # Båda ska rymmas tillsammans med givaren tills vi klipper in på greppet.
    heads={(i,role):x for i,role,x,*_ in data['head']}
    view={i:(x-w/2,x+w/2) for i,shot,x,w,_ in data['cam']}
    for i in range(3526,3623):
        left,right=view[i]
        assert left<sleeves[i][0]<heads[i,'E']<heads[i,'I']<right
    worst_angle=worst_slip=0.
    speeds=[]
    last=None
    for i,pose in sorted(sleeves.items()):
        sx,sy,ex,ey,wx,wy,axis,D,err=pose
        x,y,tilt,axis2,closed,tx,ty=fingers[i]
        # De två segmentens längd är konstant även i lyftets ytterlägen.
        assert abs(math.dist((sx,sy),(ex,ey))-95)<.001 and abs(math.dist((ex,ey),(wx,wy))-91)<.001
        assert err==0 and (wx,wy,axis)==(x,y,axis2)
        worst_angle=max(worst_angle,abs(tilt-axis))
        a=math.radians(tilt)
        if closed==1:
            thumb=(x+29*math.cos(a)+6*math.sin(a),y+29*math.sin(a)-6*math.cos(a))
            worst_slip=max(worst_slip,math.dist(thumb,(tx,ty)))
        if last:speeds.append(math.dist(last,(x,y)))
        last=(x,y)
    assert worst_angle<30 and worst_slip<.001 and max(speeds)<17
    assert all(fingers[i][4]==1 for i in range(3640,3645)) and fingers[3659][4]==0
    return dict(rutor=len(sleeves),max_vinkel_handled_grader=round(worst_angle,2),
                max_fel_tumgrepp=round(worst_slip,5),max_steg_handled=round(max(speeds),2))


def voices(cut,timeline):
    # Jämför varje separat tagning med den färdiga AAC-filen. Även
    # tysta inledningar och pauser räknas vid kontrollen av synk.
    from mix import dry_voice,band
    from scipy.signal import correlate
    cmd=['ffmpeg','-v','error','-i',file(cut).with_suffix('.mp4'),'-vn','-ac','1',
         '-ar',str(RATE),'-f','f32le','-']
    y=np.frombuffer(sp.check_output(cmd),'<f4')
    # Bilden där knogen når dörren ska även ha ljudets enda anslag.
    peaks=[np.max(np.abs(y[sample(timeline.index(i)):sample(timeline.index(i+1))]))
           for i in range(2444,2457)]
    assert [2444+i for i,v in enumerate(peaks) if v>.14]==[2452],(cut,peaks)
    offsets={source(i):j for j,i in enumerate(timeline) if int(i)==i}
    scores={}
    for a,b,tag,*_ in read('klipp'):
        if not tag[0].isdigit() or a not in offsets:continue
        x=band(dry_voice(tag)[0],69 if tag in ('41','48') else 81)[:sample(b)-sample(a)]
        i=sample(offsets[a])
        delay=min(512,i)
        region=y[i-delay:i+len(x)+delay]
        fit=correlate(region,x,'valid',method='fft')
        j=int(np.argmax(fit))
        score=float(fit[j]/max(.001,np.linalg.norm(x)*np.linalg.norm(region[j:j+len(x)])))
        assert score>.9 and abs(j-delay)<=2,(cut,tag,score,j-delay)
        scores[tag]=dict(korrelation=round(score,4),avvikelse_sampel=j-delay)
    if cut=='Helfilm':assert len(scores)==66
    return scores


def exchange(cut,timeline,data,scores):
    # Kalles råd, Ingrids avfärdande och Emmas uppmuntran hör ihop.
    if cut=='Kort':
        assert all(i<3799 or i>=3965 for i in timeline) and not data['aside']
        assert not {'48','49','50'}.intersection(scores)
        return None
    start=timeline.index(3799)
    assert timeline[start:start+166]==list(range(3799,3965))
    camera={i:shot for i,shot,*_ in data['cam']}
    assert all(camera[i]==3799 for i in range(3799,3862))
    aside={i:pose for i,*pose in data['aside']}
    assert sorted(aside)==list(range(3907,3928))
    assert aside[3907][0]>.7 and aside[3917][0]<-.8 and aside[3927][2]<0
    assert all(camera[i]==3907 for i in aside)
    assert all(camera[i]==3928 for i in range(3928,3965))
    clock=read('tid')
    clips={}
    for a,b,who,tag in [(3799,3862,'K','48'),(3862,3924,'I','49'),(3924,3965,'E','50')]:
        poses=clock[source(a):source(b)]
        assert all(row[1]==who for row in poses) and sum(row[2][0]>1 for row in poses)>20
        clips[who]=scores[tag]
    return dict(start_sekunder=round(start/FPS,4),motbild_rutor=len(aside),repliker=clips)


def reaction(data):
    gaze={i:row for i,*row in data['guard']}
    # I kortklippningen sker ljudskarven mellan dessa två intilliggande
    # positioner i vaktens huvudvridning.
    assert gaze[4305][1]<gaze[4312][1] and gaze[4314][1]==gaze[4489][1]
    nod=[gaze[i][3]for i in [*range(4305,4315),*range(4489,4494)]]
    assert nod==sorted(nod) and max(np.diff(nod))<1
    mouth={i:h for i,role,h,w in data['mouth'] if role=='V'}
    assert all(mouth[i]>1.1 for i in range(4513,4530))
    assert mouth[4739]<1.1 and mouth[4755]<1.1
    return dict(blick_rutor=len(nod),vokal_rutor=sum(mouth[i]>=1.1 for i in range(4510,4535)))


def details(timeline,data):
    # Det finns två olika repliker med samma kille. Bara den andra
    # använder bilden där han visar riktningen med handen.
    listen={i:p for i,*p in data['listener']}
    assert sorted(listen)==[i for i in timeline if 3137<=i<3280]
    assert len(listen)==143+CAUGHT_HOLD
    assert listen[3205][0]>.95 and listen[3205][2]>.85
    assert listen[3222][1]==1 and listen[3251][2]<0
    seen=[p for i,p in sorted(listen.items()) if 3234<=i<3260]
    assert sum(p[6]>.8 for p in seen)>=6 and sum(p[3]==1 for p in seen)==2
    assert sum(p[7]>.85 for p in seen)>=6
    line=read('tid')
    held=sum(p[2]>.5 and p[3]<.1 for p in seen)
    away=sum(p[2]<-.5 and p[3]<.1 for p in seen)
    assert held>=9 and away>=12
    for i,(lean,nod,look,blink,opening,tilt,alarm,tuck,recoil) in listen.items():
        take=line[source(int(i))]
        assert abs(opening-(take[2][0] if take[1]=='K' else 0))<.0002
    cam={i:row for i,*row in data['cam']}
    poses=np.array([cam[i]for i in timeline if 3171<=i<3260])
    assert np.all(poses[:,0]==3137) and cam[3260][0]==3260
    track=poses[:,1]
    assert np.all(np.diff(track)<=0) and np.max(np.abs(np.diff(track)))<6
    assert np.max(np.abs(np.diff(track,n=2)))<.5
    assert track[0]-track[-1]>170 and cam[3210][1]-track[-1]>15
    # Den bortre vänstra kanten passerar först hans hår och sedan
    # jackan. Även Emma finns kvar under hela svaret.
    assert 0<cam[3210][1]-cam[3210][2]*.5<31
    assert all(210<cam[i][1]+cam[i][2]*.5 for i in listen)
    look={i:p[6] for i,who,*p in data['head'] if who=='E'}
    assert look[3215]>.9 and look[3226]<-.8
    # Kväljningen, frågan och läppbalsamet har egna handposer.
    arms={(i,role,d):(kind,wy) for i,role,d,kind,sx,sy,ex,ey,wx,wy,axis in data['arm']}
    assert all(arms[i,'I',-1][1]<205 for i in range(1813,1819))
    assert all(arms[i,'E',1][0]=='rest' for i in range(2077,2195))
    # Mät läppbalsamets lyft inklusive inbromsning. Vinkeln passerar ±180°.
    balm={i:(sy,ey,wx,wy,axis) for i,role,d,sx,sy,ex,ey,wx,wy,arc,err,axis in data['hose']
          if role=='E' and d==1 and 3395<=i<3510}
    assert sorted(balm)==list(range(3395,3510))
    assert all(ey>sy for sy,ey,wx,wy,axis in balm.values())
    assert all(balm[i][3]<balm[i][1] for i in range(3453,3488))
    turns=np.diff(np.unwrap(np.deg2rad([balm[i][-1] for i in sorted(balm)])))
    assert np.max(np.abs(np.rad2deg(turns)))<25
    # Pagens öppning förskjuts med ansiktet. Båda sidor
    # ritas om för varje huvud, även när Emma vänder sig om.
    hair=Counter(i for i,_,_,_ in data['bob'])
    assert hair==Counter(i for i,role,*_ in data['head'] if role=='E')
    assert all(294<=l and r<=773 and abs(r-l-297)<.001 and abs(sway)<=8
               for i,l,r,sway in data['bob'])
    # Kontakt över fållen under hela lyftet. Mät i figurens värld,
    # före kamera och övergång till stående bild.
    docked=[math.dist((x,y),(tx,ty)) for i,d,k,x,y,tx,ty in data['rim'] if k==1]
    assert len(docked)>250 and max(docked)<.001
    assert {d for i,d,*_ in data['rim'] if i==178}=={-1,1}
    shifts=[]
    for i,hung,angle,x,y,tx,ty,tilt,width in data['tote']:
        a=math.radians(angle)
        pos=(x*math.cos(a)+y*math.sin(a),y*math.cos(a)-x*math.sin(a))
        shifts.append(math.dist(pos,(12.8,7.6)))
        assert 0<=hung<=1 and .61<=width<=1 and ty>y,(i,hung,width,ty)
    assert max(shifts)<.001
    # Inga undertexter i pausen. Telefonens läge följer bildklockan
    # även före den första vokalen, när de tidigare rutorna fördelas om.
    gap=[(i,t,k) for i,t,k in data['phone'] if REPLY-1<i<REPLY]
    assert len(gap)==TAKE_PAUSE+EXTRA and np.all(np.diff([t for i,t,k in gap])==1)
    assert np.ptp([k for i,t,k in gap])>3
    assert not any(1589<=i<REPLY for i,*_ in data['text'])
    assert look[gap[9][0]]<.5 and look[gap[-1][0]]>.95
    assert timeline[0]==0 and timeline[-1]==END-1
    # Mät talgränser på separata röstfiler. Klubbens sorl och bas
    # är kvar i den färdiga stereomixen under replikpausen.
    from mix import dry_voice
    starts={tag:sample(from_source(a)) for a,b,tag,*_ in read('klipp') if tag in ('18','19')}
    def voiced(tag):return np.flatnonzero(abs(dry_voice(tag)[0])>.029)+starts[tag]
    t1,t2=voiced('18')[-1]+1,voiced('19')[0]
    assert 1.36<(t2-t1)/RATE<1.53
    cmd=['ffmpeg','-v','error','-i',file('Helfilm').with_suffix('.mp4'),'-vn','-t','140',
         '-ac','2','-ar',str(RATE),'-f','f32le','-']
    y=np.frombuffer(sp.check_output(cmd),'<f4').reshape(-1,2)
    ambience=y[t1+RATE//5:t2-RATE//6]
    room=20*math.log10(np.std(ambience))
    assert -39<room<-26 and np.std(ambience[:,0]-ambience[:,1])>.001
    # Kontrollera också att sorlet hörs när alla tre tystnar.
    after=sample(master(3242))
    stop=sample(master(3260))
    assert not any(3242<=i<3260 for i,*_ in data['text'])
    assert all(p[4]<.86 for i,p in listen.items() if 3242<=i<3260)
    pause=y[after:stop]
    level=20*math.log10(np.std(pause))
    assert -39<level<-26 and np.std(pause[:,0]-pause[:,1])>.001
    return dict(pustervik_rutor=96,emma_haar_rutor=sum(hair.values()),
                tygkasse=dict(armgrepp=len(docked),
                max_roerelse_axelfaeste=round(max(shifts),5),max_glidning_grepp=max(docked)),
                replikpaus_s=round((t2-t1)/RATE,3),rumsljud_dBFS=round(room,2),
                koereplik_s=round(timeline.index(3210)/FPS,4),kameraaakning_rutor=len(track),
                kvar_efter_replik_rutor=master(3260)-master(3242),
                reaktion=dict(oegonkontakt_rutor=held,bortvaend_rutor=away,
                              rumsljud_dBFS=round(level,2)))

def check(name):
    timeline,records=take(name)
    scores=voices(name,timeline)
    sync=dict(tagningar=len(scores),min_korrelation=min(r['korrelation'] for r in scores.values()),
              max_avvikelse_sampel=max(abs(r['avvikelse_sampel']) for r in scores.values()))
    extra={'helfilm':details(timeline,records)} if name=='Helfilm' else {}
    return dict(**textcheck(name,timeline,records),**performance(records),**extra,
                oel=beer(records,name=='Helfilm'),kepsen=card(records),
                vinkla=exchange(name,timeline,records,scores),synk=sync,
                vakten=reaction(records),**movie(name))


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('cuts',nargs='*')
    args=ap.parse_args()
    checks={}
    for name in args.cuts or CUTS:
        checks[name]=check(name)
        print(name,json.dumps(checks[name],ensure_ascii=False),flush=True)
    if checks.keys()==CUTS.keys():
        (HERE/'kontroll.json').write_text(json.dumps(checks,indent=2,ensure_ascii=False)+'\n')
