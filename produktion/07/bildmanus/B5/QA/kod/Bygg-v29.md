# Kostymbyxorna, bildversion 29

Kör kommandona från QA i projektets ordinarie miljö. Kontrollera alltid en befintlig leverans först. [Bildlistan](../prov/v29/val.json) och [monteringsfilen](../prov/v29/montage.txt) anger varje använd fil. [Byggbeskrivningen för v26](Bygg-v26.md) beskriver ursprunget till klipp 00–12. De är oförändrade.

## Lovisas kläder

| Del | Källa |
|---|---|
| Figurläge, fräknar, flätor och blick | [Reglage](../prov/Lovisa-v07/Reglage.json) och [ansiktsdelar](../prov/Lovisa-v05/Delar/Manus.json). Första posen och minspelsvärdena är identiska med v06. |
| Leopardtryck och flanell | [Rosetter](leopard-v26.cjs), [plagg](parkas-v27.cjs) och [tyglager](../prov/Lovisa-v07/Tyg/Jacka.png). Alla färger är matta. Mönstret får samma läge varje gång. |
| Manschett, hand, ficka | [Montering](figur_lovisa_v28.py). Uppviket använder tagningens egen mask. Fickans övre kant läggs framför handen. |
| Ärmar | [Spårning av ärmkanter](tyg_v26.py) och [mätning](../prov/Lovisa-v07/Armar.npz). Funktionen sleeve_fit använder fastare partier vid överarm och armbåge. Första posen är oförändrad. |
| Kängor | [Vristmätning](vrist_v27.py) och [passning i 86 poser](../prov/Lovisa-v07/Vrist.npz). Bara färg och söm följer vristen. Tagningens egen fot bestämmer läget. |
| Klipp 13 och 14 | [Rollbytet](rollbyte_v29.py) läser ovanstående material och använder E under lutningen. Sista steget i bytet till Lovisa är färdigt i ruta 3020. Från 3098 är kropp och ljus låsta. Rollerna byts tillbaka i 3302–3307. |

Figurlagren läser den gemensamma inställningen polished. Emmas halsskugga finns i de källager som används i rollen. Den läggs på en gång. [Granskningsprotokollet](../kontroll/klader-v29.json) anger källornas kontrollsummor samt vilka bilder och versioner som granskades.

## Kontrollera befintlig leverans

```sh
PYTHONPATH=kod python3 -B -c "from godkann_v21 import check; check('v29')"
python3 -B kod/bevis_v29.py
shasum -a 256 -c kontroll/leverans-v29.sha256
```

Den första kontrollen monterar om samma avsnitt i en tillfällig fil. Den tar bort sin verifierade arbetskopia efter jämförelsen. [Körprovet](korprov_v29.py) kontrollerar texten, ändrade rutor, [örhängena](guldkontroll_v25.py), [ärmfästena](armprov_v28.py), [handleder och vrister](kanter_v28.py) samt [den låsta närbilden](stilla_v25.py). [Bildkontrollen](kontroll_v21.py) läser alla rutor i full upplösning.

## Vid en ny version

Välj ett nytt versionsnamn för figur, film, prov och kontroller. Teckna först tyglagren. Montera dem på den befintliga posen och granska figuren på genomskinlig bakgrund. Kontrollera sedan gest, återgång och kängor i exporten. Figurens två storlekar i [klädprovet](../prov/Lovisa-v07/Lovisa-klader.png) läses ur samma PNG med [den här mallen](kladprov-v27.cjs).

[Monteringen](montage_v21.py) återanvänder klippen i v26 med nya 13 och 14. [Jämförelsen](jamfor_v29.py) läser samma källrutor ur båda monterade filmerna och använder samma utsnitt i kolumnerna. Förstoringen följer fickorna i första delen och står stilla i andra. [Visningen](visa-v1.cjs) kör båda versionerna i 360 × 640 med text, i ordningen A B B A och därefter A B i halvfart. [Omspelningen](omspelning_v26.py) läser 666 rutor runt svartslutet och början.

[Leveransskriptet](leverera_v29.py) kopierar den tysta MP4-filen, SRT och jämförelsen. Den separata ljudfilmen innehåller bildpaketen från den tysta v29 och AAC-paketen från [det tidigare effektprovet](../Ljud-v01/Effektskiss-v01.md). Båda spåren behåller sina tidsstämplar. Endast det korta utdraget får in- och uttoning i ändarna. [Replikunderlaget](manusunderlag_v28.py) använder manus 13 med de två beställda strykningarna. [Slutvisningen](slutvisning_v29.py) läser den tysta leveransfilen direkt.

