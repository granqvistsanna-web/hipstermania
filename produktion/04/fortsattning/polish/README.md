# Toalettkön · Animationspass för manus 5

[Se filmen](Hipstermania-Toalettkon.mp4) · [Jämför i halvfart](Fore-efter-halvfart.mp4) · [Öppna riggstudion](Riggstudio.html)

Den vänstra bilden i jämförelsen är [filmprovet till manus 5](../../v5/Toalettkon-v5.mp4). Den högra är omtaget. Båda använder samma ruta och samma ljudtid. Jämförelsen visar 12 rutor per sekund och har ett gemensamt ljudspår i halvfart. Huvudfilmen är 3 min 29,58 s med valbar svensk text.

## Emma och Ingrid

[Se helfilmen](Toalettkon-hojd.mp4) · [Jämför höjderna i studion](Hojdstudio.html)

Välj **Kommentaren** och tryck på **Visa tidigare höjd** för att jämföra samma ruta. **Visa kortare Emma** återställer den nya höjden. Prova också **Vakten** för att se dem bakifrån. Filmen kombinerar öppningen med de nya porträtten vid Pustervik, ljuset och de omarbetade händerna.

Emma står 14 enheter lägre i scenens koordinater före kamerans förstoring. Hennes axlar följer med och armarna beräknas mot de befintliga greppen. Blickarna justeras när de tittar på varandra i kön. Vid export kontrolleras ögonhöjden där båda ansiktena ritas.

Bygg från projektroten med ljusfilmen kvar för ljud och svensk text.

```sh
export NODE_PATH="$PWD/renders/4a-review/node_modules"
pass=produktion/04/fortsattning/polish
work=$(mktemp -d)
node scenes/film/package.cjs --hojd
node "$pass/hojd-test.cjs"
node "$pass/render.cjs" "$work" render --hojd
node "$pass/render.cjs" "$work" mix --hojd
python3 "$pass/granska.py" --hojd
```

## Händer

[Se hela filmen](Toalettkon-hander.mp4) · [Jämför tolv utsnitt i halvfart](Hander-fore-efter.mp4) · [Öppna handstudion](Handstudio.html)

Handversionen bygger på ljusfilmen i 1c10340, inklusive dess fyra sekunder vid Pustervik. Den senare fristående öppningen ligger kvar separat. Jämförelsen är ljudlös och visar ljusfilmen till vänster och de nya händerna till höger. I handstudion växlar **Före** och **Efter** på samma ruta. Ljussättningen kan justeras separat. Välj ett avsnitt, ställ hastigheten på ½ × eller stega med piltangenterna.

| Ruta | Detalj |
| --- | --- |
| 238, 549, 583 | Fingertopparna över tygkanten, stödhanden under burken och pekfingret vid fliken. |
| 1016, 1487, 1575 | Emma visar fyra fingrar och justerar greppet. Ingrid tar en klunk. |
| 1696, 1872, 1945 | Ingrids tumme på skärmsidan av mobilen, två fingrar vid munnen och Emmas svar. |
| 2451, 2456, 2610, 2619 | Två lätta och två hårdare slag. Jämför hur handleden fjädrar tillbaka. |
| 3345, 3447, 3575 | Baskerns öppna hand, sökandet i kassen och hudsalvan. |
| 3678, 3737, 3750, 3808 | Tummarna framför kortet, det gemensamma greppet om burken, släppet och trycket mot karmen. |
| 4071, 4509, 4918 | Vaktens tumme och Emmas grepp om båda burkarna. |

[Handformerna](../../../../scenes/film/hands.js) använder handleden som origo. Fingertopparna ligger längs den lokala x-axeln. Spegling och vinkel följer handleden. Armarnas rörelse och rekvisitan styrs i ensemble.js, 4a.js, fortsattning.js och polish.js. Handstudion hämtar bildlager, ljud och den äldre gatubilden från Git vid bygget. Den färdiga HTML-filen fungerar fristående.

Kör från projektroten med samma verktyg som för ljusversionen. Använd en tom arbetsmapp och behåll Toalettkon-ljus.mp4 för ljud, svensk text och jämförelse.

```sh
export NODE_PATH="$PWD/renders/4a-review/node_modules"
pass=produktion/04/fortsattning/polish
work=$(mktemp -d)
node "$pass/handstudio.cjs"
node "$pass/handtest.cjs"
node "$pass/render.cjs" "$work" render --hander
node "$pass/render.cjs" "$work" mix --hander
python3 "$pass/granska.py" --hander --jamfor
```

## Ljussättning

[Se ljusversionen](Toalettkon-ljus.mp4) · [Jämför sex utsnitt](Ljus-fore-efter.mp4) · [Öppna ljusstudion](Ljusstudio.html)

Jämförelsen visar den tidigare filmen till vänster och den nya till höger. Den är ljudlös och tar 15 sekunder. Hela filmen har kvar rösterna och den valbara svenska texten.

Välj **Mobilen** och gå till ruta 1700 för att prova alla tre reglagen. **Ljusets styrka** blandar in den nya ljussättningen. **Ljus från scenen** styr det röda återkastet och kantljuset inne i kön. **Ingrids mobil** påverkar handen, jackan och ansiktet när skärmen är vänd mot henne. **Originalljus** visar samma ruta med den tidigare ljussättningen. **Återställ** sätter alla tre reglage till 100 %. Reglagen gäller under förhandsvisningen och när du sparar PNG.

| Bildruta | Vad du kan granska |
| --- | --- |
| 61 | Ljuset på gatan följer entrédörrens öppning. |
| 642 | Scenljuset når hår och kläder från vänster. |
| 1700 | Mobilens ljus följer handen och avtar när Ingrid stoppar undan telefonen. |
| 2520 | Svalare ljus vid dörren och en röd markering vid låset. |
| 3575 | Den gröna hudsalvan med vitt lock och tre kronor följer fotoreferensen. Repliken är fortfarande ”Försvarets läppbalsam!”. |
| 4088 | Vaktens ansikte får ett mjukt ljus uppifrån. |

### Bygg ljusversionen

Använd samma verktyg som för filmen nedan. För en annan grundinställning, ändra procenttalen i `defaults` i [lighting.js](../../../../scenes/film/lighting.js) före bygget. `amount` går från 0 till 100, `spill` och `screen` från 0 till 150. Standardinställningen är 100 för alla tre. Filmerna sparas utanför Git.

```sh
export NODE_PATH="$PWD/renders/4a-review/node_modules"
pass=produktion/04/fortsattning/polish
work=$(mktemp -d)
node scenes/film/package.cjs --ljus
node "$pass/light-test.cjs"
node "$pass/render.cjs" "$work" render --ljus
node "$pass/render.cjs" "$work" mix --ljus
python3 "$pass/granska.py" --ljus --jamfor
```

## Klippning och röster

Hela filmen följer [v5:s klippning och tagningar](../../v5/README.md), från Pustervik till ”Jackorna också. Kom här.” Tidigare exporter och den separata arbetsversionen 4C-01 ligger kvar. Inga nya scener eller repliker har lagts till. Vid klipp mellan vida bilder och närbilder har jag justerat utsnitten och fördelat om rörelser inom befintlig speltid.

Emma 2 hörs i alla 19 klipp. Ingrid 1 hörs i 13 av 15. Öppningsfrågan och ”socialliberal” har kvar de tidigare tagningarna från v5. Även birollerna och vaktens åtta repliker följer v5. Inga nya röster har genererats.

Munformerna följer fonemtoppar från de 46 inspelningarna, lokal ljudstyrka och handjusterade stängningar för m, b och p. Rundning och bredd kan börja ändras före nästa vokal. Båda ”Mm” hos vakten ligger med slutna läppar. Snabba ljudföljder är tolkningar på en bildklocka med 24 steg per sekund.

## Bild och rörelse

Utgångspunkter var [stil och storyboard](../../../../referenser/Hipstermania-stil-och-storyboard.png) och [vakten](../../../../referenser/04-vakten.png). Jag har bearbetat ansiktskonturer, näsor, glasögon, hår, ringar, skuggan vid halsen, stickning och jeanssömmar. Den mörka kassen och de gröna SLOTS-burkarna följer med genom de äldre bilderna vid dörren.

| Rutor från noll | Särskilt att titta på |
| --- | --- |
| 0–95 | Entrén. Förskjutning mellan kroppar och händer när dörren öppnas. |
| 96–502 | Emma söker av kön. Kassen viker sig efter draget i remmen. Ingrids blick och mungipa kommer i olika takt. |
| 503–676 | Emmas stödhand ligger kvar under burken 546–551. Fingrarna släpper i följd. Flikarna knäpper på 583 och 596. Burkarna möts bara på 642. |
| 677–2304 | Ingrids klunk har kontakt 1567–1581 och är avslutad när hon talar på 1598. Kontrollera tumme och fyra fingrar runt mobilen 1658–1854. Mudden är torr eftersom det äldre spillet saknas i den här klippningen. |
| 2305–3208 | Kön tar sitt befintliga steg. Blick mot låset före frågan. Två lätta slag på 2451 och 2456 följs av två tyngre på 2610 och 2619. |
| 3209–3613 | Baskern, sökandet i kassen och läppbalsamet. Kassen kommer av axeln. |
| 3614–4002 | Gemensamt grepp om ICA-kortet 3675–3680. Emma tar Ingrids öl 3734–3740. Ingrids hand lyfter förbi burkkanten. Kortet vrids kring hörnet mot karmen medan Emma lyssnar. |
| 4003–5029 | Vakten läser av burkarna. Emma behåller båda. Blickar och små pauser bär reaktionen fram till slutrepliken och nedtoningen. |

## Granskning

Jag jämförde provbilder med v5 och gjorde om bland annat handledens silhuett vid bytet, den tillbakadragna handens båge, dörrutsnittet och klunkens placering. Alla 5 030 rutor renderades ur studion. Renderingen loggade 14 958 armposer med högst 181,9 enheters avstånd från axel till handled. Kontrollerna omfattar 3 478 burkgrepp före dörrsekvensen, 197 mobilgrepp, båda öppningsflikarna, skålen, klunken, knackningarna, de delade greppen och 130 synliga rutor med kortets hörn mot karmen.

Tekniska tester går igenom hela tidslinjen. Visuell granskning, bildstegning och avlyssning i normalfart och halvfart är stickprov med tyngdpunkt på överlämningar och synk. En godkänd kontaktpunkt säger inte hur varje finger ser ut i silhuett. Två omgrepp sker utanför bild. Ingrid byter burkhand vid klippet till låset och fattar kortet från andra sidan inför dörrbilden på 3764.

## Återskapa från projektroten

Använd Node, Playwright med Chromium, Python 3, FFmpeg och ffprobe. Behåll de lokala ljudfilerna för v5 och originalfilmen för jämförelsen. Studion innehåller bildlager och okomprimerat ljud och kan användas fristående.

```sh
export NODE_PATH="$PWD/renders/4a-review/node_modules"
pass=produktion/04/fortsattning/polish
work=$(mktemp -d)
node scenes/film/package.cjs --polish
node "$pass/studio-test.cjs"
node "$pass/render.cjs" "$work" prov 549 583 642 1572 2451 3678 3737
node "$pass/render.cjs" "$work" render
node "$pass/render.cjs" "$work" check
node "$pass/render.cjs" "$work" mix
python3 "$pass/granska.py" --jamfor
```

Bygget skriver om den här versionens egna leveranser. Använd en ny arbetsmapp vid ett fullständigt omtag. För ett enstaka avsnitt kan du ange dess startruta ur listan i `render.cjs` efter `render`. Kör sedan kontroll och mix på den kompletta arbetsmappen. Kontrollvärdena för antal poser gäller den här klippningen.

`granska.py` verifierar samtliga bildtider och jämför paketens tidsstämplar, längder och SHA-256 för AAC och svensk text med v5. Båda spåren överensstämmer. Filmerna lagras lokalt enligt projektets Git-regler.

`fonem.json` ingår i bygget. Endast en ny ljudanalys kräver `fonem.py`, NumPy, PyTorch, Transformers, safetensors och lokalt cachade vikter för facebook/wav2vec2-xlsr-53-espeak-cv-ft. Vid andra tagningar behöver även de handjusterade läpplåsen i `scenes/film/polish.js` ses över.
