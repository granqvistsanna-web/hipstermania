# Hipstermania · Burkarna och Pustervik

Fortsätt i det befintliga projektet Hipstermania. Arbeta som animatör och regissör. Polera först scen 4A, Burkarna, och gör därefter en separat version med ett kort intro utanför Pustervik. Genomför ändringarna, rendera, titta på resultatet och iterera. Behåll den nuvarande klippningen som jämförelse. Låt helfilmen och manusutkasten vara orörda.

## Börja med att titta och lyssna

Se `produktion/04/4a/Burkarna.mp4` med ljud och granska sedan handrörelserna i halv fart i `produktion/04/4a/Riggstudio.html`. Använd `referenser/Hipstermania-stil-och-storyboard.png` och `referenser/04-vakten.png` för teckningsstil, ansikten och material. Behåll de korniga pappersytorna, den slitna denimen, den stickade tröjan, tunna tonade konturer och återhållsamt kantljus. Låt texturerna följa formerna. Håll bakgrund, kö, figurer, rekvisita och ljus i egna lager.

## Börja med armen som bär burken genom skålen

Följ Emmas hand på bildens vänstra sida från kassen, över bröstet och tillbaka. Se om överarmen tappar volym, om armbågen byter sida eller om ärmen försvinner mot tröjan. Rätta grundriggen där felet uppstår. Använd en tvådelad arm med stabila längder, tydlig böjriktning och en handled som kan vrida sig utan att greppet glider. Låt nyckelben, axel och bröstkorg hjälpa till när handen sträcks fram. Rita särskilda mellanposer för kortningar, knogar, tumgrepp och veck i mudden där interpolation ger en svag silhuett.

Granska följande passager i originalets bildrutor vid 24 bilder per sekund. Räkna från noll före introt.

* **0–66.** Emma dubbelkollar kön. Blicken går först. Bågar, glas, skalmar och pupiller följer samma huvudvridning. Personen bakom tjejen i keps tittar ner i mobilen. Behåll folk i kön och rörelse i konsertljuset.
* **67–152.** Ingrid skymmer kassen. Visa hur Emma särar på öppningen och hur tyget spänns under vikten. Följ remmen från axeln till sömmen. Se till att fingrarna hamnar på rätt sida av tygkanten och att burkarna håller sina positioner genom klippen.
* **153–343.** Låt Emmas blick på tröjan, lilla skratt och paus före ”Det här är en princip” bära skämtet. Ingrid får fatta vad Emma tänker säga en aning för tidigt. Behåll nuvarande svenska tagningar, dialekt, ordalydelse och läppsynk.
* **344–408.** Visa vikten när båda Slottsburkarna lyfts. Ingrid har redan handen framme. Låt hennes fingrar sluta sig innan Emma släpper. Använd samma burk och samma kontaktpunkter under hela överlämningen. Granska särskilt bildrutorna 377–399 från båda figurernas lager.
* **409–450.** Visa hur pekfingret får fatt i ringen och tummen tar stöd. Behåll två olika knäpp på rutorna 420 och 433. Matcha grepp och vilken hand som håller respektive burk före och efter närbilden.
* **451–513.** En tyst, lite busig skål. De möter blicken, Emma tar initiativ och Ingrid svarar. Burkarnas övre kanter möts en gång på ruta 479, exakt på klonket. Se till att ingen ärm döljer greppet. Låt händerna fjädra tillbaka i olika takt och ge plats åt deras lilla samförstånd utan extra replik.

## Nytt intro · Göteborg, hösten 2014

Gör en separat öppning på ungefär fyra sekunder. Använd `referenser/Pustervik-kvall.png` som förlaga för husets hörn, den röda PUSTERVIK-skylten, de välvda fönstren, spårvagnsledningarna och det varma gatljuset. Teckna om platsen i seriens pappersstil. Använd en lugn vid bild med läsbar skylt och entrén i samma komposition. Håll fasaden i svala, dova blå och plommonfärgade toner. Låt rött och bärnsten dra blicken till dörren.

I förgrunden står tre vuxna konsertbesökare och röker. En kupar handen runt en tändare, en annan andas ut en tunn strimma rök som vinden tar åt sidan. Den tredje håller upp dörren för någon på väg in. Fördela rörelserna över tiden så att de hinner läsas. Animera glöd, fingrar, huvudvridning, viktförskjutning och upplösande rök var för sig.

Låt dämpad gatutrafik och ett avlägset spårvagnsljud rama in bilden. När dörren öppnas spiller varmt ljus ut över trottoaren och sorlet från den befintliga lokalen kommer fram. Klipp till Emmas första blick medan sorlet fortsätter. Ingen berättarröst eller ny dialog. Bevara pauserna inne i kön.

## Arbetsfiler och leverans

Fortsätt med kodstyrd 2D i `scenes/film/4a.js`, `ensemble.js`, `set.js` och `acting.js` i samma mapp. Ljud, textning och tider finns i `produktion/04/4a/`. Använd befintliga `render.cjs`, `package.cjs` och `check-studio.cjs` med flaggan `--4a`. Isolera ändringar som annars påverkar andra scener. Håll introt separat så att inomhusscenens lokala bildnummer förblir stabila.

Leverera två ljudsatta MP4-filer i 1920 × 1080, 24 bilder per sekund, en med och en utan intro. Uppdatera riggstudion. Kontrollera båda filmerna med ljud i normal hastighet och granska kassen, överlämningen och skålen i halv fart och bildruta för bildruta. Rätta synliga hopp, glidande händer, dubbla lemmar och fel i lagerordningen. Kontrollera att undertexter, knäpp och skål ligger rätt även efter introt. Länka filmerna och nämn konkret vad som återstår.
