# Balkongen · Korta rörelser för Emma och Ingrid

Arbetsförslag för 24 bilder per sekund. Börja med två poser av Emma och en enda rörelse. Utöka biblioteket först när en scen kräver det.

## Första provet · Emma hör ”Nu”

Använd [bild 18](bildmanus/rutor/18.png) för placeringen. I [bild 08](bildmanus/rutor/08.png) syns hur Emma lutar sig intill Ingrid. Använd lutningen som referens och behåll kameran, kläderna och storleken från 18. Gör först hela provet lokalt.

| Filmruta i [hybridklippningen](helfilm-hybrid/klipp.json) | Förslag till regi |
| --- | --- |
| 2544–2575 | Håll kroppen i A. Låt det delade leendet hinna landa. |
| 2576–2586 | Mobilen surrar. Ingrid sänker blicken. Emma väntar. |
| 2587–2589 | På ”Nu” flyttar Emma blicken mot mobilen. |
| 2590–2599 | Emma lutar sig lite mot Ingrid. Axeln följer huvudet. Håll höften på plats. |
| 2600–2603 | Håll B. Klipp till sms:et på 2604. |

**Jämför två versioner med samma ljud.** I den första rör Emma bara ögonen. I den andra lägger vi till lutningen. Om blicken räcker är scenen klar. Om kroppen behövs men känns stel kan vi prova en videoreferens. Ingen återgång till A före sms:et.

## Bygg biblioteket

| Typ | Exempel | Skarv |
| --- | --- | --- |
| Hållen pose | A, Emma lyssnar | En frilagd bild. Håll valfri tid medan blick och mun spelar. |
| Kort gest | A → A, en liten axelryckning | Använd samma originalbild i båda ändar. Spela en gång när repliken behöver den. |
| Byte av pose | A → B, Emma lutar sig intill | Spara B som nästa vilopose. Skapa B → A först när den behövs. |
| Utgång | A → profil → första fotisättning → gång | Matcha fot och riktning vid skarven. Upprepa bara gångcykeln. En unik utgång kan vara ett eget klipp. |

Spara per klipp figur, kostym, vinkel, startpose, slutpose, längd i rutor, nackfäste, eventuella grepp och eventuell kontaktfot. Skilj på figurens lokala rörelse och förflyttning i scenen. Vid gång ska foten stå still mot marken under stödfasen. Använd samma skala och bildyta för alla poser i en vinkel.

För en loop på 24 rutor beskriver nyckel 24 samma pose som nyckel 0. Exportera 0–23. Kontrollera även hastigheten över skarven. En liten ryckning syns även när ändbilderna är lika.

## Lager i Codex

- **Bakgrunder och miljöer.** Fortsätt som i Balkongen. Bygg fonden i Canvas med [rum.js](helfilm-v3/rum.js) för varje utsnitt. Behåll nuvarande lager för glas, räcke och ljus. Låt regn och droppar följa filmens klocka även när en kropp står still.
- **Huvud.** Utgå från [huvud.js](helfilm-hybrid/huvud.js) och [match.js](helfilm-hybrid/match.js). Fäst hela originalhuvudet vid nacken med position och vinkel. Dela långt hår i bakre och främre lager vid behov. Vid profil eller rygg behövs en passande huvudvy.
- **Händer.** Händer och fingrar ingår i kroppens poser och rörelseklipp. Behåll greppet om mobil eller cigarett genom hela rörelsen och över klippskarvar. Kontrollera särskilt fingrarnas form i citationstecknen i 07 och att samma cigarett byter hand i 23. Använd separata handlager bara för att rätta synliga fel.
- **Kropp.** Behåll tröja, jacka och konturer från originalet. För en videoreferens räcker några utvalda lägen för nacke, axlar och höft. Överför deras timing till figuren. Ett felritat öga i referensen spelar då ingen roll.

## Om vi provar Google Flow

Använd endast material som får delas med tjänsten. Projektets Rig Hero är inställt på manuella bilder och avstängd video. Ett prov i Flow kan göras separat. Den lokala Veo-förinställningen i [Rig Hero](../../.agents/skills/rig-hero/references/providers.md) är låst till åtta sekunder.

1. Gör A och B från samma original. Ge båda poserna plats för hela händerna i arbetsbilden. Beskär sedan till scenens utsnitt i Codex. Om en ny vy saknas, använd karaktärsbladet med Nano Banana för att ta fram en stillbild. Granska den i samma skala som A. Håll ansiktsdragen borta från bladet som används för en tom ansiktsyta.
2. Välj [start- och slutbild i Flow på webben](https://support.google.com/flow/answer/16353334?hl=sv). Ange en enskild pose i varje fält. För en gest som återvänder till vila används A i båda. För lutningen används A och B. Välj en enda variant.
3. Prova först tre sekunder Omni Flash 1.2 i 360p som rörelsereferens. Om det finns skäl att jämföra, prova fyra sekunder Veo 3.1 Lite i 720p. Spara bara de rörelsefaser vi behöver. Anpassa dem till de tio rutorna i scenen.
4. Om den genererade kroppen ska synas direkt, välj en enfärgad bakgrund som saknas i kläder och rekvisita. Låt det tomma huvudet vara en platshållare som täcks helt av originalriggen. Granska friläggningen mot ljust och mörkt, särskilt vid hår och ärmslut. Om kroppen ändrar form eller färg, använd klippet som rörelsereferens.

### Prompt för en saknad slutpose i Nano Banana

> Use the supplied character sheet for identity and pose A for framing. Draw one cutout of Emma from head to mid-thigh in the exact same burgundy sweater and paper texture. Keep the hips fixed. Lean her upper body slightly toward screen right as if looking at a nearby phone below frame. Include both relaxed hands in full, matching the finger shapes and proportions in pose A. Preserve the hair silhouette and a plain, featureless face shape. Same scale, flat light, solid green background. No text or props.

### Prompt för rörelsen A → B

> Locked camera. One small movement between the supplied drawings. Hold the starting pose, then lean slightly toward screen right once and settle into the end pose. The hips stay fixed. Preserve the flat paper shapes, the blank face, the sweater outline and the solid green background. Both hands stay in view and follow the arms naturally. Keep the fingers relaxed and their shapes consistent. No talking, extra gestures, breathing loop, camera motion or lighting changes.

### Kostnadsgräns för provet

En Omni-referens kostar 3 krediter vid 3 s × 1 kredit/s. Ett Veo-prov kostar 10 krediter utan Ultra. Ett försök av varje ger **13 videokrediter**. Eventuella nya stillbilder ligger utanför kalkylen. Google anger 50 dagliga Flow-krediter utan abonnemang. Kontrollera modellen och kostnaden i gränssnittet vid körning. [Modellstöd](https://support.google.com/flow/answer/16352836?hl=sv) · [Krediter](https://support.google.com/flow/answer/16526234?hl=sv)

### Startprompt till Codex

> Gör ett lokalt jämförelseprov av bild 18 i Balkongen enligt produktion/05/Rorelsebibliotek.md. Skapa en egen provmapp. Behåll hybridfilmens ljud, klipptider, ljus, regn och Ingrids spel. Visa först enbart Emmas blick, sedan samma blick med en liten lutning. Låt händerna ingå i kroppsklippet och behåll bildens utsnitt. Använd samma huvudrigg i båda. Visa skarven till bild 19. Kontrollera hals, hår och axlar i normal fart och halvfart. Gör inga externa anrop och ändra inga befintliga filmer.
