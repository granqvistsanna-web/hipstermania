# Toalettkön och Sejdeln · Finish

[Spela filmen](Toalettkon-Finish-9x16.mp4) · [Jämför tio scener](Before-After.mp4) · [Svensk text](Toalettkon-Finish.srt)

Filmen är 3 min 44,04 s, med 5 377 bildrutor i 1080 × 1920 vid 24 bilder/s. Jämförelsen visar [Nyrigg](../nyrigg/README.md) till vänster och den färdiga versionen till höger. Bara den nya mixen hörs.

## Bild och skådespeleri

Kontrasten mellan Emmas röda tröja och Ingrids jeansjacka fungerar även i de vidaste bilderna. Det var därför viktigare att styra blicken med ljus och timing än att ändra deras färger. Scenljuset rör sig svagt på kaklet. Smala reflexer följer burkarnas vinkel. I de tysta svaren kommer blicken före hakan.

| Tid | Iakttagelse och ändring |
| --- | --- |
| 00:10 | Texten om ölpriset hoppade mellan tre utsnitt. Raden ligger nu still medan bilden går närmare kassen. |
| 00:37–00:40 | Emma går från vilopose till gest. Handleden följer med ärmen och fingrarna sluts i flera steg. |
| 00:57–01:01 | Ingrid tittar undan när Emma säger ”min bästa kompis”. Ett bortklippt stycke fick burken att hoppa till munnen. Lyftet ryms nu i repliken. |
| 01:13 | Tummen lämnar skärmen tidigare. Ett kort tryck hörs när den blå markeringen försvinner. |
| 02:03–02:06 | Närbilden av Emma var bara fem rutor. Nu får hon 27 rutor innan vi ser båda. Handen kommer upp först när oron tar över. |
| 02:35 | Kortet stannar mot dörrspringan medan Ingrid vinklar det. Springan syns även när hon drar tillbaka kortet. |
| 02:46–02:51 | Ingrid nickar först. Emma svarar tre rutor senare. Kameran ger plats åt båda skorna och burkarna pendlar till när de tvärstannar. |
| 03:04 | Vaktens blick leder till 16 rutor med burkarna före frågan. Kragen skymmer nu även den gamla hakan som fanns kvar på modellbladet. |
| 03:32 | Vaktens reaktion ersätter 20 svarta rutor. Sorlet fortsätter fram till gatan. Dörren går igen på ruta 5 134. |
| 03:39 | Det hårda klippet till Sejdeln ligger kvar på ruta 5 255. Den andra, abrupta inzoomningen har blivit en mjuk åkning som stannar före skämtet i fönstret. |

Finish bygger på [Samregi](../samregi/README.md) och tidslinjen i [V10 Tajt](../tajt/README.md). De tidigare tagningarna, inklusive de provisoriska ”Vems är dom?” och ”Mina”, är kvar. Inga nya röster har lagts till.

## Ljud

Källan är stereomixen från V10 Tajt. Fotsteg, burkar och dörr är nya ljudeffekter från Sound. Mobiltrycket är ett kort bearbetat anslag. Rumsljudet kommer från projektets korridorinspelning. Mixen behåller den befintliga musiken. Den kodade mixen mäter −16,6 LUFS integrerat med −1,9 dBTP i topp.

## Bygg och granska

Utgå från projektroten med samma miljö och renderingsunderlag som V10 Tajt. Jämförelsefilmen använder också den lokala Nyrigg-filmen och Avenir Next i macOS.

```sh
d=produktion/04/v10/helfilm
export NODE_PATH="$(cat renders/en-blick/node-path)/node_modules"
node "$d/finish/kontroll.cjs" > /dev/null
python3 -B "$d/finish/mix.py"
FINISH10=1 GPU=1 PAGES=3 node "$d/render.cjs" film
python3 -B "$d/finish/export.py"
python3 -B "$d/finish/compare.py"
```

Arbetsmappen är `renders/finish10`. Exporten kontrollerar alla bildtider, båda ljudkanalerna per klipp, placeringen av varje text och vilka rutor som är svarta. Där finns även översikter från den kodade filmen i `qa-*.jpg`. `motion.py` markerar ovanligt snabba rörelser inom en tagning för granskning i bild. Ett klipp på en ljudeffekt kan vara avsiktligt.

För en ny granskning kan du byta `film` mot exempelvis `small 1440 1441 1445 2976 2997 2998 4087 4445 5115 5281`. För delrendering efter en ändring, ange berörda intervall i `finish/retake.py`, kör den och använd `finish/export.py --retake`. Omtagen börjar och slutar vid videons nyckelbilder. Bildrutor utanför omtag kopieras utan omkodning.
