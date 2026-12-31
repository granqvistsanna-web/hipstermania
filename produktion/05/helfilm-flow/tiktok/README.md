# 002 · Balkongen i stående format

[Hela filmen](../../../002-TikTok.mp4) · [Svensk text](../../../002-TikTok.srt) · [Klippet vid 0:39](Overgang-0039.mp4) · [Metoden för 001](../../../04/v11/tiktok/Flow-001.md)

Kör `bash bygg.sh` här för att bygga den stående versionen med Node, Playwright, Python 3, ffmpeg och ffprobe. Ange NODE_PATH om Playwright ligger utanför projektet. Om D anges ska den peka på en separat arbetsmapp för den stående filmen. Bygget läser befintliga Flow-underlag, klipp, ändringar i ljudet och den liggande filmens stereomix. Ingen ny generering görs.

- Kamera och komposition styrs i kamera.js. Tidslinjen för samtliga 27 delklipp finns i format.cjs. t är den färdiga filmens bildruta, i är bildrutan i respektive scens tidigare tidslinje och j är rutan i Flow-tagningen.
- Huvud, hår och händer följer originalen i Flow. Ansiktsdragen och textningen ritas efteråt. F04, F05, F06 T2, F09 och F10 T2 använder de nya alfafilerna från omgång två. F03 använder första tagningen för att kunna visa gesten utan en extra skarv mitt i bilden.
- Emma ligger kvar i närbild fram till och med ruta 945. På ruta 946 klipper vi till Ingrid. Den första stavelsen kommer på ruta 947. I den liggande versionen bytte båda pose samtidigt på ruta 936.
- Två motbilder använder Ingrids repliker 23 och 25. Klippet tillbaka till Emma på ruta 2208 följer svaret och låter henne lyfta cigaretten utan ett extra klipp under repliken.
- export.py lägger ihop bilderna utan omkodning och jämför ljudströmmen mot 002-Balkongen-Flow.mp4. Den kontrollerar alla bildtider och läser ut den inbrända textens radbrytningar till SRT.
