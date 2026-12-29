# Lagerstudio

[Öppna provet](Lagerstudio.html) · [Se åtta sekunder med ljud](../../../renders/lager/Lagerprov.mp4) · [Emmas modellblad](../../../characters/emma/sheets/01-Modell.png)

Välj Emma och Ingrid tillsammans, någon av dem i närbild eller Kepsen. Spela klippet eller dra i en hand för att böja armen. Välj **Visa leder** och växla mellan **Lager + mesh** och **Bara lager** på samma ruta. **Visa delarna** visar de fem grupperna för vald figur. Kepsen kan också jämföras med det tidigare nätet över hela bilden.

I **Lager + mesh** följer tyget både överarmen och underarmen nära armbågen. Ärmen följer axeln och handleden vid de andra ändarna. Ansiktet och greppet är stela. Hand och föremål följer samma handled. Dragläget har begränsad räckvidd för den tecknade vinkeln. Uppspelning släpper handen. Reglagen för huvud och handled gäller vald figur.

Emma och Ingrid utgår från de transparenta 4B-bilderna. De äldre burkarna med röd rand hör till dessa bilder. Kepsens pose kommer från hennes modellblad. Maskerna klipper ut delarna i minnet. Dolda tygpartier fylls med närliggande material från samma bild. Vid extrema lägen kan tygskarvar synas.

Detta är ett separat prov med ljud från manus 5, rutorna 677–824 och 3614–3656. Helfilmen är oförändrad. De två scenerna visas efter varandra i exporten.

## Bygg och kontrollera

Kör från projektroten med Node, Playwright, Chromium och FFmpeg. HTML-filen innehåller bilder, riggar och ljud. Videofilen ligger i projektets lokala renderingsmapp.

```sh
export NODE_PATH="$PWD/renders/4a-review/node_modules"
node produktion/04/lager/bygg.cjs
node produktion/04/lager/prov.cjs --film
node produktion/04/lager/test.cjs
```

Utan `--film` sparas bara kontrollbilder. Exporten kontrollerar att ledpunkterna sammanfaller och att trianglarna behåller sin orientering i varje bildruta.
