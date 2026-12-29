# Toalettkön · Filmprov till manus 5

[Film med Pustervik](Toalettkon-v5.mp4) · [Ljudmix](Toalettkon-v5.mp3) · [Svensk text](Toalettkon-v5.srt) · [Manus](manus.txt) · [Separata repliker](repliker/)

5 030 bildrutor i 1920 × 1080 vid 24 bilder per sekund. Filmen börjar med fyra sekunder utanför Pustervik. Den följer de nya inspelningarnas tempo. Kroppsrörelser och kameror kommer från 4A, fortsättningen i 4B och den första helfilmen. Munrörelserna är en första synkning utifrån frasstarter och ljudnivåer.

## Röster

| Roll | Tagningar i filmprovet |
| --- | --- |
| Emma | Emma 2, samtliga 19 repliker och sucken i 4B |
| Ingrid | Ingrid 1, 13 nya repliker. Öppningsfrågan och ”socialliberal” kommer från tidigare tagningar. |
| Tjejen i basker | Anna 1, två repliker |
| Tjejen med plastkortet | Elin 1, en replik |
| Killen i jeansjacka | Tidigare tagning från bildmanuset |
| Ordningsvakten | Vakten 1, åtta nya repliker inklusive båda ”Mm” |

De nya inspelningarna från ElevenLabs ligger i `roster/`. Tiderna i filnamnen anger lokal tid den 29 december 2026. `tider.json` anger källfil, klippunkter, filmrutor och text för varje replik. Källans sluttid och filmens slutruta är exkluderade.

Ingrids första replik är ”Vi kan väl bara köpa en?”. Elins tagning slutar vid ”plastkort”. Vakten säger SLOTS och avslutar med ”Jackorna också. Kom här.” Filmen och undertexterna följer tagningarna. Manusfilen är bevarad.

## Bygg från projektroten

Python med NumPy, FFmpeg, Node och Playwright med Chromium krävs. Körningarna använder lokala filer. MP4-filen sparas utanför Git.

```sh
python3 produktion/04/v5/klipp.py
NODE_PATH="$PWD/renders/4a-review/node_modules" node produktion/04/v5/render.cjs
```

Med `--byt-roller` på första kommandot får Elin baskern och Anna plastkortet. Kör sedan renderingen igen. Med `--prov` på det andra kommandot får du en kontrollbild per replik i en tillfällig mapp.
