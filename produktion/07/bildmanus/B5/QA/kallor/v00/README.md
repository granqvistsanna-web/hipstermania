# Hipstermania 004 / B5 / Nytt bloss och sex olika Flow-tagningar i vila

[Se den tysta arbetskopian](Kostymbyxorna-B5-Flow.mp4) | [Ingrids bloss](Ingrid-bloss.mp4) | [Sex rörelser i följd](Sex-vilororelser.mp4) | [Jämför](Jamfor.html) | [Granskning och förbättring i loop](../../Fix-QA-loop-004.md)

Den här versionen ersätter det första rörelseprovet i samma mapp. B5-originalet är orört. Fem nya tagningar från Google Flow kompletterar de ursprungliga B och D. C2 ersätter C helt. Varje kroppsrörelse i tabellen kommer från ett eget, obrutet källklipp i 24 bilder/s. Utanför rörelsen hålls ändposen. Inga upprepade viloslingor.

| Bild | Källa i 720p | Källrutor inklusive sista | Rutor i filmen inklusive sista | Spel |
|---|---|---|---|---|
| 01 | [B](../tagningar/B.mp4) | 0–95 | 100–195 | Emma andas och handen följer med. |
| 02 | [B2](../tagningar/B2.mp4) | 35–95 | 202–262 | Emma lutar sig mot Ingrid och rätar upp sig. Den tidigare huvudvändningen i råtagningen är bortvald. |
| 03 | [C2](../tagningar/C2.mp4) | 13–34 | 496–517 | Handen går ut från munnen i hakhöjd. Cigaretten förkortas i perspektiv när greppet vrids och glöden styr röken. Källruta 34 hålls under repliken. |
| 05 | [D](../tagningar/D.mp4) | 0–95 | 948–1043 | Ingrid flyttar vikten. Samma slutpose genom 06. |
| 08 | [D2](../tagningar/D2.mp4) | 0–95 | 1670–1765 | Överkroppen skiftar när Emma berättar om inlägget. |
| 09 | [D3](../tagningar/D3.mp4) | 0–95 | 2068–2163 | Ingrid tar ett andetag när hon börjar berätta om sociologikursen. |
| 10 | [B3](../tagningar/B3.mp4) | 0–95 | 2275–2370 | Emma rätar på sig i närbild. |

Hunden i 00 behåller sitt lilla noslyft från A. Originalriggarna styr ansiktena. Emmas halsskugga ingår i polished-förlagan. Hår och grepp följer spårningen. I 10 bevaras Flow-källans sammanhängande hår- och halskant under rörelsen. Håll kropparna stilla i 15–16 från ruta 3098. Manus 13 och samma texttider som B5. Ingen ljudläggning.

## Filer och återbygge

[Prompter](../prompter/) | [Nya rörelsekällor](../tagningar/) | [Bildprov](../kontroll/film2.jpg) | [Handen genom rörelsen](../kontroll/ctest2.jpg)

Kör från Flow med befintliga B5-lager och väderbibliotek i bildmanus/kod/prov. Aktuell renderare är [omtag.py](../kod/omtag.py). Den importerar grundfunktioner från byggregi.py. Kör endast omtag.py för helfilmen. Den äldre byggregi.py som huvudprogram skulle skriva tillbaka föregående version. Kör i separat arbetskopia om leveransen ska sparas.

```sh
python3 -B kod/omtag.py
python3 -B -c "import sys; sys.path.insert(0,'kod'); import slutkontroll; slutkontroll.qa()"
```

[Utdragens tider](idle/rorelser.json) anger nollbaserade rutor med slutpunkten exkluderad. Greenscreen-versionerna i spelaren är de ljudfria Flow-källorna inklusive för- och efterrutor. Övriga videofiler i kallor är råmaterial och ska inte användas för ljud.
