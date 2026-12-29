# Toalettkön · Manus 4

De två manusfilerna visar vilket underlag som använts för respektive export. Word-filen kan fortsätta ändras. Den fristående öppningen har en egen tidslinje och använder samma fyra rösttagningar.

| Underlag | Längd | Repliker | Granskning |
| --- | --- | --- | --- |
| [Burkarna](../4a/Burkarna.mp4) | 19,83 s | 4 | [Öppningens lager](../4a/Riggstudio.html) |
| [Kortare manus](kort/manus.txt) | 3 min 43 s | 67 | [Kortare filmens lager](kort/Riggstudio.html) |
| [Tidigare manus](manus.txt) | 4 min 9 s | 79 | [Tidigare filmens lager](Riggstudio.html) |

Rösterna är Emma 1, Ingrid 1, Vakten 1, Lily, Jessica och Liam. I den längre klippningen kommer 36 tagningar från tidigare versioner och 43 från mappen roster. Replikerna och källorna finns i repliker.json. Den kortare klippningen tar bort tisdagsrepliken och Åsa-samtalet samt använder två delar av de tidigare tagningarna 56 och 58 i dörrscenen.

## Export från projektroten

Använd Python med NumPy, Node med Playwright och Chromium samt FFmpeg. Kommandona läser lokal media och skapar inga nya röster. MP4-filer sparas lokalt utanför Git. Första delen kan byggas oberoende av de övriga exporterna när v4-tiderna finns.

```sh
python3 produktion/04/4a/klipp.py
node scenes/film/render.cjs --4a
node scenes/film/package.cjs --4a
node scenes/film/check-studio.cjs --4a --full
```

Jämförelseklippet använder också en sparad kopia av den äldre öppningen, Burkarna-utan-kantljus.mp4. Kör `node scenes/film/compare.cjs --4a` om båda filmerna finns lokalt.

```sh
python3 produktion/04/v4/klipp.py
node scenes/film/render.cjs --v4
node scenes/film/package.cjs --v4
python3 produktion/04/v4/kort/omklipp.py
node scenes/film/render.cjs --v4 --short
node scenes/film/package.cjs --v4 --short
```
