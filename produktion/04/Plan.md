# Hipstermania · Toalettkön

[2D-film](Toalettkon-2D.mp4) · [Jämförelse](Toalettkon-jamforelse.mp4) · [Riggstudio](Riggstudio.html) · [Bildmanus](Toalettkon-2D-bildmanus.pdf) · [Rörlig bakgrund](Konsert-loop.mp4) · [Svensk text](storyboard/Toalettkon.srt) · [Manus](Toalettkon-manus.docx)

Filmen omfattar 4A, 4B, 4C och 4F i manusets ordning. Speltiden är 3 min 26 s. Bildmanuset visar 36 nyckelbilder. På sista sidan finns sex extra bilder för att granska klippen. Tidskoden under varje bild avser just den bildrutan, med 24 rutor per sekund.

## Granska rörelser

Den här versionen följer [originalmanuset](manus-original.txt) och de befintliga rösttagningarna. Jämförelseklippet visar den tidigare filmen till vänster och den nya till höger. Båda följer samma ljudspår.

Öppna Riggstudio i en webbläsare. Välj ett av de 21 avsnitten för att upprepa en rörelse. Välj **Hela filmen** för att följa hela klippningen. Prova **Burken byter hand** i halv fart. Släck **Bakgrund** och **Kön** och stega med piltangenterna. Burken som byter hand ligger på lagret **Delad rekvisita**. Den andra följer Emma. **Spara PNG** ger en bild med genomskinlighet där lagren är avstängda.

Riggarna för Emma, Ingrid och vakten har egna poser. Ögonen kan leda en vändning innan haka och överkropp följer. Vid överlämningar hamnar handflatorna bakom föremålet och fingrarna framför. Korridoren och dörren ligger i samma bakgrund. Publik och ljus kan pausas visuellt genom att stänga av deras lager.

Vissa översikter, närbilder av föremål och bilder av biroller använder fortfarande tecknade poser med enklare delrörelser. I dessa bilder är lagerkontrollerna inaktiva. Ryggarna framför vakten är separata tecknade former. De har mindre rörelsefrihet än ansiktena framifrån.

## Regi

| Tid | Handling | Kontrollera vid omklippning |
| --- | --- | --- |
| 00:00 | Emma kollar kön två gånger och rotar i kassen. | Kepsen står närmast bakom Emma. Killarna ser åt annat håll. Först en burk var och sedan två separata knäpp. |
| 00:16 | Samtalet om politik går över i ett samtal om bilen. | Låt Ingrid reagera på Emmas ton. Ge den andra upprepningen av ”bil” tid att landa. |
| 01:08 | Ett ledigt bås får kön att röra sig. | Öppna det högra av tre bås. Det vänstra med hjärtat förblir stängt. |
| 01:10 | Emma upptäcker att låset fortfarande är rött. | Följ blicken åt höger. Behåll båda paren med artiga knackningar. Ett klipp tillbaka till låset och en ny suck kortar manusets tysta minut. |
| 01:43 | Emma börjar tänka på personen bakom dörren. | Sänk sorlet under viskningen. Ge Ingrids ”Hej” ett mjukare anslag. |
| 02:04 | Tjejen i basker tittar ut ur grannbåset. | Det varma ljuset kommer från ett annat bås än det med hjärtat. Kassen kommer ner på golvet. |
| 02:26 | Kepsen erbjuder kortet. Ingrid lämnar sin öl till Emma. | Klippet på händerna visar de två burkarna. Killen i svart ger råd. Killen i blått tittar fortfarande bort. |
| 02:38 | Emma lyssnar. Vakten avbryter. | Glasögonen kommer intill dörren. Emma har en fläck på kinden i nästa vinkel. Vakten kommer in från vänster. |
| 03:00 | Vakten får syn på burkarna. | Följ frågan med Emmas blick ner. Varje ”Mm” har en egen tagning. Håll på vakten efter ”Jackorna också.” |

## Så hänger bilderna ihop

Utgå från [stilbladet](../../referenser/Hipstermania-stil-och-storyboard.png), [bilden med vakten](../../referenser/04-vakten.png) och [Ingrids modellblad](../../characters/ingrid/sheets/Ingrid.pdf). Papperskornet följer figurernas hår, kläder och händer. Ingrid har röd pin på jeansjackan, två ringar i vänster öra och en i höger. En ny vinkel behöver en egen pose för att detaljerna ska hamna på rätt sida.

1. Använd [översikten](../../backgrounds/04-bas.png) för rummets geografi, [tvåbilden](../../backgrounds/04-ko.png) för dialog och [dörren](../../backgrounds/04-dorr.png) för kontakten. Beskär lås, hjärta och handtag tillsammans. Den tecknade dörren finns i flera perspektiv.
2. Lägg konsertlokalen bakom kaklet. Tre grupper av siluetter har olika rörelsetakt, tyngd och förskjutning mellan axlar och huvud. Ljuskäglan ändrar riktning och intensitet långsamt. Håll det röda spilljuset svagare än ansiktena. Filmens klocka styr rörelsen genom klippen. Den separata ljudlösa bakgrunden återkommer till startläget efter 192 rutor.
3. Håll kön på ett eget plan där utsnittet tillåter det. Den gröna kepsen och de gula remmarna gör kön lätt att känna igen. I trängre utsnitt räcker det att se en del av skärmen. När vakten kliver fram skymmer han kön.
4. Använd [2D-riggarna](../../scenes/film/ensemble.js) för blick, mun, huvud, kropp, armar och händer. Sätt kontaktpunkten först vid knackning och kort. Låt axel och handled följa efter. För dialogen om bilen hämtas tajmningen från [dialogprovet](../../scenes/4b/index.html).
5. Kontrollera nästa version utan ljud för att upptäcka flyttade föremål. Lyssna sedan på pauserna och prova texten. Kontrollera särskilt övergångarna mellan de riggade bilderna och de tecknade birollerna.

## Ljud och källor

Emma 1 och Ingrid 1 skapades med göteborgska som dialektönskemål i ElevenLabs. Vakten 1 spelar ordningsvakten. Lily spelar tjejen i basker, Jessica spelar tjejen i keps och Liam spelar killen med glasögon. De sex rösterna har sammanlagt 50 repliker. Korridorljud, steg, burkar, knackningar och kortets skrap ligger under dialogen. Ingen separat musik har lagts till.

[Spelaren](../../scenes/film/index.html) använder samma bildklocka som exporten. För att köra den lokalt med åtkomst till bildlagren kan du starta en lokal webbserver från projektroten och öppna /scenes/film/. För direkt uppspelning räcker MP4-filen.

## Återskapa leveransen

Använd Node med Playwright och Chromium, FFmpeg och Python med NumPy och ReportLab. Bildmanuset använder macOS-versionerna av Arial och Georgia. Allt ljud läses lokalt. Kommandona körs från projektroten.

```sh
python3 produktion/04/storyboard/klipp.py
node scenes/film/render.cjs
node scenes/film/render.cjs --loop
node scenes/film/package.cjs
node scenes/film/check-studio.cjs
python3 produktion/04/storyboard/blad.py
```

Jämförelseklippet kan göras om med `node scenes/film/compare.cjs` när även den tidigare filmen ligger i samma mapp. Vid ändrat manus behöver repliklängder och pauser i `storyboard/klipp.py` följas av nya bildbyten i `scenes/film/film.js`, nya speltider i `ensemble.js` och motsvarande avsnitt i `inspector.html`. Tiderna anges i bildrutor från filmens början. De äldre poserna finns i `acting.js` och `layers.js` och rum, publik och ljus i `set.js`. De sju råarken i `storyboard/bilder` är arbetsmaterial före korrigering av detaljerna. Använd PDF-filen för bildgranskning.
