# Emma vinkar · Rig Hero 2.0.1

[Se provet](Emma-wave.mp4) · [Granska rörelsen](review/motion.png) · [Kontrollera hela figuren](review/contact.png)

Emma utgår från **Vinka** i [Karaktärsstudion](../../studio/Karaktarsstudio.html), vyn Efter på bildruta 39. Den nya rörelsen börjar med handen uppe. Emma blinkar, vinkar och återgår till utgångsläget. Provet är ljudlöst och omfattar 72 bildrutor vid 24 bilder per sekund.

## Redigera

Importera [rig.json](spine/rig.json) som skelettdata i Spine 4.2 med skala 1. Behåll mappen `images` bredvid JSON-filen. Välj animationen `wave` och aktivera loop. Atlasen finns i samma mapp för uppspelning i en kompatibel runtime.

Riggen har åtta ben inklusive roten. `upper`, `forearm` och `hand` styr vinkningen till höger i bild. `head` och `blink` växlar mellan två teckningar av huvudet. Den vilande armen är en sammanhängande del och båda benen och kängorna delar en fast bild. Provet täcker en gest i en vinkel. Gång och läppsynk finns kvar i filmens separata arbetsflöde.

## Kontroll

[Skillens tre granskningsrundor](review/review.json) omfattar placering, kontinuitet, kontakt och utsnitt. Rig Hero kontrollerade 151 tidpunkter i rörelsen samt grundposen. Granskningen är en egenkontroll.

[Spine Core 4.2.121 med Canvas 2D](review/metrics.json) läste JSON och atlas i Chromium. MP4-filen visar den uppspelningen i 720 × 1080. Startbilden och bilden vid exakt tre sekunder var identiska och kängorna stod stilla. Sex bildrutor återgavs identiskt vid omkörning. [Alla fyra tester](review/gate.json) klarades. Ett separat [negativt test](review/negative-control.json) flyttade kängorna i sista bilden och utlöste kontrollen av loopskarven.

I första versionen syntes en liten glipa mellan den vilande handleden och kjolen. Kortare pendelrörelse minskade den största inneslutna bakgrundsytan från 168 till 4 pixlar. [Se handleden efter ändringen](review/wrist.png). Ingen import i skrivbordsprogrammet Spine Editor har testats.

## Ny version i Hipstermania

Kör från projektroten med Node 22+, sharp, Playwright med Chromium, FFmpeg och ffprobe. Playwright behöver vara åtkomligt för Node, exempelvis via NODE_PATH. Välj ett nytt namn för varje bygge.

```sh
tool=.agents/skills/rig-hero/scripts/hero.mjs
dir=characters/emma/rig-hero
node "$dir/extract.cjs" .rig-hero/emma-source
node "$dir/build.mjs" .rig-hero/emma-source emma-wave-v3
node "$tool" preview emma-wave-v3 --clip wave --height 864 --mp4
node "$tool" review emma-wave-v3
```

Bygget läser studions ritfunktioner och delar upp lager i minnet. Om funktionerna ändras kan markörerna i extract.cjs behöva justeras. build.mjs använder Rig Heros funktioner för bildlager och atlas. Redigera nyckelbilderna där för en ny tagning. Kommandona skapar ett nytt paket och en lokal förhandsvisning i .rig-hero. Den separata uppspelningen i Spine Core och granskningsprotokollet gäller version emma-wave-v2.
