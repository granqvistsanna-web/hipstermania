# Hipstermania 003 – Lista med kvällsljus

[Smakprov med tre reaktioner](Smakprov.mp4)  
[Öppningen](Intro.mp4)  
[Hela filmen med text](003-Lista.mp4)  
[Hela filmen utan text](003-Lista-utan-text.mp4)  
[Undertexter](003-Lista.srt)  
[Slutet](Slutet.mp4)

I den här versionen av [Andning](../Andning/README.md) släpper små bubblor från olika delar av glasen. De stiger i korta stråk som löses upp under skummet. I fönstret passerar fem mjuka reflexer bakom spröjsarna. Den första syns cirka fyra sekunder in.

Ingrid höjer ena brynet vid frågan om Djungeltrumman. Emma sänker brynen en aning när Ingrid frågar om dejten. I pausen efter ”fyra gånger” blinkar Ingrid långsamt innan hon svarar. Smakprovet samlar de tre ögonblicken i filmens ordning.

## Återskapa

Kör från den här mappen med en separat arbetsmapp.

```sh
work=$(mktemp -d)
python3 -B kvall.py "$work"
python3 -B verifiera.py
```

Kontrollen jämför ljud, orörda tagningar, bildtider och undertexter med Andning. Den jämför också bildrutorna i öppningen, smakprovet och slutet med helfilmen.
