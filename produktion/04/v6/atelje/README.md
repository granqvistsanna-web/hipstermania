# Toalettkön · Ateljé

[Helfilm i 16:9](Toalettkon-Atelje-16x9.mp4) · [Före och efter](Fore-efter.mp4) · [Svensk text](../granskning/Toalettkon-v6.srt)

Klippningen följer den [granskade versionen av manus 6](../granskning/README.md). De tio ljudlösa jämförelserna har originalet till vänster och den nya bilden till höger. Tidsangivelserna avser helfilmen och visas i hela sekunder.

## Bildlager

[Emma](../../../../characters/emma/cels/04b.png) och [Ingrid](../../../../characters/ingrid/cels/04b.png) är projektets egna transparenta original. Maskerna i [atelje.js](atelje.js) anges i respektive originalbilds koordinater, 1122 × 1402 pixlar. I filmen roterar delarna runt riggens nacke, glasögonbrygga, hårknut och axlar. Utklippen görs när scenen laddas. Originalfilerna förblir orörda.

- Emmas frisyr har en bakre silhuett och en separat lugg. Bågarna hämtas ur var sitt glas på modellbilden. Blinkningar och blickar styrs innanför bågarna.
- Ingrids knut, utstickande hårtestar, slag och röda knapp kommer från PNG-bilden. Ögonen, munnen, örhängena och den långa hårslingan har egna rörelser. Jeansen använder ett tygprov ur jackan.
- Grepp och fingrar följer [de enklare händerna](../../../../scenes/film/enkla-hander.js). Burkarnas reflexer och kondens följer metallen under greppet.
- Ljuset från scenen och dörren ligger i rummets koordinater. Kameran rör sig långsamt in under utvalda repliker. Alla bildlager följer samma kamera.

## Bygg från projektroten

Bygget behöver källorna från projektversion `3912b8d`, den lokala granskade MP4-filen, Node, Playwright med Chromium, FFmpeg, Python 3 och NumPy. Referensfilmen används för ljud och text samt som vänsterbild i jämförelsen. MP4-filer och arbetsmappen renders ligger utanför Git. Förhandsvisningarna sparas i renders/atelje/w.

```sh
export NODE_PATH="$(cat renders/en-blick/node-path)/node_modules"
d=produktion/04/v6/atelje
node "$d/render.cjs" prov --wide 118 589 991 1753 2451 3789 3970 4249 5154
node "$d/render.cjs" film --wide
python3 "$d/kontroll.py"
node "$d/jamfor.cjs"
```

Den här exporten gjordes i två delar, med klipp vid låsbilden i ruta 2434. Första delen renderades i Chromium och den andra i Chrome med grafikacceleration. Kommandot ovan kör hela filmen i Chromium. Valet av webbläsare kan ge små skillnader i kantutjämning och korn. Sätt `GPU=1` för Chrome. Miljövariabeln `PAGES` anger hur många sidor som renderar samtidigt.

[Kontrollprogrammet](kontroll.py) avkodar alla bilder, kontrollerar bildtider, mäter rörelse och jämför AAC-innehållet och undertexterna med källan. Det bedömer inte skådespeleri eller läppsynk.

## Granskning

[Kontrollresultat](kontroll.json) för helfilmen. Alla 5 285 bildrutor avkodades. Ljudet och de 80 svenska texterna matchar den granskade källfilmen. I den visuella genomgången ingick 80 stickprov ur slutfilmen samt tätare bildserier av vändningen, samtalet och knackningarna. De två närbilderna på låset fick ett separat omtag i rutorna 2434–2442 och 2519–2554. Båda klippen har samma färg på den röda markeringen.

Jämförelsefilmen är 31 sekunder lång och har 744 bildpar.
