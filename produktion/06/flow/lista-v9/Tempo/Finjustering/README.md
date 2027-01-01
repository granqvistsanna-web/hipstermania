# Hipstermania 003 – Lista

[Hela filmen med text](003-Lista.mp4)  
[Filmen utan text](003-Lista-utan-text.mp4)  
[Undertexter](003-Lista.srt)  
[Öppningen fram till Ingrids första närbild](Intro.mp4)  
[Slutet från repliken om Pustervik](Slutet.mp4)

## Ansikten och slutblick

[Jämför ansiktena](Ansikten.jpg). Till vänster syns [förra klippningen](../Lugn-intro/003-Lista.mp4) och till höger den nya.

Ingrids ögon och bryn sitter fem pixlar högre i originalriggen. Emmas bågar, ögon, fräknar, näsa och mun har flyttats sju pixlar åt höger. Två små reflexer följer glasen. Emmas sista blinkning kommer fem rutor tidigare så att hon hinner möta Ingrids blick före klippet till svart.

Bakom Antons sms är prickarna dämpade. Sorlet sjunker mjukt med drygt tre decibel och får tillbaka sin vanliga nivå strax före ”Åh, en fråga!”. Vi behåller den mjuka lutningen på gatan, pauserna, alla 60 texttider och de åtta svarta slutrutorna.

[Omtagen som återstår](../../../../Plan.md) gäller ”killtrummis”, ”killtrummisen” och ”krossa patriarkatet”. I ljudet säger Emma fortfarande ”bryta ner” där texten säger ”krossa”.

## Återskapa

Kör `python3 -B bygg_film.py "$work"` med en egen arbetsmapp och därefter `python3 -B kontroll.py`. Bildlagren utgår från [Lugn-intro](../Lugn-intro/version.py). [Ljudmix och export](leverans.py) utgår från Tempos separata PCM-mix. Kontrollen läser båda helfilmerna, jämför bildklockor, öppning, slut, ljudtider och text samt sparar bildprovet.
