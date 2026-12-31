# Toalettkön och Sejdeln · ICA

[Film](Toalettkon-ICA-9x16.mp4) · [Jämför nio scener](Before-After.mp4) · [Närbilder av axlar och händer](Handoffs.jpg) · [Svensk text](Toalettkon-ICA.srt)

[Recept till nästa film](Hipstermania-Recipe.zip) · [Kort prompt](Next-Episode.txt) · [Regiguide](Hipstermania-Prompt.md) · [Bildreferenser](Style-Frames.jpg)

Utgångspunkten är [Acting](../acting/README.md). Jämförelsen visar den tidigare filmen till vänster och den här versionen till höger. Filmen är 3 min 44,04 s med 5 377 bildrutor vid 24 bilder/s i 1080 × 1920. Klippning, ljud och texttider är oförändrade. De två provisoriska replikerna ”Vems är dom?” och ”Mina” finns kvar.

## Titta särskilt här

| Tid | Rörelse |
| --- | --- |
| 00:25 | Vid skålen följer ärmen med från halsringning till armbåge. |
| 01:38 | Emmas tröja behåller sin axellinje när hon öppnar handen. |
| 02:25,7 | När Ingrid kommer tillbaka i bild håller hon ölen i vänster hand. |
| 02:30–02:32 | Ingrid tar emot ICA-kortet med höger hand. Handen väntar tills kortet har lyfts. |
| 02:32–02:34 | Ingrid håller upp kortet och räcker över burken med vänster hand. Emma tar i längre ner. |
| 02:35–02:47 | Höger arm går över kroppen när kortet når dörren. Ingrid behåller kortet när hon tar sats. |
| 02:48,25 | Emmas kängor syns i profil. Båda tårna pekar mot dörren. |
| 02:57–03:00 | Ingrid sänker kortet och följer efter med armbågen. |
| 03:17,7 | Jämför axlarna vid återlämningen. Jeansen och den röda stickningen löper över axellederna. |

## Rigg

I filmens koordinater är Ingrids högra axel på bildens vänstra sida när hon står vänd mot kameran. I `rigg.cjs` flyttas Emmas led åtta enheter nedåt och Ingrids tio, i figurens egna koordinater. Båda går två enheter inåt. `cloth.js` ritar överärmen från kragen med samma materialkoordinater som bålen. `pose.js` styr hur armen viks när kortet byter vinkel. Filmen har en egen version av riggen. Den fristående karaktärsstudion är oförändrad.

## Bygg från projektroten

Använd samma underlag och miljö som för Acting, inklusive Chrome, FFmpeg, Python och Avenir Next. Behåll Acting-filmen till jämförelsen.

```sh
d=produktion/04/v10/helfilm
export NODE_PATH="$(cat renders/en-blick/node-path)/node_modules"
node "$d/ica/kontroll.cjs" > /dev/null
python3 -B "$d/finish/mix.py"
python3 -B "$d/acting/mix.py"
mkdir -p renders/ica10
cp renders/acting10/mix.wav renders/ica10/mix.wav
ICA10=1 GPU=1 PAGES=3 node "$d/render.cjs" film
python3 -B "$d/ica/audit.py"
python3 -B "$d/ica/build.py"
python3 -B "$d/ica/references.py"
python3 -B "$d/ica/pack.py"
```

Byt `film` mot `small 599 2355 3496 3615 3675 3749 4044 4086 4312 4745` för provbilder. För ett omtag av överlämningen efter en hel rendering kör du `python3 -B "$d/ica/build.py" --repair 3496 3700` följt av `python3 -B "$d/ica/audit.py" --retake`. Kör sedan om bildreferenser och paketering. Alla intervall anges från och med första rutan och fram till men utan slutrutan.

Kontrollen följer vilken hand som har kortet och burken. Den mäter även armarnas längder och vinkeländringar i bildplanet. Förkortningar i djupled och rörelser utanför bild kan ge utslag. Granska flaggade rörelser tillsammans med rutorna på båda sidor om dem.
