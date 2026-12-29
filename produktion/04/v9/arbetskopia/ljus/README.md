# Toalettkön · Kortgreppet

[Senaste filmen med det nya greppet](Toalettkon-04-grepp.mp4) · [Jämför greppet i rörelse](Grepp-fore-efter.mp4)

Ingrid håller nu kortet med tummen på framsidan och fingrarna bakom. Armbågen leder fram till handleden när kortet böjs mot dörren. Jämförelsen visar överlämningen i halvfart och närbilderna i en tredjedels hastighet.

## Tidigare version med ljus och beslag

[Hela filmen](Toalettkon-04-ljus.mp4) · [Jämförelse i rörelse](Fore-efter.mp4) · [Tre bildpar](Fore-efter.jpg) · [Arbetskopian](../Toalettkon-04.mp4)

I jämförelsen syns arbetskopian till vänster och den nya versionen till höger. Närbilderna på låset och ICA-kortet visas i halvfart. Jämförelsen är ljudlös.

## I filmen

- 00:36 · Emma och Ingrid i sidoljus från konsertlokalen.
- 01:14 · Mobilskärmen lyser upp Ingrids ansikte.
- 01:49 · Det mittersta båsets lås slår om till grönt. Båset till höger är fortfarande låst.
- 01:58 · Närbild på långskylten med trycke, indikator och nödöppning.
- 03:05 och 03:18 · Dörren ger efter för kortet. Beslaget följer dörrbladet.

## Rendera om

Kör från projektroten med arbetskopians 5 926 rutor i `renders/tagning/hela.json` och dess färdiga MP4 i mappen ovanför. Ljuset väljs med `LJUS=1`. Utan flaggan använder renderaren arbetskopians vanliga lager.

```sh
export NODE_PATH="$(cat renders/en-blick/node-path)/node_modules"
d=produktion/04/v9/arbetskopia
GREPP=0 LJUS=1 GPU=1 PAGES=4 node "$d/render.cjs" film 0 2633
GREPP=0 LJUS=1 GPU=1 PAGES=3 node "$d/render.cjs" film 2633 5926
python3 "$d/ljus/export.py"
# Med ljusfilmen på plats räcker det att rendera om kortscenen.
LJUS=1 GPU=1 PAGES=3 node "$d/render.cjs" film 4264 5178
python3 "$d/ljus/export.py" grepp
```

Exporten kontrollerar bildstorlek, bildfrekvens och antal rutor. Den jämför även innehåll och tidsstämplar för ljud och svensk text med arbetskopian.
