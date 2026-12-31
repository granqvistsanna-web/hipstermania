# Hipstermania 001 · Toalettkön

[Spela hela filmen](001-Toalettkon.mp4) · [Undertexter](001-Toalettkon.srt) · [Granska en scen](Granska.html)

03:31,042 · 5 065 bildrutor · 1080 × 1920 · 24 b/s · H.264 BT.709 · AAC-stereo 44,1 kHz.

Öppna **Granska.html** i Chrome eller Safari i samma mapp som filmen. Välj en scen, stega med piltangenterna eller välj **Loop ±1 s** och **½ fart**. **Spela hela** startar om i normal fart. Tiden i spelaren är minuter, sekunder och bildrutor. SRT och tabellerna anger millisekunder.

## Regi i slutfilmen

| Tid | Händelse och klippbeslut |
| --- | --- |
| 00:00–00:04 | Pusterviks första 48 rutor är kopierade utan omkodning. När Emma lyft väskan stannar båda händerna vid öppningen. |
| 00:13–00:18 | Ingrid tar burken med vänster hand och skålar med samma hand. De står närmare varandra, möter blicken och ler med sluten mun. Kort reflex vid klirret. |
| 00:26–01:02 | Inga räknestreck vid ”fyra indieband”. En ensam tumme på ”Han hade en”. Blickpaus före Emmas omsvängning och en ring när Ingrid tar bort sin lajk. |
| 01:08–01:25 | Mindre tungspets vid kväljningen. Efter ”Har du sett hur dom hånglar?” stannar Emmas burk nere under tystnaden. |
| 01:32–01:39 | Första knackningen har en ansats och ett slag. Ingrid flyttar burken mellan händerna innan hon knackar igen. |
| 01:58–02:02 | En sammanhängande bakgrund genom inzoomningen. Killen lutar sig in vid ”Mm, verkligen” och Emma låter blicken följa efter. |
| 02:06–02:12 | Burken sitter fast i högerhanden när Emma letar. Läppbalsamet passerar framför hakan och håret, med fingrarna framför hylsan. |
| 02:22–02:34 | Mjukare skugga under Emmas hår. Killens bågar följer huvudet när han ger råd. Kortets hörn sitter kvar vid springan medan Ingrid vinklar handleden. |
| 02:35–02:39 | Närmare på ”Vi sparkar in den”. Klipp till Emmas känga på ”Ett”. Ingrid lyfter senare, strax före vaktens avbrott. |
| 02:44–02:53 | Svagt slutljud i ”funktion” lyft från samma rösttagning. Vaktens blick landar på de två burkarna före frågan. |
| 03:04–03:07 | Emma håller båda burkarna genom hela ”Mina”. Ingrid säger ”Våra” vid 03:05,167. Först därefter sträcker Emma ut armen och Ingrid tar över med vänstern. |
| 03:20–03:31 | Ingrids ansikte följer stegen utanför Pustervik. Direkt klipp till Sejdeln, levande ljus och blickar över glasen. Ingrids huvud är stilla genom sista ”Mm”. |

## Källor och bevarande

Första genomspelningen gällde den dåvarande 03:36-versionen. [Anteckningarna](Kontroll/Forsta/anteckningar.md) följer dess klocka. När projektets tempoexport uppdaterades fick den nyare 03:31-versionen styra alla repliker, pauser och texttider i finklippet. De två referenserna från 002 styr ljus, korn, färg och de korta reaktionseffekterna. Originalexporterna ligger kvar på sina platser.

Alla 110 block finns kvar i samma ordning. [SRT-filen](001-Toalettkon.srt) är byteidentisk med den senare tempoexportens SRT. Inbränd text är varmvit `#fff5df` i högst två rader. Enda ändringen av det avkodade stereoljudet ligger inom 02:44,431–02:44,815. Vaktens korta slutkonsonant kommer från originaltagningen `produktion/04/v5/roster/Vakten-141533.mp3`. Replikens längd, andetagen och sista ”Mm” är bevarade.

## Kontroll

- [Leveransprotokollet](Kontroll/Master/leverans.json) innehåller filmens och textens SHA-256, bild- och ljudformat och en kontroll av det godkända introt. [Slutprovet](Kontroll/Master/slutprov.json) sammanfattar avkodningen. En [separat ombyggnad](Kontroll/Master/ombyggnad.json) av alla 22 sektioner gav byteidentiska MP4- och SRT-filer.
- [213 hållpunkter](Kontroll/Master/Skarvar.csv) omfattar bildbyten, 48 ljudskarvar, gester och rörelseutslag. [Skarvrullen](Kontroll/Master/Skarvar.mp4) har 24 rutor på vardera sidan med tidskod i överkant. Efter sista bildrutan hålls svart kvar på kontrollrullen. [Kontaktkartorna](Kontroll/Master/K01.jpg) visar åtta lägen per hållpunkt, från −24 till +23 rutor.
- Bildgranskningen bygger på tidsordnade bildserier, täta utsnitt kring händer, blickar och kontakter samt genomlyssning i normal fart och halvfart. FFmpeg-loggarna gäller kontinuerlig teknisk avkodning. Halvfarten används bara vid granskning.
- [Röstkontrollen](Kontroll/Master/Stavelser.csv) jämför början och slutet av varje replik med 001 och slutmixen. [Ljudskarvarna](Kontroll/Master/Ljudskarvar.csv) redovisar röstnivån i de mellanrum som kortades i tempoexporten. [Textkontrollen](Kontroll/Master/Textbild.csv) granskar samtliga 4 225 textade bildrutor.
- [Montage](Montage/README.md) är den aktiva byggmappen. `Regi/` och de tidiga kontrollmapparna hör till underlaget. `Prov/` innehåller lokala arbetsversioner. Projektets Git-regler undantar MP4-filer. Behåll filmerna på disk för direkt uppspelning.
