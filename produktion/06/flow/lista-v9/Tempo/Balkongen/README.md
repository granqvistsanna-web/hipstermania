# 003 – Ingrid med Balkongens ansikte

Version B är vald för 003. I [jämförelsen](Ingrid.jpg) visar kolumnen ”Nuvarande” den tidigare filmen. B finns längst till höger.

[Hela 003 med version B](003-Lista.mp4)  
[Smakprov](Smakprov.mp4)  
[Emmas handgest](Emma.mp4)  
[Utan text](003-Lista-utan-text.mp4)  
[Undertexter](003-Lista.srt)  
[Ingrid lyssnar och svarar](Blick.mp4)  
[Reaktionen på Pustervik](Fragan.mp4)  
[Leendet i high five](High-five.mp4)  
[Inledningen](Intro.mp4)  
[Slutet](Slutet.mp4)

Båda proven använder [Balkongens ansiktsrigg](../../../../../../characters/ingrid/balkongen/README.md) med smalare ögonöppning, B+-näsa och liten rosa mun. I stillbild A ligger dragen på den tidigare huvudformen. I film B smalnar även kinden av och hakan går lite längre ned. Spåret, ögonrörelserna, blinktiderna och bytena mellan talmunnar följer [003 före provet](../Gest/003-Lista.mp4).

## Antons två sms

[Se slutprovet](Tva-sms.mp4). Först kommer ”du kände väl alexandra” Efter 33 bildrutor kommer ”kan du fixa lista?” i en egen notis. Båda står kvar till klippet på Emma. Huvudfilmen ovan har kvar den tidigare frågan.

## Återskapa B

Kör i den här mappen med en ny arbetsmapp. Nästa rendering hämtar de två sms:en från manuset. Använd `python3 -B verifiera.py` utan flaggan för att kontrollera den befintliga filmen med det tidigare sms:et.

```sh
work=$(mktemp -d)
python3 -B ansikte.py "$work"
python3 -B verifiera.py --nytt-sms
```

Kontrollen jämför ljud, bildtider, utdrag, 60 undertexter och de tagningar där Ingrid inte syns med föregående film. Flaggan räknar även mobilens närbild som ändrad.
