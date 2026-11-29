# Prüfbericht – 006-cargill (2026-11-29)

## 0. Bild-Drehbuch + Hook
- [x] `python3 engine/bilddrehbuch.py videos/006-cargill/bilddrehbuch.json --kanal goldsmith` → **OK, 0 Fehler** (202 Einstellungen, ~18,5 Bild-Ereignisse/Min; nur Warnungen: 2 Einstellungen 5,8 s, einige Wiederholungen „Polaroid anpinnen“). Vorher behoben: „2.25“ wurde als Uhrzeit erkannt; Spannungslöcher (Fragen überlappend gesetzt).
- Hook: Thema (Burger/Schokolade/Salz → eine Firma) in Satz 1 gesagt und gezeigt (Thumbnail-Motiv rote Fäden im ersten Bild); offene Frage „Welche Firma?“ ab 0 s; Wendung „Often, they don't.“ + Pause; Versprechen in 3 Teilen (Szene 5). Hook 40 s (Szenen 1–5), Name „Cargill“ fällt bei ~30 s.

## 1. Technik (engine/qa.py, Upload-Fassung UPLOAD3.mp4)
- [x] OK: Länge 11:16 (Minimum 8:00)
- [x] OK: Bild 1920x1080, Tonspur vorhanden
- [x] OK: Lautheit −14,1 LUFS, Spitzenpegel −1,2 dBTP
- [x] OK: Schwarzbilder: keine; Standbild-Stellen ≥ 4 s: 0
- [x] OK: Dateigröße 280 MB (< 299 MB)
- [x] Kontaktbogen `qa_frames.jpg` + Einzelbilder angesehen: Text lesbar, nichts abgeschnitten (typed-Box „THE GUARDIAN)“ vollständig), Hell-/Dunkelbilder nur Übergangs-Frames.

## 1b. Ton (doku-ohren)
- Nur Laurins abgenommene Goldsmith-Sounds + Goldsmith-Musik, kein neuer Sound → kein Casting nötig.
- earshot critique erste Fassung: launch-grade, aber **1 major** (lautestes 3-s-Fenster nur 2,8 LU über Mittel). Behoben: Titelkarte (0:43) zusätzlich +4 dB, Lautheit per Gain + alimiter (0.70) statt loudnorm → **launch-grade, 22/23, 0 critical, 0 major** (1 minor: fast mono). Lautestes Fenster 4,3 LU, True Peak −1,2 dBTP.
- Gemini (gemini-3-flash-preview) hörte 0:00–2:00: **PREMIUM** („Stimme durchgehend dominant, Ducking präzise“); Kritik: Stempel/Titel-Treffer bei 0:43 etwas laut und spitz, Klavier bei 1:04 leicht repetitiv, Münz-Sound 1:55 „Stock“. Ausschnitt 6:30–8:00: **PREMIUM**; Musikspitze bei ~7:11 nah an der Stimme, aber verständlich. → Laurins Sounds nicht eigenmächtig geändert.
- Stimme: ElevenLabs v4 (Alistair), 75 Dateien, 10:40 Sprechzeit. Kein ASR-Abgleich (kein Parakeet in dieser Umgebung).

## 2. Fakten – zwei Agenten: Recherche (Faktenblatt) + unabhängiger Faktencheck VOR dem Einsprechen
| Szene | Aussage | Stimmt? | Korrektur (umgesetzt) |
|---|---|---|---|
| 10 | „into northern Iowa … two years later“ | ungenau | „follows the tracks west. In 1867 … Lime Springs“ |
| 33 | ¼ des US-Weizens | ungenau (~28 %) | „about a quarter …, maybe more“ |
| 35 | „profited as grain prices climbed“ | unbelegt | gestrichen |
| 37 | „Newspapers called it …“ | ungenau | „It became known as …“ |
| 43 | Sikes „an outsider“ | **nein** | „a career Cargill executive from outside the family“ |
| 46 | Listing „would have opened the books“ | Wertung | „instead of an I.P.O.“ |
| 49 | Klage 2005 | ja, ergänzt | „Cargill and others in a federal court in Los Angeles“ |
| 52 | „can't go on in its current form“ | ungenau | „rules 8–1 against the plaintiffs, throws out the ruling that let their case go forward“ |
| 55 | „pattern of deception and destruction“ | Zuschreibung nötig | „According to Mighty Earth …“ |
| 57 | ClientEarth | unvollständig | + „Two years later, the U.S. office declined to examine it further.“ |
| 58 | Brasilien „this May“ | **nein** | „this spring“ (29.4.2026), „labour prosecutors“, „alleged grave …“ |
| 59 | „always denying wrongdoing“ | ungenau | „without admitting wrongdoing“ |
| 62 | – | fehlte | neu: DOJ-Strafermittlung (Bloomberg, April 2026), niemand angeklagt |
| 64 | „largely left turkey“ | unbelegt | „sold its Virginia turkey operations, and has been shrinking …“ |
| 65 | Rekord „nearly“ $1,5 Mrd. | ungenau | „about one and a half billion“ |
| 66 | Gewinn −52 % | Kontext fehlte | + einmaliger Steuergewinn im Vorjahr |
| 68 | „no conviction“ | ergänzt | + „no one has been charged in the federal beef investigation“ |
| 4 | „They don't.“ | Wertung | „Often, they don't. Behind many of them …“ |
- [x] Alle übrigen Zahlen bestätigt: $164 Mrd. (GJ 2026), Coca-Cola $47,9 Mrd., 21 Milliardäre / $67,9 Mrd. / ~88 % / 100+ Mitglieder (Forbes), 1865 Conover, Tod Okt. 1909, Heirat 1895, $2,25 Mio. Gold Notes / 1915, Truvia 2008, Diamond Crystal, Nutrena 1945, ~85 % Big Four, 75–90 % ABCD, 70 Länder / 155.000+, 18 Schiffe + 4 Schlepper / ~3.500, $300 Mio. Subvention, ~1 Mio. t, 1973 Preise, Lake Office, Whitney MacMillan 1995, Mosaic 64 % / $24,3 Mrd., 17.6.2021 8–1, Mighty Earth Juli 2019, $32,5 Mio. (Mai 2026), Nov. 2025 DOJ, Dez. 2024 ~8.000 Stellen, $865 Mio. Dividende.
- Neu in den letzten 10 Tagen (19.–29.11.): nichts Wesentliches gefunden.

## 3. Recht (keine Rechtsberatung – Sorgfaltsprüfung)
- [x] Vorwürfe immer zugeschrieben (Kläger, Mighty Earth, ClientEarth, Staatsanwälte, Bloomberg) und als „alleged“; Cargills Position (Entwaldung beenden, Größe sichert Versorgung) genannt; Supreme Court entschied nicht über Verantwortung; keine Verurteilung, keine Anklage, Vergleiche ohne Schuldeingeständnis (Szene 68 + Beschreibung).
- [x] Meinung gekennzeichnet („In our view“, Szene 70); Schlussbild „same mansion“ rhetorisch nach Meinungs-Kennzeichnung.
- [x] Keine echten Fotos realer Personen, keine realistischen KI-Gesichter realer Personen (Silhouetten / von hinten); 3D-Figuren gesichtslos, „RECONSTRUCTION“ beschriftet.
- [x] Keine Logos (auch nicht im Thumbnail); Markennamen nur beschreibend. Thumbnail fragt („WHO FEEDS YOU?“), behauptet nichts.

## 4. Lizenzen
| Material | Quelle | Lizenz |
|---|---|---|
| Stimme | ElevenLabs v4 über Higgsfield (Alistair) | Higgsfield-Nutzungsrechte |
| Szenen-, Karten- und Hero-Bilder | Higgsfield gpt_image_2_6 (≈150) | Higgsfield-Nutzungsrechte |
| 3D (aerial_prairie1865, grain_warehouse1865, office1909, grainport1972) | Blender, eigene Modelle + Poly Haven | CC0 |
| Motion-Clips (12) | engine/motion (Remotion), eigene Grafik | eigen |
| Musik | assets/music (Goldsmith-Bibliothek) | eigen |
| Sounds | sound-library / assets/sfx | CC0 / Laurins Nachweise |
| Pixabay-Videos 232561, 281005, 72443, 63891, 188763, 216058, 274449, 72025, 1735, 17285, 56306 | pixabay.com | Pixabay Content License |
- Archivfotos (Wikimedia Commons) nicht nutzbar: Domain in dieser Sitzung gesperrt → weggelassen.
- KI-Bilder wirken teils wie echte Orte/Ereignisse (Supreme Court, Werft 1940er, Sowjet-Feld) → beim Upload „Veränderte oder synthetische Inhalte: Ja“ empfohlen.

## 5. Kosten
Higgsfield-Guthaben vor dem Lauf 2.180,5, danach 1.856,2. Eigene Erzeugung ≈ 90 Credits (Stimme ElevenLabs v4 ≈ 50, ~150 Bilder ≈ 38) – die restliche Differenz stammt vermutlich aus parallelen Läufen anderer Kanäle (Transaktionsliste war nicht abrufbar).
