# Kostymbyxorna, bildversion 26

Kör från QA i projektets ordinarie miljö. Baskopian och den äldre leveransen är läskällor. [Byggbeskrivningen för v19](Bygg-v19.md) beskriver grundklippningen. [Bildlistan i v26](../prov/v26/val.json) och [monteringsfilen](../prov/v26/montage.txt) anger varje använd fil. Arbetsfilerna för v26 har egna utdata.

## Vad som ingår

| Del i monteringen | Källversion | Innehåll |
|---|---|---|
| 00 | v17 | Vasaplatsen, hunden och regnet. |
| 01–03 | v20 | Ingrids örhängen från Balkongen, handens tagning C2 och cigaretten. |
| 04 | v12 | Bordet och laddaren. |
| 05–08 | v20 | Powerpointen, Instagram och den strukna repliken, med guldringarna från 002. |
| 09 | v24 | Sociologistudentens 44 rutor och återgången till Emma. |
| 10 | v20 | Tillbaka i kuren. |
| 11 | v16 | Vagnens infart. |
| 12 | v20 | Vagnsljuset följer med in i kuren. |
| 13–14 | v26 | Tagning E, bytet till leopardparkasen, rollspelet, återgång till Ingrid och svart. |

Rutorna räknas från noll. Det första bildnumret i varje intervall ingår. Slutgränsen anger första rutan utanför. [SRT och replikunderlag](../Leverans-v26/Underlag/Bildmanus-004-v26.md) följer de två önskade strykningarna. Koden i [manus_v21.py](manus_v21.py) väljer rätt undertext. [kontroll_v21.py](kontroll_v21.py) läser bilden, mäter de inbrända bokstäverna och jämför mot tidsplanen.

## Figurer

[Ärmmätningen](tyg_v26.py) läser 86 sammanhängande poser i E. [Tyget](leopard-v26.cjs) och [parkasen](parkas-v26.cjs) har ett eget frö per tygstycke. Värdet 2 är den valda färgställningen. [Monteringen](figur_lovisa_v26.py) läser ytornas egna koordinater, ansiktsdelarna från v05 och den gemensamma inställningen för polished via [film.py](film.py). [Rollbytet](rollbyte_v26.py) gör övergångarna på ruta 3013–3020 och 3302–3307. Ingen ny kroppstagning eller ny hudskugga lades på. Emmas halsskugga ingår i de tidigare belysta lagren.

[Lovisa](../prov/Lovisa-v06/Las-mig.md) har separata kropps- och ansiktsdelar. [Sociologistudentens förlaga](../prov/Studenten-ny-v01/Underlag.md) kopplas ihop med [ansiktet](studenten-v04.cjs) i [minnesbilden](meditation_v24.py). [Ansiktslagret i ProRes](../prov/Karaktar-v03/Ansiktslager-24fps.mov) kan läggas över den [tomma figuren](../prov/Studenten-ny-v01/Sociologistudenten-utan-ansikte.png) på en gemensam yta i 24 bilder per sekund. [Förhandsvisning med alfa](../prov/Karaktar-v03/Studenten-loop.png) har samma bildantal. [Kontroll av de 84 rutorna](../kontroll/student-alfa-v24.csv).

## Kontrollera befintlig leverans

Följande läser leveransen och jämför papper, ljudpaket, tid, filmens källor och visningsloggar. Ommonteringen skapar en tillfällig kopia som ska bli byte för byte identisk med provfilen. Efter jämförelsen tar skriptet bort sin verifierade arbetskopia.

```sh
PYTHONPATH=kod python3 -B -c "from godkann_v21 import check; check('v26')"
python3 -B kod/bevis_v26.py
shasum -a 256 -c kontroll/leverans-v26.sha256
```

[Exportskriptet](leverera_v26.py) kopierar den tysta MP4-filen, SRT och jämförelsen. Visningsfilen innehåller samma H.264-paket och effektspåret från det tidigare ljudprovet utan omkodning. Sista ljudsampeln före filmens slut är nummer 6 951 999 vid 48 kHz. Manus, bildmanus, repliklista och Lovisas två talfönster skrivs av [manusunderlag_v26.py](manusunderlag_v26.py).

## Pröva ytterligare ändringar

Använd nya utdata för ett nytt plagg eller en ny kandidat. Den sparade varianten är [Tyg-2](../prov/Lovisa-v06/Tyg-2). För fortsatt arbete löper ordningen från figurlagren via [rollbytet](rollbyte_v26.py) till [montering och visning](montage_v21.py). Därefter följer [bildkontrollen](kontroll_v21.py), [ärmkontrollen](armprov_v26.py), [guldringarna](guldkontroll_v25.py), [posekontrollen](stilla_v25.py), [omspelningen](omspelning_v26.py) och [jämförelsen](jamfor_v26.py). Den tysta huvudfilen är källa för varje ny ljudversion.
