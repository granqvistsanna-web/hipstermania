# Balkongen 004

[Helfilm](Balkongen-004.mp4) · [Utdrag med ljud, 29,25 s](Balkongen-004-utdrag.mp4) · [Föregående version](../montage-03/README.md)

Kopian bygger på montage 03. Alla elva huvudtagningarna ingår. Bildformatet är 1920 × 1080 med 24 bilder/s. Helfilmens ljud och svenska textspår kopieras utan omkodning.

## Ändringar

- Vid 0:03 i utdraget, 0:18,75 i filmen, syns Ingrid från ryggen. Bild 04 bygger på en speglad detalj ur F06 T2 med ny jackaxel, krage och hårslingor efter [karaktärsbladet](../../../../characters/ingrid/sheets/01-Modell.png). Den lyfta armen från torkningen är bortmaskad.
- Vid 0:09 i utdraget, 0:50 i filmen, syns Emmas hår och krage från F06 T2. Den nya förgrunden använder högre upplösning, något vidare utsnitt och ingen avsiktlig oskärpa.
- F04 i 720p används i samtliga tre mobilbilder. Tummen ligger framför sms-texten. Gården, replikernas tidsläge och sms-historiken är kvar.
- Bild 05, 09 och Ingrids reaktion i 13 har en vy mot balkongdörren. Emmas närbilder i 13 och 14 visar gårdssidan. Fönsterkarmarnas lutning och placeringen av lampan, växten och grannhuset följer respektive vinkel. De bredare tvåbilderna behåller sin tidigare kameravinkel.
- Användarens [F!-original](FI.png) sitter på dörren, inklusive vid båda öppningarna. I de befintliga tvåbilderna följer dekalens rörelse dörrens animeringskurva.

## Flow och kostnad

Båda filerna är Flows egna uppskalningar från 360p till 720p, vilket var högsta tillgängliga nedladdningsvalet. De har 96 rutor, 24 b/s och varar 4 sekunder. Jämförelse med nedladdade filer gav identiska byte. Ingen ny generering och inga köp. Oförändrat saldo på 976 krediter. Kostnad för denna omgång är 0 krediter.

| Källa | Frilagd ProRes 4444 |
|---|---|
| [F04 · mobil](../prov/F04-04-11-19-Ingrid-Tumme-720p.mp4) | [F04 med alfa](../prov/alfa-720p/F04-04-11-19-Ingrid-Tumme-720p-alfa.mov) |
| [F06 T2 · ryggar](../prov/F06-T2-16b-Ingrid-Emma-Torka-rutan-720p.mp4) | [F06 T2 med alfa](../prov/alfa-720p/F06-T2-16b-Ingrid-Emma-Torka-rutan-720p-alfa.mov) |

## Bygg om

Kräver 003, projektets befintliga rigg och källfiler, Python 3 med OpenCV och NumPy, Node med Playwright och Chromium, FFmpeg och ffprobe. Kör i den här mappen. Första steget behövs bara om alfaklippen saknas.

```sh
export D="$(mktemp -d)"
python3 frilagg.py F04 F06
node render.cjs film
python3 -B dekal.py
python3 -B montera.py
python3 -B kontroll.py
python3 -B utdrag.py
```
