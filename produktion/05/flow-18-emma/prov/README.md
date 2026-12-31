# Balkongen · Bild 18 med Emma från Flow

[Filmprov med ljud](Balkongen-18-Flow.mp4) · [Jämförelse](Jamforelse-18.mp4) · [Frilagd Emma med alfakanal](Emma-frilagd.mov)

I filmprovet ligger bild 18 mellan 3,00 och 5,50 sekunder. Bilderna 17 och 19 samt hela ljudet kommer från helfilm-hybrid. Jämförelsen visar originalet överst och provet underst, först med ljud i normal fart och sedan tyst i halvfart.

Flow-original.mp4 är en kopia av Paper_cutout_figure_leaning_right_e97e9f6a.mp4. Friläggningen behåller alla 96 rutor, även händerna och det tomma ansiktet. MOV-filen använder QuickTime Animation med alfakanal utan ljud. Bild 18 använder samma utsnitt som tidigare och visar överkroppen.

[frilagg.cjs](frilagg.cjs) tar bort grönt och mäter den tomma ansiktsytans rörelse i 360 × 640. [scen.js](scen.js) behåller startposen under leendet och använder utvalda rutor 32–61 ur Flow-videon på filmrutorna 2588–2603. Rörelsen börjar efter blicken mot telefonen. Hela Flow-huvudet ersätts av Emmas befintliga huvudrigg med hår, glasögon, fräknar och mimik. Hals och krage möts vid ett rörligt fäste. Tröjans ljus anpassas till balkongen. Källans upplösning gör den lite mjukare än huvudet.

Kör `bash bygg.sh` här för att återskapa provet med Node, Playwright med Chromium, FFmpeg och projektets hybridfilm. Ange NODE_PATH till Playwright om det behövs. Mellanbilderna sparas i den temporära mapp som skrivs ut. [kontroll.json](kontroll.json) visar vald källruta, munposition och huvudvinkel per filmruta. Originalfilmen lämnas orörd.
