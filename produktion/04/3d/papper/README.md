# Dubbelkollen · Papper

[Spela den platta versionen](Papper.mp4) · [Växla mellan stilarna](Jamfor.html) · [Se båda samtidigt](Jamforelse.mp4) · [Öppna Blender-scenen](Papper.blend)

## Regi

Låt blicken gå först. I den här tagningen vrider Emma huvudet från ungefär 9 grader åt vänster till 14 åt höger. Skalmarnas längd i bild, nästippens förskjutning och Ingrids örhängen ger rörelsen djup. Håll axlarna nästan stilla och vänta med leendet tills de har mött varandras blick.

Emma har fått en kort rund näsa under bron på glasögonen. Nästippen och det lilla strecket under den är två delar på huvudbenet. Ingrids långa, kantiga näsa skiljer deras silhuetter åt.

## Bild

Tryckfärgerna har samma valör oavsett hur ytorna vänder sig mot kameran. Kornet, ullen och denimväven följer modellerna. Konturskal, reflexer och kantljus är borttagna. Kameran är ortografisk och bakgrunden är något skarpare än i [första provet](../README.md).

Jämförelsen visar två regiversioner med samma tajmning. Pausa vid ruta 26 för Emmas sidoblick eller 84 för det lilla leendet. Den första versionen har större huvudvridningar, ljussättning och de tidigare glasögonen. Den nya har också något vidare utsnitt.

## Återskapa

Blender-filen har en inbäddad bakgrund och två redigerbara riggar för närbild. F12 visar material och textur. Fem sekunder, 1920 × 1080, 24 bilder per sekund, utan ljud.

Kör `bash produktion/04/3d/papper/bygg.sh` från projektroten med Blender 5.3, Node, sharp och FFmpeg. Skriptet läser den tidigare Blender-filen och bygger om Papper.blend, filmen och stillbilden. Spara egna ändringar i en kopia först. Lägg till `resume` för att fortsätta en avbruten rendering. Jämförelsen kräver även den tidigare lokala filmen Dubbelkollen.mp4.
