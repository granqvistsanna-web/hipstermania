# 003 – Lista

[Emmas handgest vid 1:53](Emma.mp4)  
[High five vid 2:06](High-five.mp4)  
[Hela filmen med text](003-Lista.mp4)  
[Hela filmen utan text](003-Lista-utan-text.mp4)  
[Undertexter](003-Lista.srt)

I handgesten följer originalriggen luggens hörn och hakans underkant från första källrutan. Bågar, blick, bryn, fräknar, näsa och mun vrids och förflyttas tillsammans.

I tvåbilden sitter Ingrid kvar i samma pose när hon lyfter handen. Ansiktet följer överkroppen och leendet behåller läpparnas färg och fyllighet. Ärmen och händerna kommer från den gemensamma tagningen. Kontakten börjar fortfarande i ruta 3009. De fyra tidigare bortklippta rutorna vid handslaget är tillbaka inom samma klipptid. Händerna vilar fyra rutor kortare efteråt.

## Återskapa

Kör i den här mappen med en separat arbetsmapp.

```sh
work=$(mktemp -d)
python3 -B gester.py "$work"
python3 -B kontroll_gest.py
```

Kontrollen jämför ljud, texttider och samtliga bildrutor utanför de två gesterna med [föregående film](../Kvallslys/003-Lista.mp4). Utdragen börjar och slutar vid klippgränser i helfilmen.
