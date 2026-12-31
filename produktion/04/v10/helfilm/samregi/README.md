# Toalettkön och Sejdeln · Samregi

[Spela hela filmen](Toalettkon-samregi-9x16.mp4) · [Välj scen](Scenbilder.html) · [Svensk text](Toalettkon-samregi.srt)

Samregi kombinerar [de nya figurerna](../nyrigg/README.md) med [Samspels blickar, pauser och klippning](../samspel/README.md). Filmen är 3 min 44,04 s och innehåller 5 377 bildrutor i 1080 × 1920 vid 24 bilder/s. Det svenska stereoljudet kopieras direkt från Samspel. De 90 texterna finns både i bilden och i en separat SRT-fil.

Emma har röd läppfärg, kort stickad tröja, svart kjol, strumpbyxor och snörkängor. Utanför Pustervik bär hon sin gröna jacka med märket. Ingrid har ljusa ögonbryn, fräknar, rosa läppar, jeansjacka utan märkknapp och sneakers. Båda använder karaktärsstudions viloposer, handformer och ärmar. Vid kontakt med kortet, mobilen, burkarna och väskan följer händerna rekvisitan.

| Tid | I bilden |
| --- | --- |
| 00:10 | Texten om Norrlands ligger kvar på samma höjd genom klippen. |
| 00:37 | Emmas handled lämnar viloposen innan fingrarna öppnas. Den nya skuggan täcker hela armen. |
| 01:13 | Tummen trycker tidigare så att den borttagna gillamarkeringen syns längre. |
| 02:04 | Emma håller handen nere och tittar mot dörren innan hon lutar sig mot Ingrid. |
| 02:35 | Kortets hörn ligger kvar i dörrspringan medan handleden vrids. Även vid nästa försök ligger karmen kvar i bild. |
| 02:46 | Ingrid nickar på ruta 4 004. Emma svarar på 4 007. |
| 02:50 | Vakten avbryter när båda balanserar på ett ben. |
| 03:04 | Burkarna får 16 rutor före frågan. Vaktens krage döljer nackens kant när han lutar huvudet. |
| 03:16 | De möter varandras blick när Ingrid tar tillbaka sin burk. |
| 03:39 | Direktklipp till Sejdeln. Ett svagt kantljus gör figuren utanför fönstret lättare att läsa. |

## Bygg från projektroten

Använd samma underlag och verktyg som för V10 Tajt. Sätt NODE_PATH till Playwright-installationens node_modules om den är extern. Renderingen skriver till renders/helfilm10/samregi. De tidigare versionerna behåller sina egna exportmappar.

```sh
d=produktion/04/v10/helfilm
node "$d/samspel/kontroll.cjs"
node "$d/samregi/kontroll.cjs"
SAMREGI=1 GPU=1 PAGES=4 node "$d/render.cjs" film
python3 -B "$d/samregi/export.py"
```

Byt ut film mot exempelvis `small 899 900 930 1779 3005 3734 4004 4428 4445 5140 5330` för provbilder. Exporten kontrollerar alla bildtider, ljudpaket, båda ljudkanalerna och textade rutor och bygger scenöversikten.
