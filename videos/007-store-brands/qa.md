# Prüfbericht – 007-store-brands (2026-12-02)

## 0. Bild-Drehbuch + Hook
- [x] `python3 engine/bilddrehbuch.py videos/007-store-brands/bilddrehbuch.json --kanal goldsmith` → **OK, 0 Fehler** (219 Einstellungen, ~18,8 Bild-Ereignisse/Min). Nur Warnungen: einige Einstellungen 5,8 s, „Lampe schwenkt“/„Polaroid anpinnen“ 3× hintereinander. Spannungslöcher durch überlappende Fragen behoben (Fragen 1–2 Szenen vor der Antwort öffnen).
- Hook: Thema (drei Waffelpackungen Great Value / Good & Gather / Breakfast Best) in Satz 1 gesagt und gezeigt, Thumbnail-Motiv (Packungen an roten Fäden) im ersten Bild; Wendung „They didn't.“ + Pause bei ~0:10; offene Frage „Who really makes them?“; Versprechen (Szene 6). **Hook-Länge 0:53 bis zur Titelkarte – über der Goldsmith-Regel (≤ 40 s).** Ursache: Rückruf-Datum + Kettenliste + Marktgröße vor dem Versprechen. Für das nächste Video: maximal 4 Hook-Szenen.

## 1. Technik (engine/qa.py, Upload-Fassung)
- [x] OK: Länge 11:53 (Minimum 8:00)
- [x] OK: Bild 1920x1080, Tonspur vorhanden
- [x] OK: Lautheit −14,0 LUFS, Spitzenpegel −2,2 dBFS
- [x] OK: Schwarzbilder: keine; Standbild-Stellen ≥ 4 s: 0
- [x] OK: Dateigröße 285 MB (< 299 MB)
- [x] Kontaktbogen `qa_frames.jpg` angesehen. Gefunden und behoben: Zitat-Akte Szene 20 („marketing profess…“ abgeschnitten → „Prof. Jan-Benedict Steenkamp (UNC):“, Szene neu gerendert und in die Upload-Kopie eingesetzt). Vorher behoben: Zeitleiste zeigte „LAUNCH“ unter jedem Termin (Engine-Fehler, graphics.py), Remotion-Zähler mit Präfix „~$“ erzeugte ein Kachel-Bild (Präfix „$“ + „APPROX.“), Pixabay-Clip mit russischen Schildern unter „1993 GREAT VALUE“ entfernt.

## 1b. Ton (doku-ohren)
- Nur Laurins abgenommene Goldsmith-Sounds + Goldsmith-Musik, kein neuer Sound → kein Casting nötig.
- earshot critique (Upload-Fassung): **launch-grade, 22/23, 0 critical, 0 major** (einziger Ausreißer: Stereobreite niedrig, minor). Lautestes 3-s-Fenster bei 8 % (Titelkarte).
- Gemini (gemini-3-flash-preview, direkter API-Aufruf) hörte 0:00–2:00: **PREMIUM** („Stimme durchgehend klar über Musik, Klicks/Tasten bildgenau“); Anregung: Foley (Gefriertür) im Kaltstart. 6:40–8:40: **PREMIUM**; Kritik: Daten-/Scroll-Sound bei ~7:26 (Zahl $165M) etwas mittig/laut, Sub-Treffer bei Dean-Foods-Insolvenz (~7:52) leicht matschig. Abgenommene Sounds nicht eigenmächtig geändert → Laurin fragen.
- mix_full-Bericht: Musik unter Stimme −2,1 dB (Warnung, wie bei früheren Videos; earshot/Gemini bewerten Stimme klar oben).
- Stimme: ElevenLabs v4 (Alistair), 75 Dateien, 11:17 Sprechzeit. Kein ASR-Abgleich (kein Parakeet in dieser Umgebung).

## 2. Fakten – Recherche-Agent (Faktenblatt) + unabhängiger Faktencheck-Agent VOR dem Einsprechen
| Szene | Aussage | Stimmt? | Korrektur (umgesetzt) |
|---|---|---|---|
| 1 | Aldi-Waffeln | ergänzt | Marke „Breakfast Best“ genannt |
| 5 | $282 Mrd. | ungenau | „nearly $283 billion … last year“ |
| 15 | – | fehlte | neu: Kirkland-Sahne-Rückruf Nov. 2026 nennt Hersteller Alamance Foods |
| 17 | Starbucks-Hinweis | präzisiert | „house blend coffee bags“ |
| 19 | „business professor“ | ungenau | „marketing professor“ |
| 32 | Kodiak „same line“ | unbelegt | „same plant“; „no illnesses were confirmed“ |
| 35 | „lock rival pods out“ | Zuschreibung | „claiming … tried to monopolize the market and shut out rival pods“ |
| 36 | „main claims go forward“, Prozess „next year“ | **nein** | „allowed key antitrust claims to proceed, and threw out others … as early as 2027“ |
| 37 | – | ergänzt | Altaktionäre behalten Anteil an Keurig-Erlös (CVR) |
| 45 | Nassau Golf | unbestätigt | „reportedly made by“ |
| 51 | – | fehlte | neu: zweites Walmart-Milchwerk Valdosta, Dez. 2025, $350 Mio. |
| 56 | „raise 2 Mio. Vögel“ | ungenau | „process about two million birds a week“ (Zielkapazität) |
| 57 | „last fiscal year“ | **nein** | „In fiscal 2025“ |
| 58 | Klagen „not found liable“ | unvollständig | 2022 abgewiesen; 2026 bestreitet Costco, Antrag auf Abweisung |
| 60 | „story the company itself tells“ | **nein** | „the most often told story“ |
| 64 | „almost everything“ | übertrieben | „most of its products“ |
| 65 | „settled the following year“ | ungenau | „settled out of court, … became public in early 2022“ |
| 67 | $35 Mrd. gespart 2025 | **unbelegt** | „about $20 billion in just the first half of this year“ (PLMA) |
| 69 | „barely grown, name brands picked up“ | ungenau | Dollar-Umsatz +0,3 % vs. +1,9 %; Rekord-Stückanteil ergänzt |
- [x] Bestätigt: Rückruf 18.10.2024 (500+ Produkte, Walmart/Target/Aldi/Dollar General/Kroger/Publix), Kirkland 1995 + Namensherkunft (Costco-Sitz bis 1996 in Kirkland), ~2 Dutzend Produkte, ~$90 Mrd. GJ2025, Coca-Cola $47,9 Mrd., Great Value 1993, Aldi > 90 %, Duracell/Kimberly-Clark (CNN 2022), Grey-Goose-Dementi, Steenkamp-Zitat wörtlich, TreeHouse ~$3,4 Mrd., ConAgra $4,95 Mrd. (Jan. 2013) + $852 Mio. Abschreibungen, $2,7 Mrd./32 Werke (Feb. 2016), Keurig-Klage Feb. 2014, Investindustrial 11.2.2026 ~$2,9 Mrd., Tuck-Studie > 70 %, Golfball $29,99/24 + 11 Patente + Costco klagte zuerst + Vergleich 2018, Fort Wayne Juni 2018 $165 Mio., Dean Foods > 100 Farmer/8 Staaten + Chapter 11 am 12.11.2019, $4,99 seit 2009, Fremont Okt. 2019 $450 Mio.+, 157,4 Mio. Hähnchen, Aldi ~1960, Trader Joe's 1979, ~2.800 Filialen, M&S-Klage April 2021, Consumer Reports 25–30 %.
- Neu in den letzten Wochen eingebaut: Alamance-Rückruf (Nov. 2026), Keurig-Urteil (Sept./Okt. 2026), PLMA-Zahlen 11.11.2026.

## 3. Recht (keine Rechtsberatung – Sorgfaltsprüfung)
- [x] Vorwürfe zugeschrieben und als Behauptung („claiming“, „alleged“, „reportedly“); Gegenpositionen genannt (Keurig bestreitet, Costco bestreitet, 2022-Klage abgewiesen, Vergleich ohne Bedingungen); Dean Foods nannte selbst sinkenden Konsum.
- [x] Meinung gekennzeichnet („In our view“, Szene 70). „Store brands are not a scam“ (fair, beide Seiten).
- [x] Keine echten Fotos realer Personen, keine realistischen KI-Gesichter realer Personen; 3D-Figuren gesichtslos, „RECONSTRUCTION“ beschriftet. KI-Personen nur als anonyme Arbeiter/Kunden in neutralem Zusammenhang.
- [x] Keine Logos (auch nicht im Thumbnail, Packungen mit leeren Etiketten); Markennamen nur beschreibend. Thumbnail „KIRKLAND / THE $90B SECRET“ = Kirkland-Umsatz ~$90 Mrd. (Costco), das Video belegt das „Geheimnis“ (vertrauliche Hersteller).

## 4. Lizenzen
| Material | Quelle | Lizenz |
|---|---|---|
| Stimme | ElevenLabs v4 über Higgsfield (Alistair) | Higgsfield-Nutzungsrechte |
| Szenen-, Karten- und Hero-Bilder | Higgsfield gpt_image_2_6 (99) | Higgsfield-Nutzungsrechte |
| 3D (aerial_kirkland1995, brand_room1995, waffle_line, milk_plant2018) | Blender, eigene Modelle + Poly Haven | CC0 |
| Motion-Clips (13) | engine/motion (Remotion), eigene Grafik | eigen |
| Musik | assets/music (Goldsmith-Bibliothek) | eigen |
| Sounds | sound-library / assets/sfx | CC0 / Laurins Nachweise |
| Pixabay-Videos 187954, 43628, 45358, 388379, 10447, 18528, 18080, 199788, 4315, 165148, 1735 | pixabay.com | Pixabay Content License |
- KI-Bilder wirken teils wie echte Orte (Gerichtsgebäude, Fabriken, Supermärkte) → beim Upload „Veränderte oder synthetische Inhalte: Ja“ empfohlen.

## 5. Kosten
Higgsfield-Guthaben vor dem Lauf 1.641,4, danach 1.513,3 (−128). Eigene Erzeugung ≈ 79 Credits (Stimme ElevenLabs v4 ≈ 54, 99 Bilder ≈ 25). **Über der 45-Credit-Grenze aus HANDWERK.md** – Hauptkosten ist ElevenLabs v4 (Pflicht-Stimme). Rest der Differenz vermutlich parallele Läufe anderer Kanäle.
