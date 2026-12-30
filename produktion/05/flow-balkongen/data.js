const {poses,videos,scenes}={
 "poses": {
  "E0": "Lyssnar",
  "E1": "Lutar sig mot mobilen",
  "E2": "Rökpaus",
  "E3": "Cigaretten vid munnen",
  "E4": "Stängt paket",
  "E5": "Två kvar",
  "E6": "Räcker fram cigaretten",
  "I0": "Mobil vid höften",
  "I1": "Mobil vid bröstet",
  "I2": "Rökpaus",
  "I3": "Mobil och cigarett",
  "I4": "Vila utan mobil"
 },
 "videos": [
  {
   "file": "Emma-paket",
   "title": "Emma öppnar paketet",
   "a": "E4",
   "b": "E5",
   "note": "Använd lyftet från cirka 1,5 s. Håll slutposen så att båda cigaretterna går att räkna.",
   "txt": "Locked camera. Flat 2D paper cutout animation, one adult woman. Hold the first pose for 1.5 seconds. In one small smooth action over 0.75 seconds, she raises the carton slightly in the same hand and flips its red hinged lid open with her hidden thumb, revealing exactly two white cigarettes inside as in the final frame. Hold the supplied final pose. Keep the opposite arm down and still. No second hand touching the pack. Keep the fingers, head, body, outfit and framing consistent. The face remains a completely blank coral paper shape without any features. Solid unchanging green background, no text, smoke, extra objects, camera movement or sound.",
   "source": "Skapat i Flow"
  },
  {
   "file": "Emma-bloss",
   "title": "Emma tar ett bloss",
   "a": "E2",
   "b": "E2",
   "note": "Handen möter ansiktet kring 2 s. Lägg handen och cigaretten framför huvudriggen. E3 visar var filtret ska möta läppen.",
   "txt": "Static 2D paper cutout. Four seconds, one restrained gesture with the hand on screen right. Hold for one second, then the adult woman lifts the cigarette to the lower third of her blank face with a small bend of her elbow and wrist. Pause briefly at contact, then return the arm along the same arc to its exact starting position. Completely still for the final second. Keep one straight white cigarette firmly between the same two fingers. The opposite hand stays down. Her head, shoulders, hips and hair stay locked. Keep the face an entirely blank coral shape, no mouth, features, marks or glasses. No smoke, glow, camera move, extra action or audio. Preserve the paper grain, sweater and flat green screen.",
   "source": "Skapat i Flow"
  },
  {
   "file": "Ingrid-rokpaus",
   "title": "Ingrid sänker och lyfter mobilen",
   "a": "I3",
   "b": "I3",
   "note": "Sänkningen kan skiljas från lyftet. Mobilen vrids vid höften. Använd I2 för en stilla paus med telefonen upprätt.",
   "txt": "Locked camera. Four-second 2D paper cutout loop. The adult woman holds a phone in her right hand on screen left and a cigarette in her left hand on screen right. Keep the cigarette hand completely still at shoulder level. Only the phone arm moves. Hold for half a second, lower the black phone smoothly to her hip, pause there for one second, then lift it back to the exact starting pose and hold still. Keep the phone upright in the same fingers, back toward the viewer. Head and body stay still. The face is completely blank coral paper throughout, without any marks. Preserve the denim, hand shapes and uniform green background. No smoke, tapping, lighting change, sound or camera movement.",
   "source": "Skapat i Flow"
  },
  {
   "file": "Emma-lutning",
   "title": "Emma lutar sig närmare",
   "a": "E0",
   "b": "E1",
   "note": "Redan använd i provet. Behåll leendet, låt sedan blicken leda kroppen.",
   "txt": "Locked camera, single continuous 2D paper cutout shot. Hold the first pose for 1.5 seconds. Then, in half a second, Emma leans slightly toward screen right and tips her head down in one small, smooth movement. Settle into the supplied final pose and hold still for the remaining two seconds. Her hips stay fixed. Both hands stay relaxed beside the skirt, with the same finger shapes throughout. Keep the face a completely blank coral paper shape in every frame, without glasses or facial features. Preserve the bob silhouette, sweater, paper grain and flat green background. No extra gestures, breathing, camera movement, new objects, lighting changes or return to the start pose. Silent.",
   "source": "Befintligt klipp · föreslagen prompt"
  },
  {
   "file": "Ingrid-mobil",
   "title": "Ingrid lyfter mobilen",
   "a": "I0",
   "b": "I1",
   "note": "Utan cigarett efter fimpningen. Börja lyftet vid surret och låt mobilen stanna vid bröstet före sms-klippet.",
   "txt": "Locked camera, one continuous four-second 2D paper cutout shot. Hold the supplied start pose for 1.5 seconds. Over the next 0.75 seconds, Ingrid bends her right elbow on screen left and raises the phone from her hip to her chest in one smooth, restrained arc, slightly inward. Hold the supplied end pose for the rest of the shot. The same black phone stays upright in the same hand throughout, back and single camera facing us, fingers wrapped around it. The sleeve and cuff follow the wrist. Keep the other arm, head, bun, shoulders and hips still. The coral face stays completely blank, without features or marks. Preserve the paper texture, denim seams and solid green background. No tapping, second gesture, screen glow, camera move or sound.",
   "source": "Befintligt klipp · föreslagen prompt"
  }
 ],
 "scenes": [
  {
   "id": "01",
   "title": "Glöden",
   "ps": [],
   "vs": [],
   "note": "Behåll öppningens närbild. De två glödande spetsarna behöver precis kontakt.",
   "start": 0,
   "end": 72
  },
  {
   "id": "02",
   "title": "Om Johan frågar",
   "ps": [
    "E4",
    "I2"
   ],
   "vs": [],
   "note": "Håll paketet tätt mot bröstet. Ingrids hand med mobilen ligger under räcket. Låt bara glöden och blicken röra sig.",
   "start": 72,
   "end": 168
  },
  {
   "id": "03",
   "title": "Två kvar",
   "ps": [
    "E4",
    "E5",
    "I2"
   ],
   "vs": [
    0
   ],
   "note": "Visa de två kvarvarande cigaretterna. Behåll den befintliga rörelsen när paketet göms.",
   "start": 168,
   "end": 360
  },
  {
   "id": "04",
   "title": "Skickat 00.18",
   "ps": [],
   "vs": [],
   "note": "Använd originalets telefondetalj och sms.",
   "start": 360,
   "end": 432
  },
  {
   "id": "05",
   "title": "Vill du gå?",
   "ps": [
    "I3",
    "I2"
   ],
   "vs": [
    2
   ],
   "note": "Sänk mobilen när skärmen slocknar. Behåll originalets närbild om cigaretten hamnar i vägen.",
   "start": 432,
   "end": 576
  },
  {
   "id": "06",
   "title": "Diskussionen",
   "ps": [
    "E2",
    "E3",
    "I2"
   ],
   "vs": [
    1,
    2
   ],
   "note": "Spela ett enda bloss. Använd slutet av mobilsänkningen om den inte redan är nere. Flytten av Ingrids cigarett till mungipan finns i originalet.",
   "start": 576,
   "end": 840
  },
  {
   "id": "07",
   "title": "Citationstecknen",
   "ps": [
    "E0"
   ],
   "vs": [],
   "note": "Behåll Ingrids handrigg med citationstecknen och cigaretten vid munnen. Emma följer fingrarna med blicken.",
   "start": 840,
   "end": 919
  },
  {
   "id": "08",
   "title": "Hans öl",
   "ps": [
    "E0",
    "E1",
    "I3"
   ],
   "vs": [
    3,
    2
   ],
   "note": "Återanvänd lutningen och den sista delen av mobillyftet. Skärmljuset läggs ovanpå.",
   "start": 919,
   "end": 1080
  },
  {
   "id": "09",
   "title": "Bilden från elvan",
   "ps": [
    "E1",
    "I3"
   ],
   "vs": [],
   "note": "Håll I3. Behåll Emmas axel i förgrunden från originalet.",
   "start": 1080,
   "end": 1272
  },
  {
   "id": "10",
   "title": "Samma burk",
   "ps": [],
   "vs": [],
   "note": "Behåll närbilden av båda händerna vid burken. Tajma askningen lokalt.",
   "start": 1272,
   "end": 1368
  },
  {
   "id": "11",
   "title": "Frågetecknet",
   "ps": [],
   "vs": [],
   "note": "Återanvänd telefonvyn från 04 med originalets tumme under frågetecknet.",
   "start": 1368,
   "end": 1503
  },
  {
   "id": "12",
   "title": "Det vet ju inte han",
   "ps": [
    "E0",
    "I1"
   ],
   "vs": [],
   "note": "Håll telefonen nära kroppen. Använd originalets vridning om skärmen ska vinklas bort.",
   "start": 1503,
   "end": 1608
  },
  {
   "id": "13",
   "title": "Så bra på att förklara",
   "ps": [
    "E0"
   ],
   "vs": [],
   "note": "Återanvänd den befintliga handen mot bröstet och låt mun och blick bära repliken.",
   "start": 1608,
   "end": 1826
  },
  {
   "id": "14",
   "title": "Vad skickade du?",
   "ps": [
    "E2"
   ],
   "vs": [],
   "note": "Använd viloposen. Behåll originalets öppna hand om gesten behövs.",
   "start": 1826,
   "end": 2079
  },
  {
   "id": "15",
   "title": "P3-klippet",
   "ps": [
    "E2",
    "E3",
    "I4"
   ],
   "vs": [
    1
   ],
   "note": "Återanvänd blosset en enda gång. Korta pausen vid läppen jämfört med 06.",
   "start": 2079,
   "end": 2352
  },
  {
   "id": "16",
   "title": "Rundeln",
   "ps": [],
   "vs": [],
   "note": "Behåll fimpningen, ryggarna och ärmens rörelse på glaset. Efter detta försvinner de tända cigaretterna.",
   "start": 2352,
   "end": 2472
  },
  {
   "id": "17",
   "title": "I kör",
   "ps": [
    "E0",
    "I4"
   ],
   "vs": [],
   "note": "Behåll Johan och dörren. Låt båda svara samtidigt med ansiktsriggarna.",
   "start": 2472,
   "end": 2544
  },
  {
   "id": "18",
   "title": "Leendet",
   "ps": [
    "I0",
    "I1",
    "E0",
    "E1"
   ],
   "vs": [
    4,
    3
   ],
   "note": "Surret börjar på ruta 2576. Ingrid lyfter telefonen först. Efter ”Nu” på 2587 lutar sig Emma mot den. Klipp till sms på 2604.",
   "start": 2544,
   "end": 2604
  },
  {
   "id": "19",
   "title": "Svaret",
   "ps": [],
   "vs": [],
   "note": "Behåll originalets båda grå bubblor. Ge dem fyra sekunders lästid.",
   "start": 2604,
   "end": 2700
  },
  {
   "id": "20",
   "title": "I köket",
   "ps": [],
   "vs": [],
   "note": "Behåll köksbilden med Johan och basisten i jacka.",
   "start": 2700,
   "end": 2772
  },
  {
   "id": "21",
   "title": "Johan!",
   "ps": [
    "E4",
    "E6",
    "I4"
   ],
   "vs": [],
   "note": "Klipp till en redan framsträckt otänd cigarett. E6 har liten marginal vid spetsen.",
   "start": 2772,
   "end": 2804
  },
  {
   "id": "22",
   "title": "Pedalen",
   "ps": [
    "E6",
    "I4"
   ],
   "vs": [],
   "note": "Behåll den kortare armgesten i närbilden och använd E6 för erbjudandet i den vidare bilden.",
   "start": 2804,
   "end": 2876
  },
  {
   "id": "22b",
   "title": "Johan öppnar igen",
   "ps": [
    "E6",
    "I4"
   ],
   "vs": [],
   "note": "Johan öppnar igen. Återanvänd 21 och behåll Johans befintliga rörelser.",
   "start": 2876,
   "end": 3008
  },
  {
   "id": "22c",
   "title": "Blicken genom glaset",
   "ps": [
    "E6",
    "I4"
   ],
   "vs": [],
   "note": "Återvänd till 22. Ingrid flyttar blicken genom glaset.",
   "start": 3008,
   "end": 3030
  },
  {
   "id": "22d",
   "title": "Jackan är på",
   "ps": [],
   "vs": [],
   "note": "Återanvänd köksvyn från 20. Basisten står kvar med jackan på.",
   "start": 3030,
   "end": 3064
  },
  {
   "id": "23",
   "title": "Varsågod",
   "ps": [],
   "vs": [],
   "note": "Behåll den befintliga överlämningen. Samma otända cigarett lämnar Emmas hand.",
   "start": 3064,
   "end": 3111
  },
  {
   "id": "24",
   "title": "Hälsa",
   "ps": [
    "I4"
   ],
   "vs": [],
   "note": "Använd befintlig huvudvinkel åt höger och håll axlarna stilla. Lägg ljusstrimman över kinden.",
   "start": 3111,
   "end": 3184
  }
 ]
}