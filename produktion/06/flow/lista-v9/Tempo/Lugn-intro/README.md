# Hipstermania 003 – Lista

[Hela filmen med text](003-Lista.mp4)  
[Utan text](003-Lista-utan-text.mp4)  
[Undertexter](003-Lista.srt)  
[Prompt för granskning av tempo och effekter](../../../../../recept/003-tempo-och-effekter.txt)

## Öppningen

[I filmen](Intro.mp4) lutar sig killen fram med cigaretten. Tjejens huvud och hår följer den första lilla lutningen i Flow-tagningen. Rörelsen bromsar mjukt in till posen från källruta 7 under 13 bildintervall. Händerna ligger kvar i fickorna. Kameran är låst. Vi går in på Publik efter 58 bildrutor. Bakom Emma och Ingrid är det lugnt under de första replikerna.

[Jämför med ett andetag](Intro-andetag.mp4)  
[Jämför med bara killens rörelse](Intro-bara-killen.mp4)  
[Jämför med stilla kroppar](Intro-stillare.mp4)

## Ingrid

[Förra versionen till vänster och den nya till höger](Ingrid.jpg). Ansiktet är cirka 15 procent bredare och 10 procent högre än i High-five-bred. Dragen flyttas sex pixlar åt höger i originalriggen. Ansiktet och hårslingan flyttas tillsammans ytterligare tio pixlar åt höger kring ögonen. Förstoringen tonas ut mot knuten, kragen och telefonen. [Jämför med föregående version av Lugn intro](Ingrid-hoger.jpg).

Ljud och undertexter är desamma som i [High-five-bred](../High-five-bred/README.md). [Omtag för Anton som trummis](../../../../Plan.md) väntar på nya röster.

## Bygge

Kör `python3 -B version.py "$work"` med en egen arbetsmapp. För att byta enbart gatubilden efter ett helt bygge, kör `python3 -B version.py "$work" 0` följt av `python3 -B version.py "$work" join`. Lägg till `andetag`, `killen` eller `stillare` före nollan för respektive alternativ. De korta proven går till slutet av bildruta 250 och ljudet tonar ut under de sista 50 millisekunderna.
