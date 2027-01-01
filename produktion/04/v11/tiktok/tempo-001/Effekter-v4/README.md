# Hipstermania 001 · Toalettkön · Tempo v4

[Hela filmen](../../../../../001-TikTok-Tempo-v4.mp4) · [Svensk text](../../../../../001-TikTok-Tempo-v4.srt) · [De fyra affischerna](Pustervik.png)

1080 × 1920, 24 b/s, 5 065 bildrutor. Samma repliker, pauser och tidskoder som i [v3](../../../../../001-TikTok-Tempo-v3.mp4). V4 bygger på den färdiga bilden från v3. Inga nya Flow-tagningar.

## Figurernas färger och struktur

[Se Emma och Ingrid i alla tre versionerna](../Ljus-v3/001-Fargprov-v4.png)

[Se den polerade filmen](../../../../../001-TikTok-Tempo-v4-polerad.mp4) · [Jämför färgerna med v4](../Ljus-v3/001-Polering-v4.mp4)

[Se filmen utan figurtextur](../../../../../001-TikTok-Tempo-v4-utan-figurtextur.mp4) · [Jämför med originalet till vänster](../Ljus-v3/001-Figurtextur-v4.mp4)

Bygg först [motsvarande v3](../Ljus-v3/README.md#prov-utan-figurtextur). Kör sedan kommandona nedan i den här mappen. Den polerade stilen är standard. Sätt `export CHARACTER_LOOK=clean` för enbart släta ytor. Båda använder ljudet från den färdiga v4-filmen utan omkodning och lägger effekterna på de nya bilderna.

```sh
(
  set -e
  export V4DIR="$(mktemp -d)"
  python3 render.py
  python3 render.py join
  python3 verify.py publish
  python3 review.py
  cd ../Ljus-v3
  V3DIR="$V4DIR" python3 compare.py --v4
)
```

## Regi

- 00:12–00:18. Prislappen kommer när Emma påpekar vem som bär tröjan. Bubblorna följer skålen.
- 00:26–00:48. Fyra påhittade band på varsin Pusterviksaffisch. Den fjärde kommer lite sent. Kommentaren får en tumme som senare försöker se ironisk ut. Räknaren stannar på 86. Sedan en ensam etta.
- 00:58–01:28. Mobilljuset följer tvekan. Kort inåkning på Emma. Stearinljus, hjärtan som säckar ihop och en pepparströare i den andra fantasibilden.
- 01:29–02:10. Glimt i låset, damm vid den irriterade knackningen, en skymt av basisten och ett litet regnmoln. Rumsljudet dämpas när de lyssnar. Ett kort inklipp i kassen före närbilden av hudsalvan.
- 02:17–02:39. ICA-kortets guldchip blänker. Kortet böjs under trycket och fjädrar tillbaka. Två dova slag före vaktens avbrott.
- 02:52–03:31. Reflexen från skålen återkommer när vakten ser burkarna. Varmare ljus vid ”Våra.”. Glasen på Sejdeln landar i två täta slag. Sista blicken får stå för sig själv.

## Bygg originalet på nytt

Kör i den här mappen på Mac med projektets Python 3, OpenCV, Pillow, NumPy, SciPy och FFmpeg. Behåll mappen Regi och Ljud-Tempo.zip intill denna mapp. Originalbilden för affischerna är ett nyillustrerat ark från ImageGen. Referensfotona behövs inte vid rendering.

```sh
export CHARACTER_LOOK=paper V4DIR="$(mktemp -d)"
python3 mix.py
python3 render.py
python3 render.py join
python3 verify.py
python3 review.py
```

Filmen hamnar i `$V4DIR/joined.mp4`. `verify.py publish` skriver till produktion endast när båda filnamnen är lediga. Granskningen jämför alla tidsstämplar i videon, bokstävernas ljusa ytor och ljudet mot motsvarande 110 replikintervall i v3. `review.py` ger tysta urval i normal hastighet och halvfart i arbetsmappen. För att byta affischerna i en befintlig byggmapp, byt bildarket och kör `python3 render.py 639` före sammanfogningen.

