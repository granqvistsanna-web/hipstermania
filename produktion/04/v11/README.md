# Toalettkön och Sejdeln · V11

[001 · Hela TikTok-avsnittet](../../001.mp4) · [Scener och tidskoder](tiktok/README.md) · [V11c](mesh/README.md) · [V11b](spel/README.md)

[Se filmen](Toalettkon-v11-9x16.mp4) · [Lyssna på hela ljudspåret](Toalettkon-v11.mp3) · [Svensk text](Toalettkon-v11.srt) · [Inspelningslista](inspelning/Inspelning.html)

Filmen är 3 min 46 s i stående format, 720 × 1280 vid 24 bilder/s. MP3-filen och filmen har samma stereomix.

## Valda röster

[Emma 1](Emma-klipp.json) har 34 repliker. Replik 57 använder den fullständiga tagningen efter omstarten. [Ingrid 1](Ingrid-klipp.json) har 29 repliker och ett röstljud. Replik 32, 43 och 45 använder omtagningarna. Vid 03:36,1 börjar de fyra Sejdeln-replikerna från tagningarna 10.40 och 10.41.

[Kalle](Kalle-klipp.json) spelar killen i kön. ”Mm, verkligen” hörs vid 02:14,4 och ”Ey, du måste vinkla den mer uppåt!” vid 02:37,4. Båda kommer från tagningen 11.01.12.

Vakten och tjejen i kön följer [Duo](../v10/helfilm/duo/README.md). Tjejens separata suck ur inspelningslistan saknas i den klippningen. Tjejen erbjuder ett plastkort. Vakten säger SLOTS, som på burkarna i bild. Inspelningslistan behåller manusets text, även där skådespelarna ändrat en formulering.

## Bygg från projektroten

Behåll underlaget för Duo, inklusive tidslinjen i `renders/helfilm10/tajt`, ljudet i `renders/duo10/mix.wav`, inspelningarna i `repliker` och projektets Playwright-miljö. Använd Python med NumPy och SciPy, Node och FFmpeg.

```sh
python3 -B produktion/04/v11/mix.py
bash produktion/04/v11/film.sh
```

`mix.py` skriver MP3 och SRT samt bildtider, munformer och okomprimerad stereomix i `renders/v11`. `render.cjs` använder Duos kamera och rörelser med den nya dialogen. Tiderna i klipplistorna anges i sekunder i respektive originalfil. Filmens bildnummer börjar på noll.
