# 001 · Toalettkön med Flow-huvuden

**Behåll hela personen från Flow, inklusive huvudform, hår, öron, händer och det personen håller i.** Lämna ansiktsytan tom i källklippet. I Codex lägger du på ögon, bryn, näsa, läppar, munformer och Emmas glasögon. Behåll 001:s befintliga repliker, blickar, pauser, textning och kameraklippning.

## Börja med telefonen

Prova scenen där de tittar på telefonen. Den visar om handgrepp, blick, läppsynk och hårets silhuett fungerar tillsammans. Jämför med [befintliga 001](../../../001.mp4). Använd samma kläder, accessoarer och ljus som i kön. Ta med tygkassen när den ska synas. Byt ut en person åt gången och behåll resten av scenen.

1. Läs [tidsmappningen](time.cjs), [kameran](camera.js) och [slutklippningen](avsnitt.py). De 36 första rutorna är borttagna i publiceringsversionen av 001. En tid i slutfilmen motsvarar därför 36 rutor senare i den längre exporten. Gå sedan via tidsmappningen för att hitta rätt pose och ljudruta. Lägg inte till 36 igen i riggen.
2. Gör en lista med bild, person, in- och utruta, startpose, slutpose, rekvisita och blickmål. Utgå från en gemensam referens per figur. Samma pose ska kunna avsluta en tagning och öppna nästa. Återanvänd samma bildfil för den gemensamma posen.
3. Prova först med befintliga passande tagningar. För nytt material, exportera start och slut utan ansiktsdrag mot jämnt grönt. Håll kamera, skala, fötter, axlar, frisyr och kläder fasta. Ge rörelsen utrymme även för utsträckta fingrar. En ensam figur får stående yta. Vid ett överlämnande kan båda händerna och föremålet rymmas i samma breda tagning.
4. Beställ bara en liten rörelse per tagning. Låt en vilopose gå A → A. För en handling som att ta fram mobilen behövs A → B och sedan en hållbild i B. Använd samma tagning baklänges bara när fysiken tillåter det. För en blick eller replik räcker ofta en enda hållbild och den lokala ansiktsriggen.

### Exempel på Flow-prompt

> Locked camera. Use the supplied first and last frames. Keep the same adult paper-cutout character, original head silhouette, hair, ears, clothes, hands and bag. Keep the entire face completely blank, flat skin-coloured paper in every frame. No eyes, eyebrows, nose, mouth, glasses or lip movement. Only the forearm moves slightly as she brings her phone to chest height. Keep the phone rigid, the screen blank and the fingers wrapped around it. Hold the final pose. No additional actions, camera motion, shadows on the background or added objects. Solid uniform chroma green background. Silent.

## Montering i 001

- Låt [source.cjs](source.cjs) och [adapt.cjs](adapt.cjs) bygga studion som tidigare. Lägg till en separat Flow-gren i [render.cjs](render.cjs) för de valda bilderna. Ladda endast klipp som ingår i aktuell bild. Behåll bakgrund, kö, dörr, ljus, förgrund, kamera och textning. Dölj den gamla kroppen, det gamla huvudet, håret och samma rekvisita när Flow-lagret är aktivt.
- Frilägg den gröna bakgrunden och rensa färgspill. Kontrollera fingrar, hårspetsar och mellanrum över både mörk och ljus fond. I 002 används [frilagg.cjs](../../../05/helfilm-flow/frilagg.cjs) och [skarpa.js](../../../05/helfilm-flow/skarpa.js). Anpassa bildmått och antal rutor efter källan. Skärp kontur och inre linjer före ljus, korn och undertexter.
- Rita hela den frilagda bilden en gång. Se hur [kamera.js](../../../05/helfilm-flow/tiktok/kamera.js) i 002 använder hela originalhuvudet. Behåll p.flow och ansiktsfunktionerna i [emma.cjs](../../../05/helfilm-flow/emma.cjs) och [ingrid.js](../../../05/helfilm-flow/ingrid.js). Hoppa över alla lager som målar om skalle, hud eller hår. Lägg bara tillbaka en maskad hårslinga eller hand framför ansiktet om den passerar framför ögon eller mun.
- Spåra mitten mellan ögonen på den tomma ansiktsytan med hjälp av hårfäste, öron och haka. Spara x, y, vinkel och vid behov skala per källruta. Interpolera mellan kontrollerade nycklar. Fäst i huvudets lokala koordinater och använd samma kameratransform för kropp och ansikte. Räkna om för nya poser. Värdena i [huvudspar.json](../../../05/helfilm-flow/huvudspar.json) gäller enbart respektive 002-klipp.
- Använd 001:s ljudtid för munnen även när Flow-klippet står still, spelas långsamt eller vänds. Behåll den befintliga karaktärens blinkningar och blickmål. Om huvudet redan vrids i Flow ska ansiktsriggen följa vridningen utan att lägga till en andra huvudrörelse.
- Behåll mobilen och fingrarna i samma tagning. Lägg skärminnehållet lokalt mellan skärmens hörn, under tummen. Vid dörrhandtag, bankkort och delade föremål ska kontaktpunkten ligga still genom greppet och följa den hand som övertar föremålet.

## Klippning och kontroll

Välj replikskiften och blickar som klippunkter. Om två nästan likadana halvbilder har olika poser upplevs skiftet som ett hack. I 002 vid 0:39 får Emma avsluta i närbild. Vid Ingrids insats byter bilden till hennes ansikte och båda händerna. En tydlig motbild gör att vi inte ser två kroppar hoppa mellan olika poser i samma utsnitt.

Granska minst tolv rutor på vardera sidan om varje skarv med ljud i normal fart och sedan ruta för ruta. Kontrollera huvudets storlek, blickriktning, axlar, fingrar, rekvisita och text. Behåll 9:16, 1080 × 1920, 24 bilder/s, 001:s ljud och samma textplacering. Exportera först ett separat prov. Undvik att skriva över 001.mp4.

## Prompt för nästa Codex-session

> Testa 002:s Flow-metod i 001 Toalettkön. Läs produktion/04/v11/tiktok/Flow-001.md. Arbeta i en separat version och börja med telefonscenen. Behåll ljud, timing, lugnt spel, kamera, text, miljö och kostym från 001. Använd en och samma Flow-tagning för kropp, händer, rekvisita, huvud och hår. Lägg bara på ansiktsdragen och synka munnen till 001. Kontrollera kontakterna och övergångarna. Visa ett kort 9:16-prov bredvid originalet. Finns inget lämpligt klipp, förbered matchande start- och slutposer samt en Flow-prompt. Använd inga krediter och skriv inte över originalet.
