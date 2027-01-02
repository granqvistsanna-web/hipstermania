# Kostymbyxorna 004 / B5 / Fyra Flow-referenser

[Granska start, slut och bildmanus](Granska.html) | [Översikt](Oversikt.jpg) | [Tagningsplan](../Planera-Flow.md) | [Texttider](../Kostymbyxorna-B5.srt)

**Genererade efter godkännande.** [Granska tagningarna](Tagningar.html) | [Faktiskt urval och avvikelser](Tagningar.md)

**Sex vilorörelser**  [Jämför](montage/Jamfor.html) | [Scenprov](montage/Sex-vilororelser.mp4) | [Tyst arbetskopia](montage/Kostymbyxorna-B5-Flow.mp4) | [Tider och greenscreen](montage/README.md)

## Godkänt underlag före generering
 Åtta stillbilder i 1080 × 1920. Fyra separata tagningar. Endast PNG-filerna i start och slut är bildreferenser till Flow. Lås kamera, skala och ljus. Grönt är RGB 0, 255, 0. Ingen ljudgenerering.

| Tagning | Bild | Tid i B5 | Rutor i B5 | Antal | Referenser | Engelska |
|---|---|---|---|---|---|---|
| A  Vasaplatsen | [00](../rutor/00.jpg) | 00:00,000–00:02,500 | 0–60 | 60 | [Start](start/A.png) / [Slut](slut/A.png) | [Prompt A](prompter/A.txt) |
| B  Emma andas ut | [01](../rutor/01.jpg) | 00:06,500–00:08,250 | 156–198 | 42 | [Start](start/B.png) / [Slut](slut/B.png) | [Prompt B](prompter/B.txt) |
| C  Ingrids bloss | [03](../rutor/03.jpg) | 00:20,667–00:21,583 | 496–518 | 22 | [Start](start/C.png) / [Slut](slut/C.png) | [Prompt C](prompter/C.txt) |
| D  Ingrid skiftar tyngd | [05](../rutor/05.jpg) | 00:40,625–00:43,125 | 975–1035 | 60 | [Start](start/D.png) / [Slut](slut/D.png) | [Prompt D](prompter/D.txt) |

24 bilder/s från ruta 0. Utpunkten ingår aldrig. Totalt 184 användbara rutor. Förslag till fyra sekunders källtagningar med 96 rutor, minst åtta extra rutor i vila på båda sidor. Välj trim efter den faktiska rörelsen och behåll normal hastighet.

| Tagning | Välj i källan | Rörelse i källan | Rörelse i B5 | Hållning |
|---|---|---|---|---|
| A | 12–72 | 30–46 | 18–34 | Nosen upp 4° åt höger. Lyssna till klippet på ”Du”. |
| B | 12–54 | 18–48 | 162–192 | Axlarna sjunker cirka 6 px i referensen under ”Ja. Vad ska du göra?”. |
| C | 12–34 | 15–32 | 499–516 | Tre rutor vid munnen, sjutton utåt, två i vila. Frys före frågan vid 518. |
| D | 12–72 | 21–63 | 984–1026 | Höften cirka 10 px åt bildhöger medan Emma talar. Håll genom bild 06. |

## Kontinuitet

Börja efter godkännande med C. Slutbild C och startbild D är samma PNG. Matcha sista användbara rutan från C innan D körs. Jämför först med [002](../../../../ljus/002-Balkongen.mp4) vid 00:48,500–00:51,250. Använd Ingrids handled i vilan före och efter luftcitaten. Håll fingrarna tätt ihop i B5. Vid 00:15,250–00:16,250 i [001](../../../../ljus/001-Toalettkon-v19.mp4) bär ögonkontakten skålen medan händerna möts och går isär. Låt också här handen avsluta rörelsen och blicken ta över. Fortsätt med B och A.

I A ligger hela exteriören kvar i B5. Bara hunden behöver röra sig. Återför originalets öga och huvudteckning i samma vinkel. Följ halsbandet med kopplet i resenar.js. Kvinnan, Emma, Ingrid och kameran är stilla. Behåll regn och varma reflexer. Ingen vagn här.

I B–D följer utsnitten B5:s stående förlagor till låren. Gör ingen utzoomning för att visa fötter. Behåll Emma till vänster och Ingrid till höger. För in figurerna med befintliga setup och cameras i bygg.py. Ingen andra förstoring av Ingrid. Behåll originalens tygpåsar och remmar på egna lager. Låt remmen följa axeln och armen gå framför. De dolda ytorna under påsarna är provytor från samma plagg. Använd originalets synliga tyg och kontur vid passning.

## Passning i referensbilderna

Alla lägen är ungefärliga pixlar från övre vänstra hörnet före kamerabeskärning. Följ kontakten bildruta för bildruta i de framtida tagningarna. Lägg cigaretten bakom de främre fingrarna och kontrollera att filtret möter munriggen i C.

| Tagning | Grepp eller pivot | Extra lager |
|---|---|---|
| A | Hals 638, 881 | [Öga](lager/A-oga.png) / [Original](../prov/Resenar.png) |
| B | Emmas högra hand 189, 558 | [Svart påse](lager/B-pase.png) |
| C | Ingrids vänstra hand 403, 586 till 803, 600 | [Ljus påse vid bloss](lager/C-pase.png) |
| D | Samma grepp 803, 600 | [Ljus påse i vila](lager/D-pase.png) |

Använd B5:s originalriggar för blick, bryn, blinkning, glasögon, fräknar och mun. Emmas halsskugga ingår redan i B. B5:s actor använder glasögonen för automatisk käkspårning och för över skuggan till det tomma ansiktslagret. Undvik dubbel skugga. Gör ny spårning endast på oskuggat underlag. Behåll polished, samla figurernas alfa inklusive händerna före beskärning och undanta den från miljökornet. Lägg glöd, rök, aska, koppel, väder, spårvagn och text i kod.

Inga upprepningar. Lös askningen i 11, fimpningen i 13 och positionsbytet i 14 med befintliga poser, rekvisita och klipp. Lås båda kropparna i 15–16 från 02:09,083. Bevara manus 13, alla 40 repliker, 17 tysta rutor efter ”Det funkar”, nedblicken och klippet till svart vid 02:24,333.

## Bygg om stillbilder

Kör från den här mappen i projektmiljön. Kommandona läser B5:s befintliga lager och skapar bara bildreferenser och granskningsmaterial lokalt.

```sh
sh kod/lager.sh
node kod/poser.cjs
node kod/granska.cjs
```
