# 4B · Replikprovet om bilen

Öppna [spelaren](index.html) lokalt. Välj **Bara bakgrunden**, slå på Emma och Ingrid en i taget och växla **Visa originalposer**. Under **Prova en pose** kan du styra blick, blinkning, huvudvinkel och mun. Reglagen är tillfälliga. Välj **Återställ** för ordinarie tagning.

## Så är scenen byggd

1. **Miljön.** Samma [köbild](../../backgrounds/04-ko.png) ligger still i sju sekunder. Närbilden av Emma använder ett snävare utsnitt av hela scenen. [Dörrbilden](../../backgrounds/04-dorr.png) är en separat vinkel för 4C. Handtaget och låset är fasta i båda.
2. **Två transparenta teckningar.** [Emma](../../characters/emma/cels/04b.png) och [Ingrid](../../characters/ingrid/cels/04b.png) har egna tryckta ytor. Behåll färgskiftningar i håret, ränder i stickningen och ljust slitage på jeansen. Källorna är karaktärsbladen och [scenreferensen](../../referenser/04-vakten.png).
3. **Rörelser.** I rig.js följer huvud, blick, ögonlock och mun varandra. Huvudet vrids kring halsen. Ansiktet använder hud från samma teckning bakom de rörliga detaljerna. Enheten är bildpunkter i en teckning på 1122 × 1402. Emmas vridpunkt är (531, 549), Ingrids (555, 651). Håll lutningen inom ±6°. Poserna visar trekvart. Vid byte av sida krävs en ny teckning så att pinen och örhängena sitter rätt.
4. **Spel.** I take.js väljer pose(f) hur de spelar på bildruta f. Vid ruta 67 går vi närmare Emma och vid ruta 131 ser vi båda igen. De tre inspelade replikerna börjar vid bild 10, 70 och 139.
5. **Händer.** I arm.js har armbåge, handled, hand och burk egna lager. Handleden kompenserar när armbågen lyfts så att burken håller balansen.

För ny film behövs Node, Playwright med Chromium och FFmpeg. Kör `node scenes/4b/render.cjs produktion/04/ny-tagning.mp4` från projektroten. Detta är ett fristående prov med 168 bilder vid 24 bilder/s. I [hela filmen](../../produktion/04/Plan.md) tillkommer den rörliga publiken, kön och scenljuset.
