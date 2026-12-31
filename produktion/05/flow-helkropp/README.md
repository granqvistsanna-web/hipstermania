# Balkongen · Underlag till Flow

Öppna [Balkongen.html](Balkongen.html) i Chrome. Alla filer som översikten använder ligger i samma mapp eller dess undermappar. [Flow-projektet](https://flow.google.com/project/0b4ad7a0-8324-4f88-8ad4-5e8551c51ae3) innehåller de 16 nya bilderna och de två tidigare lokala reserverna. Projektet har totalt 28 referensbilder och åtta videor vid kontrollen. F01, F02 och F11 har genererats en gång vardera i 360p. De kostade sammanlagt 12 krediter. [Se de tre råklippen utan ljud](prov/Tre-Flow-klipp.mp4). Övriga åtta huvudtagningar och tre reserver har inte beställts.

## Montage och fortsatt produktion

1. Använd den färdiga F01 från I6 till I5. Testa de stilla rutorna ur Emma-bloss först. Vid 24 b/s går Ingrids hand fram under ruta 0–22, spetsarna möts på 23–42 och handen går tillbaka på 43–69. Kontrollera spetsen på I5 eftersom marginalen till vänster är liten. Reserv B01 behövs bara om kontaktvinkeln inte håller.
2. Använd de färdiga klippen F02 och F11. Kontrollera att cigaretterna släpps vid olika tidpunkter i F02 och att en enda cigarett byter hand i F11. Använd F02 fram till släppet för askningen om det går. Annars finns B03.
3. Fortsätt med övriga F-tagningar. B02 är ett extra grepp för ingången till citationstecknen. För nya prov föreslås samma fyra sekunder och en variant åt gången som för befintligt material. Välj stående 9:16 för enskilda kroppar och liggande 16:9 för händer och par. Testa 360p innan större upplösning. Kontrollera kostnaden i Flow före varje körning.

Bilder som upprepas används som både start och slut. Bara Flow-material används för karaktärsrörelse i planen, även för ryggar och händer. Behåll stilla kroppar genom att hålla en faktisk ruta ur klippet. Frilägg sedan hela figuren, spåra huvudet, lägg på den godkända ansiktsriggen och håret, och maska fram fingrar och cigg där de passerar munnen. Behåll befintlig regi för dialog, bakgrunder, dörr, ljus, glöd, rök, regn och mobiltext. Kontrollera hårkant, tumme, grepp, riktning, skala och ansiktsyta före montage.

Klipplistan följer 3 184 rutor vid 24 b/s. Bild 16 är delad i fimpning (16a) och ryggar (16b, fil 16.jpg). Bild 22 omfattar också 22b–22d. Scenbilderna är referenser från den tidigare helfilmen. De visar utsnitt och timing och ska inte laddas upp som startbilder.

Bildprompter.md dokumenterar inbyggda ImageGen. Referens I9 är ett mellanled som ersatts av I10. Den lokala kontrollen körs med `node kontroll.cjs`. För att bygga om referensbilder och klipplista i projektet, kör `python3 underlag.py`. För det behövs den tidigare helfilmen och dess klippdata.
