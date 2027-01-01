# Hipstermania 003 – Lista med andning

[Öppningen](Intro.mp4)  
[Hela filmen med text](003-Lista.mp4)  
[Hela filmen utan text](003-Lista-utan-text.mp4)  
[Undertexter](003-Lista.srt)  
[Slutet](Slutet.mp4)

Emma och Ingrid hämtar andan vid olika tillfällen. I öppningens tvåbild lyfts Emmas axel som mest ungefär tre pixlar och Ingrids två och en halv. Rörelsen följer repliker och lyssnarpauser genom klippen. Ansiktena, gatubilden, de stora gesterna, ljudet och texttiderna kommer från [Finjustering](../Finjustering/README.md).

## Återskapa

Kör i den här mappen med en separat arbetsmapp för mellanbilderna.

```sh
work=$(mktemp -d)
python3 -B andning.py "$work"
python3 -B verifiera.py
```

Kontrollen jämför ljud, bildtider och orörda tagningar med föregående version. Den läser också igenom båda helfilmerna och kontrollerar de 60 texttiderna och utdragens bildrutor.
