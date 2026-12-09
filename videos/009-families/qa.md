# Prüfbericht – 009-families (2026-12-09)

## 1. Technik (automatisch, engine/qa.py)
- [x] OK: Länge 11:25 (Minimum 8:00)
- [x] OK: Bild 1920x1080
- [x] OK: Tonspur vorhanden
- [x] OK: Lautheit -15.5 LUFS (Ziel -14 ±2,5)
- [ ] FEHLER: Spitzenpegel -0.2 dBFS (max. −0,5)
- [x] OK: Schwarzbilder mitten im Video: keine
- [x] OK: Standbild-Stellen (≥4 s ohne Bewegung): 0 
- [x] OK: Dateigröße 1218 MB (Info – Upload-Kopie muss < 299 MB sein)
- [ ] Kontaktbogen `qa_frames.jpg` angesehen: Tippfehler in Einblendungen, abgeschnittener Text, Bildfehler, Ton synchron (Stichproben)

## 2. Fakten (unabhängiger Faktencheck durch separaten Agenten)
Tabelle: Aussage im Skript | Quelle (Link) | Stimmt? (ja / teilweise / nein / unbelegt) | Korrektur
- [ ] Jede Zahl, jedes Datum, jeder Name, jedes Zitat geprüft; alles mit „nein“/„unbelegt“ wurde geändert oder gestrichen

## 3. Recht (keine Rechtsberatung – Sorgfaltsprüfung)
- [ ] Äußerungsrecht: Tatsachen nur mit Beleg; Vorwürfe/laufende Verfahren als „Vorwurf“/„laut …“; Urteile korrekt (Gericht, Jahr); Meinung als Meinung erkennbar; keine Beleidigung, keine Spekulation über Privates
- [ ] Personen: keine echten Fotos, keine realistischen KI-Gesichter realer Personen, keine Privatpersonen identifizierbar
- [ ] Marken: keine Logos/Markenzeichen im Bild oder Thumbnail; Markennamen nur beschreibend; Hinweis „not affiliated/endorsed“ in der Beschreibung
- [ ] Titel und Thumbnail versprechen nichts, was das Video nicht belegt (kein irreführender Vorwurf)

## 4. Lizenzen (Protokoll)
| Material | Quelle | Lizenz |
|---|---|---|
| Sprecherstimme | Higgsfield (Preset-Stimme) | Higgsfield-Abo (kommerzielle Nutzung laut Plan) |
| KI-Bilder / Thumbnail | Higgsfield gpt_image | Higgsfield-Abo |
| Musik | assets/music (ElevenLabs über Higgsfield) | Higgsfield-Abo |
| Geräusche | assets/sfx (SOUNDS.md) – SFXMint | CC0 |
| Geräusche | sound-library (README.md) – Laurins Effekt-Sammlung / No-Copyright-Effekte | von Laurin freigegeben |
| 3D-Texturen/Modelle | Poly Haven | CC0 |
| Schriften | Anton, Special Elite, Playfair Display, Inter | SIL OFL / Apache |
- [ ] Kein fremdes Material (Filmausschnitte, Fotos, Musik) außer den oben gelisteten Quellen

## 5. YouTube
- [ ] Realistisch wirkende KI-Bilder echter Orte/Ereignisse → beim Upload „Veränderte oder synthetische Inhalte: Ja“ setzen (Laurin im Studio, falls die API es nicht kann)
- [ ] Beschreibung: Quellenliste, Kapitel, Marken-Hinweis; keine < oder > Zeichen
- [ ] Werbefreundlich: keine Gewaltbilder, keine Schimpfwörter, keine reißerischen Schock-Thumbnails mit Verletzungen

## Ergebnis: TECHNIK FEHLER – NICHT HOCHLADEN · Fakten/Recht/Lizenzen: oben abhaken, erst dann Laurin zur Freigabe schicken

## Ergänzung (Upload-Kopie, earshot, Gemini, Fakten, Recht) – 09.12.2026
- [x] Upload-Kopie: Gain +1,5 dB + alimiter 0.70 (192 kHz), Titelkarte +4 dB → −14,2 LUFS, −2,4 dBTP, 287 MB, Länge 11:26
- [x] earshot critique (Profil doku_profil.json): **launch-grade, 22/23, 0 major** (vorher major „loudest 3 s“ 2,4 LU → nach Titel-Boost 4,0 LU); minor: fast mono (Musik/Effekte mono, unverändert)
- [x] Gemini (gemini-3-flash-preview, 2 × 2 Min.): beide **PREMIUM**. Hinweise: Papier-Slide bei 0:43 leicht laut; Text-Klicks bei ~6:07 etwas „scharf/stock“ (abgenommene Sounds, nicht geändert → Laurin fragen)
- [x] Motion-Clips: Remotion mit concurrency 2 lieferte Kachel-Bilder in counter/flip-Clips → render.mjs Standard jetzt concurrency 1, Clips neu gerendert, Szenen 3/10/24/32/44/62 neu
- [x] Faktencheck VOR dem Einsprechen (separater Agent, factcheck.md): 9 Korrekturen eingearbeitet (EU-Prüfung ~6 Monate statt „über ein Jahr“, Koch-Eigentümer, Podcast-Quelle Fox 5, „reichste Familie der Welt“ = Bloomberg, 280 Mio. inkl. Websites, Charles Koch 91, kein „exactly one year ago“, GAO 2020 datiert, „fifth generation“ = Firmenangabe) + 7 Abschwächungen; neue Wendung ergänzt: Walmart 1 Bio. $ Börsenwert (03.02.2026)
- [x] Recht: Vermögen als Schätzung mit Quelle, GRAT „legal“, GAO/Walmart-Antwort, Kakao-Klage abgewiesen/„never found liable“; keine Fotos/KI-Gesichter realer Personen, keine Logos, Titel ohne „secretly“
- [x] Lizenzen: Bilder Higgsfield (gpt_image_2_6), Musik assets/music, Sounds sound-library + assets/sfx, 3D Poly Haven CC0, 11 Pixabay-Clips (Pixabay Content License): 20910, 5435, 43658, 12669, 65620, 43628, 38221, 245681, 38716, 24293, 143861
- [x] KI-Kennzeichnung: realistisch wirkende KI-Bilder realer Orte (z. B. Börsengebäude, Rogers 1962) → beim Upload „Veränderte oder synthetische Inhalte: Ja“ empfohlen
- [x] Bild-Drehbuch: 0 Fehler (203 Einstellungen, 18,6 Ereignisse/Min)
