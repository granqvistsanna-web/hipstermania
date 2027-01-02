# 003 · Lista · Ljus på Café Publik

**Klippning 10** · [Film](v10/003-Lista.mp4) · [Utan text](v10/003-Lista-utan-text.mp4) · [SRT](v10/003-Lista.srt) · [Före ändringen](../review-v10/003-Lista.mp4)

[Djungeltrumman](v10/Djungeltrumman.mp4) · [Emma 11](v10/Emma-11.mp4) · [Anton](v10/Anton.mp4) · [Alla ljusversioner](../../ljus/README.md)

**Klippning 9** · [Film](003-Lista.mp4) · [Utan text](003-Lista-utan-text.mp4) · [SRT](003-Lista.srt) · [Före ändringen](../review-v9/003-Lista.mp4)

[Seriens ljusrecept](../../recept/Ljus.md) · [Jämför 001–003](../../recept/Ljus-001-003.jpg) · [Före och efter](../../recept/Ljus-003-fore-efter.jpg)

I den första närbilden av Emma fick håret samma korn som väggen. När Ingrid kom i bild såg jackan gråare ut än på balkongen. Nu hålls rummets slutkorn utanför figurerna med deras gemensamma alfamask. Ljusfallet från pendlarna är kvar. I tvåbilden ligger glasen fortfarande framför händerna vid skålen.

## Följ Emmas käke

![Vänster utan tillägget. Höger med kort varm skugga.](../../recept/Emma-halsskugga.png)

Vid 2:02,50 i klippning 10 syns den nya skuggan under hakan. När Emma pekar följer den käken med [automatisk spårning](../../ljus/README.md#automatisk-spårning). I slutet av filmen tonar den bort när förlagans skugga blir synlig. Handen vid kinden har redan en målad skugga i början av filmen. [Figurton och skugga](figurton.py) används av båda klippningarna.

## Mätning i exporterad film

Samma 48 × 48 pixlar före och efter, centrerade vid angivna koordinater från övre vänstra hörnet i 1080 × 1920. Siffrorna visar lokal variation i ljushet. Från BT.709-luma i 8 bitar dras en kopia med gaussisk oskärpa, sigma 2 px. Tabellvärdet är standardavvikelsen för skillnaden. Komprimering, små streck och fräknar bidrar också. Använd värdena för att jämföra samma ruta.

| Utsnitt | Tid | Mittpunkt | Före | Efter |
| --- | --- | --- | ---: | ---: |
| Emmas kind | 0:08 | 636, 914 | 2,57 | 1,64 |
| Emmas hår | 0:08 | 354, 741 | 1,97 | 0,53 |
| Tröjan | 0:08 | 255, 1264 | 2,26 | 0,91 |
| Väggen vid Emma | 0:08 | 842, 228 | 1,78 | 1,78 |
| Ingrids kind | 0:11 | 540, 893 | 1,99 | 0,55 |
| Knuten | 0:11 | 673, 351 | 2,04 | 0,61 |
| Jackan | 0:11 | 319, 1321 | 2,58 | 1,44 |
| Väggen vid Ingrid | 0:11 | 210, 288 | 1,75 | 1,75 |

Medianfärgen i jackan ändrades från RGB (74, 81, 116) till (48, 66, 103). I knuten ändrades den från (240, 183, 90) till (246, 196, 104). Behåll skillnaden mellan varmt kaféljus och blå kväll när du jämför med balkongen.

### Lokala referenser för granskning

Rig Hero jämförde utsnitten av Emma (95, 360, 846, 987) och Ingrid (151, 232, 780, 910) med högerspalterna i färgproven. Samma rutor vid 0:08 och 0:11 är identiska mellan klippning 9 och 10 för respektive ljusversion. Alla fyra referenser har rollen `style` och används enbart för granskning. Säkerheten är medel, 75/100, för varje rad. Färghistogram och detaljmängd kan inte ensamma fastställa stilen. Handen, posen och kaféväggen ingår i måttet och skiljer sig från referenserna.

| Referens | Likhet före → efter av 100 | Iakttagelse |
| --- | --- | --- |
| polished-001-emma | 67,73 → 65,75 | I kön syns en smal ljus hårkant. På Publik vilar handen mot kinden. |
| polished-002-emma | 69,08 → 64,72 | Emmas kind är ljusare i kaféet. Behåll skillnaden och följ färgen genom bågarna. |
| polished-001-ingrid | 54,55 → 54,46 | Knuten är jämnare på Publik än vid dörren i kön. |
| polished-002-ingrid | 58,74 → 65,48 | Mer guld i knuten och djupare blå jacka för Ingrid närmare balkongbilden. |

Tre av fyra helhetsvärden sjönk något. Vid nästa prov, jämför frilagd hud, hår och tyg separat från rummet innan du ändrar ljuset. Kontrollera framför allt att Emmas tinning och kind får samma ljus på var sin sida om bågen.

Lokala rapporter under `.rig-hero/reports/` i projektroten

| Figur | Före | Efter |
| --- | --- | --- |
| Emma | `2f866a7a-f679-40c3-b1d9-8924be3162e8.json` | `34f62998-d862-4f5a-af19-356613cb4d58.json` |
| Ingrid | `a9fda44a-1818-4424-95b1-f6b27f6d95a7.json` | `e38140f6-5652-48ec-a423-99c7668d297e.json` |

## Bygg från projektroten

Kör den separata ljusversionen för nya prov. Den läser [polished](../../character-look.json), bygger om bildlagren och kopierar ljudströmmen och SRT från motsvarande klippning. De ursprungliga granskningsfilmerna ligger kvar. Byt `v10` mot `v9` i de två första kommandona för det kortare klippet.

```sh
python3 -B produktion/06/ljus-003/bygg.py v10
python3 -B produktion/06/ljus-003/kontroll.py v10
python3 -B produktion/recept/bildprov.py
python3 -B produktion/05/helfilm-flow/tempo/spelbok.py
python3 -B produktion/05/helfilm-flow/tempo/recept.py
```

[Kontrollen](kontroll.py) jämför alla bildtider vid 24 b/s, avkodar filmerna och kontrollerar AAC och SRT. Klippning 10 har 3 636 rutor (2:31,50) och klippning 9 har 3 324 (2:18,50). Kontrollera varje ljusversion mot sin egen klippning. Emma 11 är 13 sekunder längre i klippning 10.
