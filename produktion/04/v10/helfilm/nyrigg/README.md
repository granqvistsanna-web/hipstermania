# Toalettkön och Sejdeln med nya riggar

[Spela filmen](Toalettkon-nyrigg-9x16.mp4) · [Hoppa mellan scener](Scenbilder.html) · [Öppna V10 Tajt](../tajt/Toalettkon-v10-tajt-9x16.mp4)

I scenöversikten kan du öppna en scen och välja **Jämför**. Vänster sida visar V10 Tajt, höger sida visar den nya riggen. Använd spelaren till höger för att pausa, spola eller byta hastighet. Stegknapparna visar samma bildruta i båda versionerna.

Den här kopian följer V10 Tajts klippning, textning och ljudspår. Bildspåret är renderat från början till slut i 1080 × 1920 med 24 bilder per sekund.

Emma och Ingrid delar ledgränser, ärmkonturer, viloposer och handformer med [karaktärsstudion](../../../../../characters/studio/README.md). De behåller scenernas egna rörelser och specialgrepp, bland annat runt mobilen, kortet och tygkassen. Mobilposen där båda kan testa att peka är en övning i studion. I filmen tar Ingrid fram sin telefon med skärmen vänd mot sig.

Emma har röd läppfärg, kort stickad tröja, svart kjol och kängor. Märket sitter på den gröna jackan när de går ut. Ingrid har ljust blonda ögonbryn, fräknar, svagt rosa läppar och sneakers från sitt modellblad. Hennes jeansjacka är utan märke.

## Bygg från projektroten

Använd samma Playwright-, Sharp- och FFmpeg-miljö som för V10 med tidslinje och ljudunderlag i `renders/helfilm10/tajt`. Exporten behöver även Python med NumPy och Pillow samt den befintliga V10 Tajt-filmen för att kopiera dess ljudspår.

```sh
export NODE_PATH="$(cat renders/en-blick/node-path)/node_modules"
NYRIGG=1 GPU=1 PAGES=4 node produktion/04/v10/helfilm/render.cjs film
python3 produktion/04/v10/helfilm/nyrigg/export.py
```

Använd `small 284 1567 4042 5140 5205 5278` i stället för `film` för provbilder i `renders/helfilm10/nyrigg`. Exporten kontrollerar bildtider, ljudpaket, båda ljudkanalerna och textade bildrutor. Den skapar också scenbilderna.
