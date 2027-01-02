# Ansiktsminne för Emma och Ingrid

[Emmas karaktärsblad](emma/sheets/Emma.pdf) och [Ingrids karaktärsblad](ingrid/sheets/Ingrid.pdf) visar modellen i jämnt ljus och utsnitt ur [001 Tempo v3](../produktion/001-TikTok-Tempo-v3.mp4) och [002 Tempo v8](../produktion/002-TikTok-Tempo-v8.mp4). Tidskoden anger minuter, sekunder och bildruta vid 24 bilder/s. Skålen syns på bådas uttrycksblad vid 00:17.08.

Modellbladen har egna skalor. Jämför ögonhöjd och axlar i samma filmruta när de står bredvid varandra. Äldre riggar hämtar sina fasta utsnitt från respektive `sheets/rigg/01-Modell.png`.

För färg och yta, jämför högerspalten i färgproven för [001](../produktion/04/v11/tiktok/tempo-001/Ljus-v3/001-Fargprov-v4.png) och [002](../produktion/05/helfilm-flow/tempo/002-Fargprov-v8.png). [Ljusprovet för 001–003](../produktion/recept/Ljus.md) visar samma personer under tre ljuskällor. Granska kinden både innanför och utanför Emmas bågar. Följ Ingrids fräknar, hårslinga och örhänge när hon blinkar. Håll kornet stilla och låt ansiktsriggen dela huvudets ljus. [Dela kort](../produktion/002-TikTok-Dela-kort.mp4) visar tajming och blickar. Se [jämförelsen i 001](../produktion/04/v11/tiktok/tempo-001/Ljus-001-002.jpg). Måtten nedan är lokala i just 001-riggen. För över proportionerna om koordinatsystemet ändras.

**Emmas hals.** Den varma skuggan [följer käken automatiskt](../produktion/ljus/README.md#automatisk-spårning) från första bildprov till färdig film. Lägg på glasögonen innan renderaren söker efter käken. [Figurinställningen](../produktion/character-look.json) styr färg och styrka. [Jämför samma pose före och efter](../produktion/recept/Emma-halsskugga.png). I en upprätt pose ger en kort, varm skugga under käken hakan en tydlig kant. Fäst den i käken, begränsa den till synlig halshud och släpp fram ljuset ovanför kragen. Tona bort den när en målad skugga tar över vid handen eller axeln. Se [alla tre ljusproven](../produktion/recept/Hals-001-003.jpg), [spårningen i 001 och 002](../produktion/ljus/README.md) och [skuggan i 003](../produktion/06/ljus-003/figurton.py).

## Leenden

Emma och Ingrid ler utan synliga tänder. Vid skålen i 001 Tempo v3 möts läpparna och mungiporna lyfts. När de ler under en replik följer munnen ljudet utan att visa tänder.

## Ingrid

Utgå från [Balkongens ansikte och tre referensbilder](ingrid/balkongen/README.md) i nya avsnitt. Använd [samma rigg och munformer](ingrid/balkongen/ansikte.json). Använd [version B i högerspalten](../produktion/06/flow/lista-v9/Tempo/Balkongen/Ingrid.jpg) som förlaga för de smalare kinderna och den något längre hakan. Jämför i samma huvudvinkel och skala. Värdena för 001 nedan gäller dess äldre koordinatsystem.

* Smalt ansikte, ljust hår i hög knut, lång lös hårslinga, små ringar och diskreta fräknar. Behåll fräknarna och en tydlig ytterkant när du dämpar papperskornet. Håret följer huvudet från nacken.
* Ögonen sitter något högre och längre isär än i första Flow-montaget. I [ingrid.js](../produktion/04/v11/tiktok/tempo-001/Regi/tempo/ingrid.js) ligger ögongruppen vid (2,6 / −4,3) med skalorna 1,116 och 1,104. Centrum i sidled är −21 och +21,6. Närmaste ögat är lite bredare. Flytta ögonlock och ljusa bryn tillsammans med ögonen. Låt näsa och mun behålla sitt läge.
* Mörka, tunna övre lock och varm ögonvita. Pupillerna klipps av locken. Spegelvänd blickriktningen lokalt när profilen vänds. Behåll den kantiga B+-näsan, dämpat rosa läppar och den lilla fördröjningen i tungspetsen vid ”blä”.
* Börja svaret med blicken. Låt ett ögonlock eller ett snett bryn bära den torra reaktionen.

## Emma

* Mörk, rundad page med kort kantig lugg, röda kinder och stora runda bruna glasögon. Håll konturen ren mot grönt och låt hår och bågar följa samma huvudrörelse.
* I 001 Tempo v2 ritar [spectacles.py](../produktion/04/v11/tiktok/tempo-001/Regi/spectacles.py) sköldpaddsmönstret från [det äldre modellbladet](emma/sheets/rigg/01-Modell.png) med centrum ±28,85, radie 25,5 och linjebredd 5,9. [film.py](../produktion/04/v11/tiktok/tempo-001/Regi/film.py) placerar ögonen i samma koordinater. Behåll den korta bryggan, smala ögonlock innanför glasen, små pupiller, fräknar och den lilla vinklade näsan. Låt munnen röra sig under bågarna medan glasen sitter still.
* I kön står Emma till vänster. När Ingrid riktar sig mot dörren tittar Emma förbi hennes axel bakifrån. På Sejdeln får de mötas med blicken över glasen.
