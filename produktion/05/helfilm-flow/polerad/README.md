# Hipstermania 002 · Balkongen

[Stående film](../../../002-TikTok-polerad.mp4) · [Svensk SRT](../../../002-TikTok-polerad.srt) · [Före och efter](../../../002-TikTok-fore-efter.mp4) · [Kontaktkarta](../../../002-TikTok-kontaktkarta.jpg)

2 min 19,5 s vid 24 b/s, 1080 × 1920, H.264 i BT.709. Filmen har 38 utsnitt och 56 inbrända texter med radbrytning och typografi från 001. SRT-filen återger samma text. Jämförelsen är ett ljudlöst urval på 19,2 s med samma bildnummer i båda halvorna.

## Tagningar och klippning

[Källor och SHA-256](kallor.json) omfattar 19 unika Flow-original. Lutningen ligger på två ställen. Alla motsvarar lokala nedladdningar i 360 × 640 eller 640 × 360. Fem grundtagningar täcker paketet, blosset, lutningen, rökpausen och mobillyftet. Den tidigare stående filmen använde redan F04, F05, F06 T2, F09 och den korrigerade F10 T2. Den liggande 002-Balkongen-Flow saknade dessa byten. Det separata liggande montaget i montage-02 har gett Johan hans ögon i johan.js.

| Källa | Val i nya stående filmen |
|---|---|
| F01 | Spetsen möter Emmas stilla bloss. Glöden går över innan Ingrid drar undan handen. |
| F02 | Första korta slaget till askningen, två separata släpp mot burken vid fimpningen. |
| F03 T2 | I första tagningen gick armarna ut åt sidorna. Ruta 946 i filmen klipper till Ingrid. T2 använder 0–36 i alfafilen, sedan Emmas svar på 1015. Ingen intern skarv till greppet. |
| F04 | Telefonen följer samma perspektiv i tre bilder. Skärmen släcks bakom tummen. Hela tumrörelsen ryms före Ingrids närbild på 1548. |
| F05 | Handen vilar kvar på bröstet. Ingrids ”Åh, fy fan” täcker bytet till Emmas andra handpose. |
| F06 T2 | Sammanhållna fingrar vid glaset. Den första tagningen gav en ring mellan tumme och pekfinger. |
| F07 | Blicken går först vid dörren. Ingrid behåller riktningen i närbilden på 3172, följer handen och tittar upp igen. |
| F08 | Johan vid dörren och med öppen hand. En kort blick ned innan Emma räcker fram cigaretten. |
| F09 | Båda männen i köket, sedan basisten ensam. Ansiktet följer lutningen mot telefonen. |
| F10 T2 | Den korrigerade spetsen kompenseras med tio källpixlar. Armen går fri från hakan och burken. |
| F11 | En enda otänd cigarett. Greppet släpper först när den vilar i Johans hand. |

## Egenkontroll

1. **Placering.** Jämförde [förra filmen](granskning/fore.jpg) med 001, råtagningar, alfakanaler och renderade detaljbilder. Originalhuvudena ligger kvar. Hudens kontur styr spårningen. Vid Ingrids vändning används kindernas läge och en separat profilkurva. Hår framför ansiktet hämtas ur samma ruta.
2. **Kontinuitet.** [Skarvarna i följd](granskning/efter-skarvar.mp4) visar 12 rutor före och 12 efter vart och ett av 37 klipp. På bildarken i granskning ligger de 12 föregående rutorna överst i varje par. Den första exporten visade [ojämn tumkant](granskning/tumme-prov.jpg) och [färgspill i greppet](granskning/grepp-prov.jpg). Andra passet ändrade mask, färg, munnycklar, handhöjd och blickriktning. Slutbilden går till svart på 3341. Spelaren visade alla 888 rutorna i [normal hastighet](granskning/efter-1.json) och [halvfart](granskning/efter-0.5.json) utan rapporterade tapp. [Detaljbilderna](granskning/detaljer.jpg) visar den tidigare filmen till vänster och den nya till höger.
3. **Ljud och sammanhang.** AAC-spåret är byteidentiskt med båda tidigare 002-mastrarna. Munnarna kontrollerades mot Emma-synk.wav, tidsjusterad Ingrid-synk.wav och den avkodade mixen under Johan. Samtliga tre gav bäst tidsmässig överensstämmelse vid noll rutors förskjutning inom ±4 rutor. Energitestet kan inte avgöra varje fonem. Detaljer finns i [kontroll.json](kontroll.json).

Fingrar, enstaka hårstrån och kanter mellan fingrarna i överlämningen är fortfarande mjukare än de lokalt ritade ögonen och läpparna. Enligt [körjournalen](../../flow-helkropp/Status-omgang-02.md) skapades omgång 2 i 360p. Om större original finns är F11, överlämningen, ett bra första test innan fler tagningar byts ut. Ingen ny Flow-generering, musik eller röst har tillkommit. Textytan har kontrollerats i bildfilen. TikToks visning kan variera mellan enheter.

## Bygg om

Kör `bash bygg.sh` härifrån med projektets källfiler. Testat på macOS med Node 24, Playwright 1.49.1 och Chromium, Python 3.9 med NumPy, OpenCV och Pillow samt FFmpeg och ffprobe 9.1. Vid behov anger NODE_PATH mappen med Playwright. D kan ange en tom, absolut arbetsmapp. Grundfilerna och 001 läses enbart. Bygget ersätter den polerade utgåvan, dess jämförelse och kontrollfiler.

För uppspelningsprovet används samma D och NODE_PATH samt installerad Chrome. Kör `node playback.cjs efter 1` och `node playback.cjs efter 0.5`. För den tidigare klippningen används `python3 kontroll.py fore` och `node playback.cjs fore 1`.
