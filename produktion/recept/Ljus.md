# Ljus och papperskorn i Hipstermania

[Spelboken](Hipstermania.html#ljus) · [Receptets bildspråk](README.md#5-behåll-seriens-bildspråk) · [Färgprov 001](../04/v11/tiktok/tempo-001/Ljus-v3/001-Fargprov-v4.png) · [Färgprov 002](../05/helfilm-flow/tempo/002-Fargprov-v8.png) · [Ljusversioner av 003](../06/ljus-003/README.md)

**Börja med kinden och väggen.** Fräknarna ska gå att räkna när vi går nära. Väggen får ha en tydligare pappersyta. Om samma korn går rakt över hårkanten och ut på väggen, kontrollera det sista kornlagret.

![Överst Emma och nederst Ingrid. Från vänster kön på Pustervik, balkongen och Café Publik.](Ljus-001-003.jpg)

## Vad ska kännas igen?

Jämför högerspalten **Polerad** i de båda färgproven. Emma har mörkt plommonfärgat hår, fläckiga bågar och en vinröd tröja. Ingrid har guldblont hår, en ljus slinga och en djupblå jacka. Låt ljuset från rummet synas i kanterna på håret och i plaggets skuggsida. Titta på handen också. I samma ljus ska den höra ihop med kinden.

| Film och provtider för Emma / Ingrid | Vad rummet gör med ljuset | Vad du ska följa genom klippet |
| --- | --- | --- |
| [001 Toalettkön v19](../ljus/001-Toalettkon-v19.mp4) · 0:04 / 0:32,25 | Varmt från vänster i kön. En smal blågrön kant från dörren syns mot håret. | Vid skålen 0:15,50 syns bådas händer. Behåll väven i plaggen och den varma hudtonen även när dörrljuset blir starkare. |
| [002 · Balkongen v14](../ljus/002-Balkongen.mp4) · 0:05 / 0:11 | Kökslampan ligger bakom dem. Gården drar åt blått. Knuten är ljusare och jämnare än i kön. | Jämför tvåbilden vid 0:01 med luftcitaten vid 0:50. Kontrollera fräknar, ärmslut och fingrar mot gården. |
| [003 · Lista v10 med nytt ljus](../06/ljus-003/v10/003-Lista.mp4) · 0:08 / 0:11 | Pendlarna värmer väggen och bordet. Fönstret får behålla sitt kalla kvällsljus. | Jämför tvåbilden vid 0:04 med mobilen vid 0:16. Kontrollera sedan halsen när Emma pekar vid 1:53 och lutar sig mot Ingrid vid 2:24. |

Tiderna gäller filmerna i tabellen. De 14 inbäddade tajmingsexemplen i spelboken följer äldre klippningar.

## Käken ska kasta en liten skugga

[Jämför käken i 001, 002 och 003 i normal fart och halvfart](../ljus/Kakkontroll-001-003.mp4). Se att det bara finns en skuggkant när Emma vänder sig i kön. På balkongen ska den följa hela lutningen, även när ljuset ändras. På Publik ska halsen vara ljus närmast kragen.

**Automatisk spårning i alla nya filmer.** Med `polished` är `emmaNeckShadow.enabled` påslagen och `tracking` satt till `auto` i [figurinställningen](../character-look.json). Använd samma ljus på provrutor, omslag, helfilm, textfri film och utdrag. Behåll skuggan när du klipper om färdiga rutor.

Anropa [shade_emma_neck(image)](../characterlook.py) en gång på Emmas BGR-lager när glasögonen är på plats, före rekvisita och beskärning. [Spårningen](../emmajaw.py) använder glasögonen för att hitta ansiktet, mäter käkkanten och anpassar skuggans läge, bredd, lutning och styrka. Vid osäker träff får bilden vara orörd. Granska profil, snabba vändningar och övertäckta ansikten i den färdiga filmen.

[Se kod och kommandot för en oskuggad MP4](../ljus/README.md#automatisk-spårning). Färgstyrkan kommer från `attenuationRGB`. Vid full täckning dämpas rött med 16 %, grönt med 33 % och blått med 26 %. Bevara pappret i skuggan.

[Se alla ljusversioner och utdrag](../ljus/README.md). Jämför samma bild före och efter på varje rad. När Emma vrider sig i kön syns en målad skugga. På balkongen ska paketet framför halsen behålla sin röda kant. På Publik ligger skuggan kvar när Emma pekar.

![Emmas hals före och efter i kön, på balkongen och på Publik](Hals-001-003.jpg)

![Samma ruta med oförändrat ljus i rummet. Till vänster den tidigare halsen, till höger en varm skugga strax under käken.](Emma-halsskugga.png)

På Publik syntes Ingrids käke tydligt medan Emmas haka flöt ihop med halsen när hon satt upprätt. Till höger följer en kort, varm skugga käken. Den är mörkast vid hakan och tonar ut på väg mot kragen. Spara hudens ljusa färg på den nedre delen av halsen.

Fäst skuggan i huvudets rörelse och begränsa den till den synliga halsen. Håll hår, fingrar och krage utanför. När Emma vilar i handen finns redan en skugga under handflatan. I lutningen mot Ingrid tar den målade skuggan över. Kontrollera övergången i halvfart så att halsen varken blinkar till eller får två mörka band. Jämförelsen visar 1:49,50 i klippning 9, motsvarande 2:02,50 i klippning 10.

## Samma skugga i en tvåbild

![Gatubilden utanför Pustervik. Till vänster Emmas mjuka toning bredvid Ingrids band, till höger samma band på båda.](Hakskugga-tvabild.jpg)

Ingrids hakskugga är målad i hennes tagningar: ett skarpt, platt band under käken, lika högt över hela halsen. Emmas automatiska skugga är en mjuk toning. Var för sig fungerar båda. När de står nära varandra i samma bild ser det ut som två olika lampor. Ge då Emma samma band som Ingrid har. Se [001 Tempo 21 vid 3:21](../001-TikTok-Tempo-v21-polerad.mp4).

| Vad | Värde |
| --- | --- |
| Form | Ett band direkt under käklinjen, från hårkant till hårkant. Överkanten följer käken, underkanten är samma kurva flyttad nedåt. |
| Höjd | 8,5 ansiktsenheter. Det blir 23 till 25 pixlar i gatubilden, där ansiktet ritas i skala 2,7 till 2,95. |
| Kant | Skarp, en pixel mjuk. Ingen toning nedåt. |
| Ton | `#C9684E`, platt. Ingrids band är `#CD6C54`. Samma kontrast mot Emmas mörkare hals ger `#C56348`. Välj tonen mitt emellan. |
| Fyllning | Ta det mörkaste av bilden och tonen i varje pixel. Då ligger den ritade käklinjen kvar ovanpå. |

**Hitta käken i bilden.** Riggen vet var Emmas ansikte ritas i varje ruta. Sök 50 till 72 enheter under den punkten. Käklinjen är raden där det gröna faller med minst 12 nivåer mellan två hudytor. Lägg en andragradskurva genom punkterna. Där linjen tar slut men kinden går över i halsen fortsätter bandet rakt, tills håret tar vid.

**Håll kanten stilla.** Låt tre rutor åt varje håll dela på mätningen medan huvudet är stilla. När Emma vrider sig mot kameran avviker rutans egen linje med mer än 0,4 enheter. Lita då på den rutan ensam, så att bandet sitter kvar på käken genom vridningen.

**Kontrollera.** Spela vridningen vid 3:23,3 i halvfart. Bandet ska sitta mot käklinjen i varje ruta och sluta vid håret på båda sidor. Jämför sedan Emmas och Ingrids band i en stillbild. De ska ha samma höjd, samma skärpa och nästan samma färg.

Bandet ritas på den färdiga rutan, före kodningen. Ljussteget lägger ingen andra skugga ovanpå: den automatiska spårningen hoppar över hud som redan har en målad skugga. I gatubilden skiljer det under en nivå mellan bandet och huden bredvid. Koden finns i [Tempo-v21/bygg.py](../04/v11/tiktok/tempo-001/Tempo-v21/bygg.py), i `jaw`, `curves` och `shade`.

## Lägg lagren i rätt ordning

1. **Välj ljuskälla.** Skriv varifrån ljuset faller och vilken färg skuggan har. Lås ljus och kamera i en stilla reaktion. Jämför en tvåbild, ett ansikte och en hand i samma ljus.
2. **Läs [figurinställningen](../character-look.json).** Använd `polished` redan för skisser, omslag och provrutor. Spara förlagan. Dämpa små ljusa prickar inne i färgfälten på en kopia. Skydda bläck, sömmar och fräknar. Justera hud, hår och plagg var för sig.
3. **Följ silhuetten.** Använd figurernas faktiska täckning i samma koordinater som bilden. Ta med fingrar och lösa hårslingor. Där två figurer överlappar ska täckningen aldrig bli större än ett. Låt hålen mellan fingrarna vara öppna.
4. **Lägg på rummets korn en gång.** Multiplicera det med `1 − figurernas täckning`. Låt färgbalansen och ljusfallet vara kvar även innanför masken. Beskär bild och mask tillsammans. Lägg texten sist. Se [002 i JavaScript](../05/helfilm-flow/tempo/figurton.js) och [003 i Python](../06/review-v10/kod/film.py).
5. **Kontrollera exporten.** Se först i mobilstorlek och normal fart. Jämför sedan samma utsnitt i full upplösning före och efter ett klipp. Leta efter korn som kryper, en ljus rand i håret, ett färghopp vid glasögonen eller en hand som byter ton. Vid en ren ljusändring ska alla bildtider, ljudströmmen och SRT vara oförändrade.

## Vad ändrades i 003?

![Före till vänster och polerad till höger. Jämför Emmas hår och Ingrids knut med väggen.](Ljus-003-fore-efter.jpg)

I 003 dämpades kornet när figurerna frilades. Sedan lade slutsteget på lika mycket korn över figurerna som på väggen. Det blev extra tydligt när bilden beskars för närbild. Nu får väggen behålla strukturen. Kinderna blir lugnare, håret får tillbaka sin färg och jackan blir djupare blå. [Se mätpunkterna och bygg om jämförelsen](../06/ljus-003/README.md).
