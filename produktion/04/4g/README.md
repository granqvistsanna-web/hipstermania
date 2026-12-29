# Hipstermania · 4G · Sejdeln

[Film med ljud och valbar svensk text](4G-Sejdeln.mp4) · [Manus](../v5/4G-Sejdeln.txt) · [Ljudmix](mix.wav) · [Undertexter](Sejdeln.srt) · [Före miljöbytet](4G-Sejdeln-tidigare-pub.mp4) · [Första versionen](4G-Sejdeln-forsta-versionen.mp4)

294 rutor i 1920 × 1080 vid 24 bilder per sekund. Rutor räknas från noll.

| Ruta | Händelse |
| --- | --- |
| 0 | Emma och Ingrid går från Pustervik. Dörren slår igen på ruta 14. |
| 36 | Kameran följer dem. Ingrid inleder med ”Jaha” och väntar före ”Sejdeln då?”. |
| 106 | Emma svarar och markerar ”hellre hem” med handen. |
| 149 | Rakt klipp till baren och fönsterbordet med två stora stark. |
| 188 | Klipp närmare när Emma vänder sig mot Ingrid. Bilden ligger kvar genom slutrepliken. |
| 191 | ”Alltså, det är ändå mysigt här.” |
| 211 | Skåpbilen passerar och gubben blir synlig på m-ljudet i ”mysigt”. |
| 259 | Ingrid svarar ”Mm” med en liten nick. |
| 282 | Svart. |

## Promenaden

[Närbilder av tygkassen och Emmas händer](Sejdeln-hand.jpg) från rutorna 34, 98 och 121. Emma håller remmen mellan tummen och fingrarna medan hon går. Hon drar upp kassen en aning innan hon svarar. Den fria handen öppnas på ”hellre hem”.

## Sejdeln

[Översikt av baren](Sejdeln-baren.jpg) · [Närbild vid fönstret](Sejdeln-fonstret.jpg)

Den tecknade miljön bygger på de tre referensbilderna av [entrén](referenser/entre.png), [borden](referenser/bord.png) och [baren](referenser/bar.png). Entréskylten hör till exteriören. Den breda bardisken, ölkranarna och flaskhyllorna syns till vänster om Emma i båda utsnitten. Fönstret mellan Emma och Ingrid ger fri sikt ut mot gatan. Placeringen och texten på griffeltavlorna är fria tolkningar för scenen.

## Rösttagningar

[Emma 2](roster/Emma-2-152513.mp3) och [Ingrid 1](roster/Ingrid-1-152500.mp3) är de två hela inspelningarna från ElevenLabs den 29 december 2026 kl. 15.25. Ingrids fråga, Emmas båda repliker och pauserna ligger på inspelningens tidslinje förskjuten en sekund för promenaden. Det andra, lägre ”Mm” ligger på det förstas plats. Ingen replik har ändrat hastighet.

Första versionens fyra numrerade ljudfiler finns kvar i `roster/`. [Scenkoden](../../../scenes/film/sejdeln.js) styr gång, blickar, munformer, puben och fönstret. [Klipplistan](tider.json) anger start och slut i källan, placering före tidsförskjutningen och målnivå för respektive replik. Slutrutor är exkluderade.

## Lokal rendering

Kör från projektroten med Python 3, NumPy, FFmpeg, Node och Playwright med Chromium. Samtliga röster finns lokalt.

```sh
python3 produktion/04/4g/ljud.py
export NODE_PATH="$PWD/renders/4a-review/node_modules"
node produktion/04/4g/render.cjs
```

Kontrollera fönstret med `node produktion/04/4g/render.cjs renders/sejdeln 209-215`.
