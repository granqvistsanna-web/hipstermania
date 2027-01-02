# Kostymbyxorna / B5 / Flow-tagningar

[Spela och stega](Tagningar.html) | [Urval per ruta](urval.json) | [Flow-projektet](https://flow.google.com/project/90f0b25f-9e0b-4832-be0a-927515440698)

Fyra källklipp från Flow, en generering per tagning. 9:16, 360p i genereringen och 720 × 1280 vid nedladdning med Flows uppskalning. Varje tagning omfattar 96 rutor vid 24 bilder/s. Filerna i tagningar saknar ljudspår. Bildströmmarna har samma SHA-256 som de hämtade filmerna. Källfilerna i kallor innehåller Flows automatiska ljud och ska inte användas för ljudläggning.

## Förslag till klipp

Nollbaserad numrering med utpunkt exkluderad. Spelaren visar riktiga källrutor i 360p. Växla till hela källan för att jämföra. Ingen interpolering eller hastighetsändring i urvalet. Alla fyra behöver passas mot B5 innan montage.

| Tagning | B5 | Källa | Bedömning |
|---|---|---|---|
| [A Hunden](tagningar/A.mp4) | 0–60 | 9–30 följt av 52–91 | Flow gör ett större noslyft mitt i klippet. Hoppa direkt till den lilla lyssnarposen efter första lyftet. Kontrollera öron och halsband i exteriörens skala. |
| [B Emma](tagningar/B.mp4) | 156–198 | 51–93 | Ta slutet av utandningen. Nålen sjunker ungefär sex pixlar. Lås handen och huvudet mot 01 så första handlyftet försvinner. |
| [C Ingrid tar ett bloss](tagningar/C.mp4) | 496–518 | 13–25 följt av 32–42 | Största avvikelsen. Handleden sjunker lågt och armbågen går ut. Granska skarven 24 till 32 och fingerkontakten i 03 innan cigaretten läggs in. Håll slutet före frågan och passa över till viloposen. |
| [D Ingrid](tagningar/D.mp4) | 975–1035 | 8–27 följt av 41 extra rutor på 26 | Höften går för långt och tillbaka i hela tagningen. Frys vid cirka sju pixlars förskjutning. Behåll grepp och blick genom 06. |

Totalt 184 B5-rutor. Urvalet är ett granskningsförslag. C kan behöva ytterligare handarbete. Klippen har tomma ansiktsytor. B5:s originalhuvuden, hals, hår, grepp, påsar och miljö ska passas i kompositionen. Inga kroppsrörelser i den sista tvåbilden. Ingen ny helfilm, röst eller ändring av texttiderna.

## Hämtade filer

| Tagning | Filnamn från Flow |
|---|---|
| A | Terrier_lifting_muzzle_5d320252_720p.mp4 |
| B | Woman_holding_subtle_posture_601760b4_720p.mp4 |
| C | Woman_moving_hand_near_face_7df22aa0_720p.mp4 |
| D | Woman_shifting_weight_on_hip_6051f81b_720p.mp4 |

Kör lokalt med `sh kod/kallor.sh A B C D` och `node kod/tagningar.cjs` för att återskapa ljudfria kopior och granskningsspelare. Mätningar finns i kontroll. Originalprompterna finns i prompter.
