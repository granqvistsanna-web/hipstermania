# Hipstermania i 3D · Dubbelkollen

[Öppna det interaktiva stilprovet](Stilprov.html) · [Se blickväxlingen](Dubbelkollen.mp4) · [Jämför de tre stegen](Stilblad.png) · [Öppna i Blender](Dubbelkollen.blend) · [Stillbild i 1080p](Blick.png)

Öppna Stilprov.html lokalt och välj Volym, Textur, Kontur eller I kön. Filmen och alla fyra bilderna finns i HTML-filen och kan visas offline.

## Bildregi

**Behåll det torra ansiktsuttrycket.** Djupet blir tydligast när Emma vrider sig. Den bortre bågen smalnar av och skalmen på nära sidan blir synlig. Samtidigt räcker en rak linje och en liten pupill för att visa vem hon tittar på. På Ingrid fungerar den spetsiga näsan och de två ringarna på samma sätt.

**Använd den målade miljön som scenografi.** Bakgrunden är en dämpad, oskarp version av `backgrounds/04-ko.png` på ett eget plan. Den ortografiska kameran håller ansiktenas proportioner nära stilreferensen. Låt scenljuset från vänster ge en tunn varm kant, särskilt i Emmas mörka hår. Förlagorna är [stilbladet](../../../referenser/Hipstermania-stil-och-storyboard.png), [vakten](../../../referenser/04-vakten.png) och [Ingrids modellblad](../../../characters/ingrid/sheets/01-Modell.png).

**Skilj materialen åt.** Hud har fint korn och en bred korallröd skugga. Ull har tätare lodräta maskor och en modellerad halsmudd. Denim har sned väv, blekta sömmar och oregelbundna slitmärken. Papperskorn och slitage använder lokala 3D-koordinater. De följer varje del när den rör sig.

**Håll konturen tunn.** I den här beskärningen ger ett yttre skal på 0,007–0,016 Blender-enheter ungefär 2–4 pixlar i 1080p. Använd mörkare lokalfärg längs kind, hår och jacka. Ögonlock och mun får den mörkaste linjen. Jämför samma pose på [stilbladet](Stilblad.png). I den första bilden har volymerna en neutral lerton, i den andra syns material och i den tredje tillkommer konturerna.

## Rörelseprov

Fem sekunder utan ljud i 24 bilder per sekund. Provets egna bildnummer börjar på ett och är frikopplade från klippningen av 4A.

| Rutor | Spel |
| --- | --- |
| 1–28 | Emma flyttar blicken på ruta 10. Huvudet följer, sedan axlarna. |
| 29–46 | Ingrid märker sidoblicken och vänder sig mot Emma. |
| 47–65 | Emma tittar tillbaka och höjer hakan lite för att möta Ingrid. |
| 66–95 | Emma ler först. Ingrid svarar efter en kort paus. |
| 96–120 | Ingrid nickar. De återgår till utgångsläget. |

**Räckvidd.** Provet är byggt för närbilder från front till trekvart. Båda har överkropp, huvud, axlar, ögon och mun. Armarna slutar utanför utsnittet. Helkropp, händer, burkgrepp, läppsynk och ren profil är kvar att lösa. I de största vridningarna hamnar den bortre pupillen nära ansiktets kant. Testa ett grepp om en Slottsburk med en roterande handled som nästa prov innan fler scener byggs om.

## Arbeta i Blender

Filen är skapad i Blender 5.3 och har bakgrunden inbäddad. Dra i tidslinjen i solidvy för poserna. Tryck F12 för den färdiga bilden med material och konturer. Slå på **Show Overlays** i 3D-vyn.

- Välj skelettet Emma eller Ingrid i Outliner. Gå till Pose Mode och välj benet Huvud. Lokal Y vrider huvudet i sidled. Glasögonens delar är låsta till samma ben.
- Kropp, Axel.V och Axel.H bär överkroppen. Delarna är fästa vid ben med fast form. Det finns ingen simulering av tyg eller muskler.
- Öga.V och Öga.H styr ögonlocken. Pupill.V och Pupill.H styr blicken. Ingrid har också Vita.V och Vita.H för blinkningarna. V och H avser vänster och höger i kamerans frontvy.
- Mun flyttar munnen. Kurvan Mungipa har formnyckeln Snett leende. Fördröjningen i håret styrs av Page på Emma samt Slinga och Ringar på Ingrid.
- Konturerna skapas med modifieraren Tusch och ett material som bara syns från skalets baksida. Ljus och skugga styrs av ytnormalerna i materialens noder. Materialen använder ingen separat ljusrigg.

## Bygg om från källan

Spara manuella Blender-ändringar under ett annat filnamn först. Byggskriptet återskapar scenen och skriver över Blender-filen, stilbladet, stillbilden och filmen. Kör från projektroten med Node, sharp, Blender och FFmpeg. Stilbladet använder Impact, Bricolage Grotesque och Courier New.

```sh
bash produktion/04/3d/bygg.sh
```

Variabeln BLENDER kan peka på en annan Blender-binär. Argumentet gpu väljer Metal på Mac. Argumentet resume återanvänder befintliga bildrutor vid en avbruten rendering. För att enbart koda en ny MP4 från 120 färdiga PNG-filer i `renders/3d/film` används `bash produktion/04/3d/bygg.sh klipp`. Filmen och arbetsrutorna ligger utanför Git enligt projektets inställningar.
