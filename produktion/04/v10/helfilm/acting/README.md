# Toalettkön och Sejdeln · Acting

[Spela filmen](Toalettkon-Acting-9x16.mp4) · [Jämför tio scener](Before-After.mp4) · [Svensk text](Toalettkon-Acting.srt)

[Hämta hela referenspaketet](Hipstermania-Recipe.zip) med båda modellbladen, jämförelsefilmen, bildreferenserna och texterna.

Nästa film kan utgå från [den korta prompten](Next-Episode.txt), [den längre regiguiden](Hipstermania-Prompt.md) och [åtta bildreferenser](Style-Frames.jpg). Båda texterna är på engelska. Länkarna till figurerna använder projektets mappstruktur.

Den här versionen bygger på [Finish](../finish/README.md) och behåller den klippningens tal, musik och texttider. Det är en egen export med 5 377 bildrutor vid 24 bilder/s i 1080 × 1920. Filmen är 3 min 44,04 s. Vänstersidan av jämförelsen visar Finish, högersidan Acting. Bara den nya mixen hörs.

## Titta särskilt här

| Tid | Vad som händer |
| --- | --- |
| 00:25 | Handlederna möter burkarna i skålen. Båda armbågarna går med framåt. |
| 00:41–00:46 | Ingrid försöker förklara sin gillamarkering. Blick, huvud och örhänge har skilda tidskurvor. |
| 01:24–01:26 och 01:38–01:40 | Emma vrider handflatan och släpper ut fingrarna. Armbågen går in mot kroppen på vägen ner så att handleden kan passera utan att slå runt. |
| 01:46–01:49 | Ingrid knackar. Knogarnas träffpunkt är låst. Handen och underarmen vrider sig tillsammans på vägen ner. |
| 02:05–02:14 | Emma höjer sin öppna hand. Ingrids öl lämnar utrymme för handen. Bilden vidgas på nästa gest. |
| 02:30–02:35 | Två händer håller kortet, sedan två händer om samma burk. Den som tar emot ölen greppar längre ner. |
| 02:35–02:48 | Ingrids tumme följer kortet. Kortet ger efter vid låset och armbågen fångar upp rörelsen när kortet lossnar. |
| 02:48,25–02:49,08 | 20 rutor med Emmas kängor i profil. Modellen kommer från den tredje stående posen på Emmas modellblad. Kängorna pekar mot dörren även när hon backar. |
| 02:50 | Stödbenet tar vikten. Ingrids sko och Emmas känga är i luften när vakten säger nej. Ljudet stannar vid ett skrap. |
| 02:57–03:00 | Ingrid sänker kortet och tittar undan medan Emma svarar. |
| 03:17–03:18 | Ingrid tar tillbaka ölen när hon delar på skulden. |
| 03:33–03:39 | Korridoren ger plats åt en nattgata. Rumsljudet byts igen inne på Sejdeln. |

## Rigg, ljud och källor

Rollerna E och I är Emma och Ingrid. Tecknet −1 är bildvänster, +1 bildhöger. `regi.js` styr armarnas projektion, handformer, skuggor och profilskor. `rigg.cjs` kopplar dem till den befintliga studion. `perform.js` styr blickar, huvud, hår och örhängen på filmens klippta bildrutor. Förkortning i djupled gör att de synliga delarna av armarna varierar i längd. De avsiktligt förenklade händerna använder tecknade poser och separata kontaktlager.

Figurer och kläder kommer från projektets egna [modellblad för Emma](../../../../../characters/emma/sheets/01-Modell.png) och [Ingrid](../../../../../characters/ingrid/sheets/01-Modell.png). Ändringarna är aktiva i filmens Acting-läge. Den fristående karaktärsstudion är oförändrad.

`mix.py` utgår från Finish i 44,1 kHz stereo. De nya inspelningarna av plastkort, kängor och nattgata är genererade ljudeffekter från Sound. De har filtrerats, klippts, placerats i stereo och synkats till rörelserna. De två provisoriska replikerna ”Vems är dom?” och ”Mina” är fortfarande kvar. Den kodade mixen mäter −16,6 LUFS integrerat och −2,1 dBTP i topp.

## Bygg från projektroten

Använd samma underlag, Node-miljö, Chrome och Python-miljö som för Finish. Jämförelsen använder den färdiga Finish-filmen och macOS-typsnittet Avenir Next. Behåll även de lokala ljudfilerna tillsammans med projektet.

```sh
d=produktion/04/v10/helfilm
export NODE_PATH="$(cat renders/en-blick/node-path)/node_modules"
node "$d/acting/kontroll.cjs" > /dev/null
python3 -B "$d/finish/mix.py"
python3 -B "$d/acting/mix.py"
ACTING10=1 GPU=1 PAGES=3 node "$d/render.cjs" film
python3 -B "$d/acting/audit.py"
python3 -B "$d/acting/build.py"
python3 -B "$d/acting/references.py"
python3 -B "$d/acting/pack.py"
```

Byt `film` mot `small 2039 2374 2588 3046 3675 3692 3769 3959 4011 4044 4053 4087 4260 4749` för provbilder. Arbetsfilerna ligger i `renders/acting10`. Med `build.py --repair 3646 3700 4689 4763` görs valda omtag från den senaste hela renderingen. Ange alla ändrade intervall i samma körning och kontrollera sedan med `audit.py --retake`. Intervallen är halvöppna. Bildrutor utanför berörda nyckelbildsintervall kopieras utan omkodning.

Kontrollen markerar även förkortningar i djupled, rörelser utanför utsnittet och snabba avsiktliga gester. Kontrollera de markerade rutorna med bilderna före och efter. Vid publicering kontrolleras även bildtider, båda ljudkanalerna, textrader och svartbilder i den kodade filen.
