"""Replik för replik. Låt skämten komma på rösten även när man tittar utan ljud."""
from edit import WORK, CUTS, read, master, file, FPS, frames, TAKE_PAUSE, REPLY
import json

# Bildnumren syftar på spelklockan. Ett radbyte hör till samma textplatta.
# Utgå från manusets ordval, fördela om längre repliker efter de nya tagningarna.
PHRASES={
 179:[(179,'Vi kan väl köpa|ölen i baren?')],
 222:[(222,'Asså, jag är pank, Ingrid.')],
 277:[(277,'Du köpte en tröja för|niohundra i torsdags.')],
 347:[(347,'Ja, som du har på dig.')],
 554:[(554,'Hallå, var du tvungen|att gilla')],
 682:[(682,'Majas kille.'),(719,'Jag skrev ju på eventet')],
 747:[(752,'att dom hade bokat|fyra indieband')],
 806:[(805,'och inte en enda tjej.')],
 845:[(857,'Och då svarar han'),(884,'”Tråkigt att du känner så”.')],
 964:[(964,'Jaha, men det var mer|en sån'),(1017,'ironisk lajk.')],
 1095:[(1095,'Jag gillade ju båda|dina kommentarer.')],
 1163:[(1163,'Till och med den där|jättelånga')],
 1203:[(1203,'om att du saknade en|intersektionell analys.')],
 1259:[(1259,'Jag hade typ hundra likes.'),(1306,'Han hade en.')],
 1332:[(1332,'Och den var från dig,'),(1366,'min bästa kompis.')],
 1472:[(1472,'Nej, men gud, jag ska|inte stå här')],
 1526:[(1524,'och bestämma vad du får|gilla på Facebook.')],
 1593:[(1593,'Ja, fast du får gärna|ta bort den.')],
 1670:[(1677,'Sa inte Maja förresten'),(1708,'att han var|socialdemokrat?')],
 1831:[(1831,'Aha…'),(1871,'Och Maja som röstade|på Fi i EU-valet.')],
 1950:[(1950,'Alltså, hur fan får man|upp den')],
 1997:[(1999,'när en kille precis|har sagt'),(2039,'”jag är socialliberal”?')],
 2077:[(2077,'Jag tror att dom har|jättebra sex.')],
 2195:[(2195,'Han säger det säkert|i sängen också.')],
 2371:[(2371,'Du, har den varit|låst hela tiden?')],
 2458:[(2458,'Hallå?'),(2484,'Det är kö.')],
 2527:[(2527,'Tror du dom knarkar|där inne eller nånting?')],
 2588:[(2588,'Alltså, hur lång tid tar|det att dra en lina?')],
 2643:[(2643,'Hallå?!'),(2661,'Vissa av oss|känner faktiskt')],
 2695:[(2701,'basisten i bandet|som ska spela nu.')],
 2788:[(2788,'Han har sovit hos mig|typ tre gånger.')],
 2908:[(2908,'Ingrid.'),(2934,'Tänk om hen har|kollapsat?')],
 3118:[(3118,'Var det inte väldigt|mycket ångest')],
 3171:[(3171,'i luften under förbandet?')],
 3280:[(3280,'Kan du knacka två gånger'),(3311,'om du lever?')],
 3337:[(3337,'Har du typ en hårnål|eller nånting?')],
 3395:[(3395,'Eh… Jag har en halv|påse mandlar')],
 3458:[(3454,'och Försvarets läppbalsam.')],
 3510:[(3510,'Hallå, är det nån|som har nåt'),(3545,'man kan få upp|dörren med?')],
 3580:[(3580,'Jag har ett sånt här|plastkort!')],
 3647:[(3647,'Genialt.'),(3671,'Emma, håll min öl.')],
 3700:[(3703,'Och lyssna efter andetag.')],
 3799:[(3799,'Ey, du måste vinkla den|mer uppåt!')],
 3965:[(3965,'Jag hör ingenting.'),(3989,'Det är helt tyst.')],
 4042:[(4042,'Okej.'),(4065,'Vi sparkar in den.'),(4090,'På tre.')],
 4161:[(4161,'Nej, ni behöver inte|försöka bryta er in där.')],
 4226:[(4226,'Låset hakade sig|för en timme sen.')],
 4320:[(4320,'Vi… vi trodde att|nån hade kollapsat.')],
 4510:[(4510,'Eh, var har ni fått|ölen ifrån?')],
 4636:[(4636,'Ja, vi säljer inte|SLOTS på burk.')],
 4833:[(4833,'Nu får ni följa med här.')],
 5060:[(5060,'Och då hade vi varit dom|enda som gjorde nåt.')],
 5263:[(5263,'Jag går hellre hem än|att gå till Sejdeln.')],
 5355:[(5355,'Alltså, det är ändå|mysigt här.')]
}
def picture(t):return t-TAKE_PAUSE if t>=REPLY+TAKE_PAUSE else t
def subtitles():
    cues=[]
    for a,b,txt in read('text'):
        a,b=picture(a),picture(b)
        group=PHRASES.get(a,[(a,txt)])
        phrase=' '.join(s for _,s in group).replace('|',' ')
        if a!=4833:assert phrase==txt,(a,phrase,txt)
        for start,label in group:
            assert start<b
            if cues and cues[-1][1]>start:cues[-1][1]=start
            if cues and start-cues[-1][1]<=12 and start in (752,857,1999,2701,3703):
                cues[-1][1]=start
            cues.append([start,b,label.replace('|','\n')])
    for j,(a,b,txt) in enumerate(cues):
        end={412:416,1395:1396,1526:1524,1593:1589,
             2987:2985,3332:3331,4104:4108,4786:4787,5155:5152}.get(b,b)
        nxt=cues[j+1][0] if j+1<len(cues) else end
        cues[j][1]=min(nxt,end)
    assert all(0<a<b and b-a>=16 for a,b,_ in cues),[r for r in cues if r[1]-r[0]<16]
    assert all(a[1]<=b[0]for a,b in zip(cues,cues[1:]))
    return cues

def timestamp(i):
    sec,ms=divmod(round(i*1000/FPS),1000)
    return f'{sec//3600:02}:{sec//60%60:02}:{sec%60:02},{ms:03}'

def mapped(cut,cues):
    result=[];t=0
    for a,b in CUTS[cut]:
        for start,stop,txt in cues:
            if stop<=a or start>=b:continue
            assert a<=start<stop<=b,(a,b,start,stop,txt)
            result.append((t+master(start)-master(a),t+master(stop)-master(a),txt))
        t+=master(b)-master(a)
    assert t==frames(cut)
    return result

def write(cues,wrap=None,cuts=None):
    if wrap is None:
        (WORK/'text.json').write_text(json.dumps(cues,ensure_ascii=False,indent=1))
    for name in cuts or CUTS:
        lines=mapped(name,cues)
        if wrap:
            lines=mapped(name,[[a,b,wrap.get(a,s)]for a,b,s in cues])
        srt='\n\n'.join(f'{j}\n{timestamp(a)} --> {timestamp(b)}\n{s}' for j,(a,b,s) in enumerate(lines,1))+'\n'
        file(name).with_suffix('.srt').write_text(srt)
        print(name,len(lines))
if __name__=='__main__':write(subtitles())
