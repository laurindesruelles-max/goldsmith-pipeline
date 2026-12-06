# Prüfbericht – 008-first-brands (2026-12-06)

## 1. Technik (automatisch, engine/qa.py)
- [x] OK: Länge 12:13 (Minimum 8:00)
- [x] OK: Bild 1920x1080
- [x] OK: Tonspur vorhanden
- [x] OK: Lautheit -15.5 LUFS (Ziel -14 ±2,5)
- [x] Spitzenpegel Master -0.1 dBFS → Upload-Kopie per Gain +1,5 dB + alimiter 0.70 (192 kHz): −14,2 LUFS, Spitze −2,6 dBFS
- [x] OK: Schwarzbilder mitten im Video: keine
- [x] OK: Standbild-Stellen (≥4 s ohne Bewegung): 0 
- [x] OK: Dateigröße 1247 MB (Info – Upload-Kopie muss < 299 MB sein)
- [x] Kontaktbogen `qa_frames.jpg` angesehen (ok; vorher in Stills gefunden und behoben: doc-Zoom schnitt linken Textrand ab → engine/effects.py Mitte 0.5; chain-Labels mit „→“ abgeschnitten → pops): Tippfehler in Einblendungen, abgeschnittener Text, Bildfehler, Ton synchron (Stichproben)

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


## Ergänzungen 008 (Claude, 06.12.2026)
### Ton (doku-ohren)
- Keine neuen Sounds: nur Laurins abgenommene Goldsmith-Sounds + vorhandene CC0-Geräusche in den 3D-Szenen (lever, machine_engine, bus_engine, Schritte) → kein Casting nötig.
- earshot critique (Profil doku_profil.json): **launch-grade, 22/23, 0 critical, 0 major**; einzig „stereo width low (minor)“.
- Gemini (gemini-3-flash-preview), Anfang 0:00–2:00: **PREMIUM**, Stimme immer klar, Ducking professionell; Hinweise: Tastatur/Papier bei 0:24–0:29 etwas „hot“, nach Titelkarte 0:45 kurz leer.
- Gemini, Mitte 4:50–6:30: **OK**; Hinweise: Zähl-Tick bei ~5:23 „dünn/digital“, Whoosh bei ~5:43 etwas laut, Stempel/Schreibmaschine „stock-artig“. Abgenommene Sounds nicht eigenmächtig geändert → Laurin fragen.
### Hook-Prüfung
- Thema ab Sekunde 0 (Ölfilter/Zündkerze/Wischer + „One company behind them“), offene Frage bei ~10 s (Rechnung 9 Tsd. → 463 Tsd.), Versprechen ja (Szene 5), Hook-Länge **44 s** (Regel ≤ 40 s, knapp drüber; 103 Wörter in 5 Szenen).
### Stimme
- ElevenLabs v4, Alistair, 76 Dateien. ASR-Abgleich nicht gemacht (kein ASR-Modell lokal, CPU durch Rendern belegt) → Stichproben im Mix gehört über Gemini (keine Versprecher gemeldet).
### Bild-Drehbuch
- `python3 engine/bilddrehbuch.py bilddrehbuch.json --kanal goldsmith` → OK ✅ (216 Einstellungen, 18,3 Ereignisse/Min).
### Faktencheck (unabhängiger Agent, VOR dem Einsprechen)
- Alle Daten, Beträge und Zitate geprüft; 1 Fehler (Szene 57: nur Brumbergs hatte vor der Anklage gestanden, Graham erst im März) und 9 zu starke/unscharfe Formulierungen gefunden → alle vor der Vertonung korrigiert (u. a. „passed off as worth“ statt „sold for“, Bargeld-Kontrolle als Vorwurf der Fonds-Investoren, „entities wholly owned“, PGI-Kauf mit Produktionslinien, „for the FRAM deal“, Raistone „as much as … simply vanished“, FT-Zitat Lopez kenntlich, „this September“).
- Keine neuen Wendungen 01.11.–06.12.2026 gefunden (Prozesstermin 09.02.2027 steht).
### Recht
- Unschuldsvermutung: Patrick/Edward James überall „prosecutors say / allegedly / according to“; Kapitel „The Catch“ mit Dementi, „presumed innocent“, „None of this has been proven in court“. Schuldbekenntnisse nur Brumbergs und Graham (Graham-Zitat wörtlich).
- Keine echten Fotos, keine KI-Gesichter realer Personen, keine Logos (Produkte ohne Aufdruck, Thumbnail ohne Logo). Markennamen nur beschreibend. Titel/Thumbnail: „$9B“ = Verbindlichkeiten laut US-Staatsanwaltschaft.
### Lizenzen
- Bilder: Higgsfield gpt_image_2_6 (110 + Map + 3 Heroes); 3D: Blender + Poly Haven CC0; Musik: assets/music (Goldsmith); Sounds: sound-library (Laurin) + assets/sfx (CC0).
- 13 Pixabay-Clips (Pixabay Content License, keine Logos geprüft): siehe clips_pixabay.txt (177415, 131270, 209883, 388379, 43628, 28659, 50622, 162047, 338956, 272511, 55691, 779, 72883).
- KI-Bilder wirken teils wie echte Aufnahmen (Gerichtssaal, Hamptons-Haus, Büros) → beim Upload **„Veränderte oder synthetische Inhalte: Ja“** empfehlen.
