# Balkongen · Glöden

Fyra-utdrag.mp4 visar bild 01, 10, första delen av 16 och 23 i följd. Balkongen-Gloden.mp4 innehåller samma bilder i den tidigare klippningen med oförändrat ljud och valbar svensk text. F01 är Ingrids hand fram och tillbaka mot Emmas vilande bloss. F02 delas vid den gröna spalten mellan händerna för separat timing av askning och fimpning. F11 ligger över jackan från Ingrid-mobil. Scen 16 från ruta 2383 behåller originalets ryggar.

Bygg från helfilm-flow med node, playwright, ffmpeg och python3, efter att de fem tidigare klippen frilagts. Kör med den lokala sökvägen till playwright i NODE_PATH om paketet saknas i projektet.

```sh
export D="$(mktemp -d)"
node frilagg.cjs F01 F02 F11
KONTAKT=ja node render.cjs film 1 10 16 23
python3 kontakt.py
```

Ruta 2988 i renderaren motsvarar 3064 i helfilmen på grund av den förlängda Johan-repliken. Kontrollera att 246 rutor har ersatts. Källorna i 360p gör händerna mjukare än de vektorritade ansiktena.
