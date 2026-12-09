# Goldsmith – Lernbuch (wird bei JEDEM Video gelesen und ergänzt)

> **Seit 20.11.2026 zuerst lesen:** `HANDWERK.md` (Regeln für alle Kanäle) und `EFFEKTE.md` (Handschrift und erlaubte Effekte dieses Kanals, von Laurin abgenommen). Bei Widerspruch gelten diese beiden Dateien.


Ziel: Jedes Video ist besser als das letzte – Schnitt, Spannung, Sound, Thumbnail.

## Feste Regeln aus Laurins Feedback
- **LÄNGE: JEDES Video MUSS über 8 Minuten lang sein (ganz wichtig, Laurin 15.11.2026).** Ziel 9–10 Min. Vor dem Rendern Gesamtdauer aus timing.json prüfen; liegt sie unter 8:30, Szenen/Kapitel ergänzen.
- **Pflicht-Ende**: Kommentar-Frage + „Subscribe and hit the bell“ (Kommentar-Feld, Subscribe-Button, Glocke im Bild).
- Keine rot/blauen 3D-Figuren oder Mannequins, keine reine Diashow. Viele Bewegungsgrafiken, Effekte auf jedem Element. AUSNAHME (Laurin 16.11.2026): Miniaturfiguren in den 3D-Dioramen (Modelleisenbahn-Look, gedeckte echte Farben, klein im Bild) sind ausdrücklich gewünscht.
- Daten und Orte immer als Schreibmaschinentext mit mechanischem Tastatursound (assets/sfx/key0-7, Lautstärke Faktor 0.75 – vorher zu leise/zu laut).
- Schlagwörter und andere Text-Einblendungen (pop, words, brands, chain-Labels) bekommen den Klick "text_click" (Gain 0.42; seit 17.11. Laurins eigener Sound aus seinem Effekt-Paket, vorher Meisterwerk-Klick) statt slap (Laurin 17.11.2026). Einzelner Tastenanschlag wurde getestet und abgelehnt („hört sich nicht gut an“). Stempel, Polaroids und Zettel behalten ihre eigenen Sounds.
- Musik muss spannend sein (ElevenLabs-Tracks, nie selbst synthetisiert). Pro Kapitel passender Track (spec "music").
- Spannung braucht Pausen: nach jeder großen Enthüllung 0,8–1,5 s Stille (spec "beats"), Musik taucht ab, dann Hit.
- Thumbnail: Hero-Stil, EIN großes Motiv, 2 Zeilen, Zahl oder Frage zum Geld des Zuschauers. Text auf Preisschild mittig (tag xy "auto").
- **Thumbnail-Standard (Laurin 29.11.2026, „super“ zu Cargill-Variante B):** Zeile 1 = Firmen-/Themenname (weiß), Zeile 2 gelb „THE $… SECRET“ mit der größten belegten Zahl aus dem Video (z. B. „THE $164B SECRET“). Motiv rechts: Alltagsprodukte, die an roten Fäden hängen (z. B. Einkaufswagen mit Burger/Schokolade/Salz), links dunkler Leerraum. Schrift darf das Motiv nicht berühren (maxw verkleinern). Vorlage: videos/006-cargill/thumb.json.
- Sound sparsam (15.11.): Kapitel bekommt genau EINEN Hit auf der Karte – kein Riser davor, kein Pausen-Hit in den 4 s davor. Kein Whoosh bei Text-Pops oder normalen Schnitten; Whoosh nur noch bei großen Vollbild-Effekten (leise). Text-Pops nur leiser Slap.

## Echte Quellen (Laurin 16.11.2026: „echte Fakten, echte Artikel, echte Bilder – nur was erlaubt ist“)
- Pro Video 6–12 echte Belege einbauen: Archivfotos (`photo`), echte Dokument-Auszüge (`doc` mit wörtlichem Zitat + `source`), echte Überschriften als kurzes Zitat (`news` + `source`), Diagramme aus echten Zahlen (`chart` + `source`). Regeln: engine/sources.py. Bildnachweise in die Beschreibung. Im Zweifel weglassen.

## Schnitt & Spannung nach VANTAGE-Vorbild (Laurin 16.11.2026, Referenz: VANTAGE „The FBI's Most Wanted Man Worked for the FBI“)
- **Ein Satz = ein Bild**: Skript so schreiben, dass jeder Satz ein konkretes, zeigbares Detail hat (Telefon, Zettel an der Tür, Aufzuganzeige, Akte). Das Bild zeigt genau das, was gerade gesagt wird. Shots 2–7 s.
- **Trichter-Hook**: groß → klein (Karte → Stadt → Gebäude → Fenster → Detail). Dafür der Earth Zoom.
- **Ruhige Kamera, Bewegung im Bild**: lieber Licht flackert, Auto fährt vor, Figur geht – statt wilder Kamerafahrten. Harte Schnitte.
- **Rhythmus**: Spannung → Atempause mit Akte/Dokument → Spannung. Vor jeder großen Enthüllung kurz Stille (beats).
- **Staub im Gegenlicht** nur in Innenräumen/Archiv/Werkstatt mit Lichtstrahl (Fenster, Lampe) – nicht in hellen Außenszenen. Wenige, langsame Partikel.
- **3D-Dosierung**: 1 Earth Zoom (Hook) + 2–4 Polaroid-Zooms an Wendepunkten ≈ 10–15 % der Laufzeit. Der Rest bleibt Ermittlungsakte.
- **Sound in 3D-Szenen**: KEIN Rausch-/Wind-Teppich (Laurin 16.11.: Rauschen gefiel nicht). Nur Geräusche zu dem, was man sieht (Auto fährt vor = Autogeräusch, eher leise), automatisch nach Entfernung/Stereo. Bibliothek: assets/sfx/SOUNDS.md. Tastatursound bleibt unverändert (Laurin 16.11.: „mein Tastatursound bleibt ganz normal“).
- **Sound-Herkunft absichern** (Laurin 17.11.): Jeder Sound, der nicht CC0 ist, bekommt in sound-library/_herkunft/ einen Nachweis (Link, Kanal, Lizenzangabe, Datum, Originaldatei). Kamera-Auslöser `shutter` = Laurins Wahl (YouTube „No Copyright“-Pack, Klick 4). Sound-Plan: UI-Sounds einmalig von Laurin wählen lassen, Szenengeräusche aus Profi-Bibliothek (Sonniss) automatisch.
- **Sound-Änderung bestätigen** (Laurin 17.11.): Nach jedem neuen/getauschten Sound den gewählten Sound selbst (nur die Audiodatei) zum Gegenhören schicken – keinen Bild-Clip.
- **Effekt `desktop` freigegeben** (Laurin 17.11.): Ermittler-PC, Mauszeiger klickt Fallakte an (mouse_click), Fenster mit Szenenbild + getippten Fakten + Stempel. Einsetzen, wenn eine Akte/ein Dokument/ein Leak „geöffnet“ wird – ca. 1× pro Video.
- **Preisschild-Sound** (Laurin 17.11.): Wenn ein Preis/Preisschild/Preisangabe aufploppt (wie die Brillen-Preisschilder im Luxottica-Video) → `price_tag` (Lautstärke 0.55), kurz nach dem Erscheinen (+0.06 s).

## Effekt-Kandidaten (Showreel 15.11.2026, engine/effects_showreel.py)
Parallax-3D, Dokument-Zoom + Textmarker, Schwärzung aufdecken, animiertes Diagramm, Landkarte mit Routen, Vorher/Nachher-Splitscreen, Übergänge (Film Burn, Glitch, Paper Wipe), Zeitungs-Wirbel. Status: von Laurin ALLE 8 freigegeben (15.11.2026) und in engine/effects.py eingebaut. Pro Video 4–7 dieser Vollbild-Effekte einsetzen, jeden Typ höchstens 2×, passend zum Inhalt (Kursverlust → chart, Enthüllung eines Namens → redact, internes Dokument/Zitat aus Akten → doc, Lieferkette/Orte → route, Wandel → split, Übernahme/Skandal → news, emotionale Schlüsselszene → parallax). Übergänge laufen automatisch an Schnitten.
Neue Sounds in assets/sfx: highlighter, paper_tear, glitch, film_projector, coins, heartbeat, flash, sub_drop.

## Musikbibliothek (assets/music)
| Datei | Stimmung | Wofür |
|---|---|---|
| music_tension.mp3 | angespannte Ermittlung | Cold Open, Standard |
| suspense_pulse.mp3 | dunkel, pulsierend, tickend | Konflikt-/Kriegskapitel, Gerichtsfälle |
| epic_empire.mp3 | episch, Trommeln, Bläser | Aufstieg, Übernahmen, „The giant gets bigger“ |
| emotional_piano.mp3 | Klavier, melancholisch | Herkunftsgeschichte, Tod, Niedergang, Verdict |
Neue Tracks ergänzen, wenn Wiederholung auffällt (ca. 17 Credits / 120 s).

## Dramaturgie-Checkliste pro Video
- [ ] Hook (Szene 1–6) mit Wendung („It isn't.“) + Pause danach; Thema + Thumbnail-Motiv in 0–5 s, Hook ≤ 40 s (Hook-Regeln unten)
- [ ] Titel-Reveal mit Riser → Braam
- [ ] 3–6 beats insgesamt (nicht mehr – sonst zäh)
- [ ] Musikwechsel an Kapitelgrenzen passend zur Stimmung
- [ ] Jede Szene 1–3 Overlay-Elemente; Zahlen als counter, Daten/Orte als typed
- [ ] Stills vor dem Rendern prüfen (Überlappungen: typed-Box + quote nicht gleichzeitig)

## Auswertung (ab 48 h nach Veröffentlichung)
Bei jedem Lauf: Statistiken der letzten 1–2 veröffentlichten Videos holen (vidiq_video_stats / vidiq_channel_analytics: Aufrufe, Klickrate, durchschnittliche Wiedergabedauer, Absprungstellen falls verfügbar) und hier unter „Video-Log“ eintragen + 1–3 konkrete Konsequenzen für das nächste Video.

## Technik-Hinweise
- Automatischer Lauf am 15.11. scheiterte am privaten Repo → Repo ist jetzt öffentlich, Tastatursounds liegen extern (setup_workdir.sh lädt sie).
- Higgsfield: max. ~6 gleichzeitige Jobs je Typ, sonst 429 → in 6er-Batches arbeiten.

## Video-Log
| # | Video | Datum | Thumbnail | Ergebnis | Erkenntnis |
|---|---|---|---|---|---|
| 009 | Walmart, M&M's, Ziploc: The Families Who Own America | Entwurf 09.12.2026, geplant 11.12. 17:00 (noch nicht freigegeben) | Hero „AMERICA'S FAMILIES / THE $1.9T SECRET“ (Einkaufswagen an roten Fäden), Varianten Puppenspieler-Hand und „5 FAMILIES / WHO OWNS YOUR CART?“ | (noch offen) | Ausreißer-Thema (1,6 Mio. Aufrufe bei 12,6 Tsd. Abos) als „Einkaufswagen-Akte“, 5 Familien. 79 Szenen, 11:26. 4 neue 3D-Szenen (Rogers 1962 Luft + Laden, Küche Tacoma 1911, Dwarf Grill 1946), 11 Pixabay-Clips, 10 Motion-Clips. earshot launch-grade 22/23, 0 major; Gemini 2× PREMIUM. |
| 008 | FRAM, Autolite, TRICO: The $9 Billion Collapse | Entwurf 06.12.2026, geplant 08.12. 17:00 (noch nicht freigegeben) | Hero „FRAM & AUTOLITE / THE $9B SECRET“ (Ölfilter, Zündkerze, Wischerblatt an roten Fäden vor Rechnungsstapel), Varianten „YOUR OIL FILTER“ und „FIRST BRANDS / WHO PULLED THE STRINGS?“ | (noch offen) | Firma-hinter als Krimi „Folge der Rechnung“ (8.976 $ → 463.734 $). 76 Szenen, 12:13. 4 neue 3D-Szenen (Cleveland-Abstieg + Finanzbüro, Ersatzteil-Rampe, Filterlinie wird stillgelegt), 13 Pixabay-Clips, 12 Motion-Clips. earshot launch-grade 22/23, 0 major; Gemini PREMIUM (Anfang) / OK (Mitte). |
| 007 | Who Secretly Makes Kirkland, Great Value and Aldi Brands? | veröffentlicht 04.12.2026 21:35 (ygf0QNnacv4; Freigabe kam erst nach 17:00 → sofort statt geplant) | Hero „KIRKLAND / THE $90B SECRET“ (Karton mit halb abgezogenem Etikett + leerem Preisschild), Varianten „STORE BRANDS / THE $283B SECRET“ (Packungen an roten Fäden) und „KIRKLAND / WHO MAKES IT?“ | (noch offen) | Firma-hinter als „Rückruf-Spur“ (eine Fabrik, viele Etiketten). 75 Szenen, 11:53. 4 neue 3D-Szenen (Kirkland 1995 Luft + Besprechungsraum, Waffel-Linie, Milchwerk 2018), 11 Pixabay-Clips, 13 Motion-Clips. earshot launch-grade 22/23, 0 major; Gemini 2× PREMIUM. Hook zu lang (53 s). |
| 006 | Cargill: The Secret Family Company That Feeds the World | Entwurf 29.11.2026, geplant 01.12. 17:00 (noch nicht freigegeben) | Hero „CARGILL / WHO FEEDS YOU?“ (Puppenspieler-Hand mit Burger, Schokolade, Salz), Varianten „THE $164B SECRET“ (Einkaufswagen) und „21 BILLIONAIRES“ | (noch offen) | Erstes Firma-hinter-Video nach dem Wissenswert-Muster mit Hook ≤ 40 s. 75 Szenen, 11:16. 4 neue 3D-Szenen (Prärie 1865 + Lager, Kontor 1909, Getreidehafen 1972), 11 Pixabay-Clips, 12 Motion-Clips. earshot 0 major nach Titel-Boost, Gemini 2× PREMIUM. |
| 005 | Megaspeed: The Company Behind Nvidia's Spy Scandal | eingeplant 27.11.2026 17:00 (eVUzDzq2mWk) | Hero „NVIDIA CHIPS / WHERE DID THEY GO?“ (Karton voller Chips, Etikett „$7.5B TO ???“), Variante B „MEGASPEED / THE CHIP PIPELINE“ | (noch offen) | Erstes News-als-Doku-Video mit Wissenswert-Bausteinen (Kaltstart Datum+Ort, Eskalationstreppe, 3 Szenarien). 71 Szenen, 12:30. 14 Pixabay-Clips im Polaroid (engine/clip_polaroid.py), 4 neue 3D-Szenen (Johor-Campus, Rechenzentrum, Fracht-Rampe, Taipeh-Bar), 11 motion-Clips. |
| 004 | How GTA 5 Became a 13-Year Money Machine | Entwurf 22.11.2026, geplant 23.11. 17:00 | Hero „GTA 5 / 13 YEARS. / STILL PRINTING.“ (Druckerpresse mit Spielhülle), Variante B „STILL PAYING?“ | (noch offen) | Erstes Video mit ElevenLabs v4 (Alistair) statt seed_audio. 72 Szenen, 10:44. 3 neue 3D-Szenen (Edinburgh 2013, Kartentisch-Studio, Programmierer-Zimmer), Polaroids ohne Tilt-Shift. earshot launch-grade 0 major. |
| 002 | Why Luxury Brands Burn Their Own Clothes | 17.11.2026 (S3GMEPAgqas) | Hero „THEY BURNED £28.6 MILLION“ | (noch offen) | Erstes Video mit allen Effekten, Kapitelmusik und Pausen. Länge ~8 Min (kürzer als 001). Thumbnail-Heroes mit Handtaschen ähneln echten Designermodellen (Birkin/Chanel) → solche Motive meiden. Neu hochgeladen mit ruhigerem Sound (1 Kapitel-Hit, kaum Whoosh). |
| 001 | The Company That Secretly Owns Your Glasses | 15.11.2026 | Hero A „YOU PAY 20X MORE?“ | (noch offen) | Pilot. Musik war nur 1 Track in Schleife; keine Pausen. Ab 002: Kapitel-Musik + beats. |

## Video 003 – GTA 6 (16.11.2026, Veröffentlichung 19.11.)
- Faktencheck-Agent kam nicht zurück → nicht warten, riskante Szenen selbst gegen Primärquellen prüfen (Transkript, SEC, Gericht) bevor sie vertont werden.
- Zitate nur nach wörtlicher Prüfung im Transkript; im Zweifel umschreiben statt zitieren.
- Keine „Fantasie-Kurven“ für Einzelwerte (Anteil, Quartalsrückgang) → counter statt chart.
- Master-Mix kann 0,0 dBFS Spitze haben → Upload-Kopie immer mit loudnorm I=-14:TP=-1.5.
- Thumbnail: Thema („GTA 6“) muss im Bild stehen; nur als eigener Text, nie Logo. Laurin mag Miami-Neon-Look ohne Glow hinter der Schrift.
- Warte-Schleifen nie mit `pgrep -f "<muster>"` in `sh -c` (findet sich selbst).
- effects.py-Änderungen vor dem Lauf in v3 kopieren und importieren (endcard-Bug: SOUNDS vor Definition benutzt).

## Feedback Laurin zu 003 v1 (16.11.) → Regeln ab jetzt
- KEINE Anfangsmusik / kein music_tension mehr (zu anstrengend). Musik ab Kapitel 1.
- KEIN weißer Wipe-Balken; Übergänge selten (TRANS in effects.py).
- Bass-Hit (braam/boom) NUR bei Kapitelkarten.
- Nie nur Standbild + Zoom: Standard ist 2.5D-Parallaxe (engine/depth25d.py, Depth Anything V2 ONNX, kostenlos),
  Atmosphäre per spec "atmo" (rain/dust) + "flicker", zweites Bild N_b.png pro Szene (jeder 2. Schnitt),
  Schnitte auch an Kommas bei langen Einstellungen, animierte Daten-Grafiken (engine/graphics.py: bars, breakdown, timeline, flow).
- Bildwelt abwechseln: nicht alles „dunkler Schreibtisch mit Lampe“ – Straßen, Städte, Studios, Gericht, Börse, Neon.
- Laurin will lieber kostenlose Lösungen statt KI-Videoclips (Kling ~7,5 Credits/Clip nur nach Rückfrage).
- Musik (16.11.): Laurin will Krimi-Stil. Gut: crime_archive (True-Crime-Klavier, Cello, Tick-Puls), suspense_pulse, epic_empire, emotional_piano; ok: crime_pulse, night_intro. NICHT: music_tension (gelöscht), Film-Noir-Jazz, Military/Lobby-Synth. Neue Tracks per elevenlabs_music_v2_5 (~22 Credits/150 s), auf -15,7 LUFS normalisieren.
- 16.11. abends: Laurin will Bewegung IM Bild, aber kostenlos → engine/cinemagraph.py (Licht pulsiert/flackert, Glow atmet,
  nasse Böden schimmern, Lichtstrahlen aus Lampen, ziehender Nebel, Glanzlicht über Geld, Handyblitze, Scheinwerfer-Schwenk).
  spec "fx": {"N": ["wet","flash","cars","money","screens","fog","cold"]}. Fallende Geld-Partikel sahen billig aus → ersetzt durch Glanzlicht.
- Jede Einstellung eigenes Bild: N, N_b, N_c, N_d (shot_key in part2.py). gpt_image_2_6 kostet nur 0,25 Credits/Bild → ruhig viele Bilder.
- Bereits bezahlte KI-Clips liegen in work/vid/<key>.mp4 und werden automatisch statt des Standbilds benutzt.
- KI-Videoclips (Seedance 2.0 Mini 720p 5 s = 5 Credits) hat Laurin für ganze Videos abgelehnt (zu teuer).
- Musik-Dramaturgie (Laurin 16.11.): nie 2–3 Min. derselbe Track. Jedes Kapitel eigener Track (spec "music" pro Kapitel,
  bei langen Kapiteln Wechsel in der Mitte), vor jedem Wechsel ausblenden + 0,5 s Stille, neuer Track setzt mit der Kapitelkarte ein.
  Bewusste Musikpausen an starken Aussagen: spec "music_rests": {"N": [start_offset, dauer]}. Kapitelkarte steht 4,4 s (CARD_T).
- Vollbild-Effekte, deren Anker < 1 s nach Szenenstart liegt, starten bei 0 (kein Aufblitzen des Grundbilds, Laurin 17.11.).
- Reinzoomen braucht Sound (Laurin 17.11.): Earth-Zoom = riser + whoosh beim Durchstoßen + whoosh in den Raum; Polaroid-Zoom = shutter + whoosh.
- Musik (Laurin 17.11.): KEINE neuen Tracks pro Video erzeugen – nur die feste Bibliothek in assets/music nutzen. Neue Tracks nur, wenn Laurin es ausdrücklich verlangt (kostet Credits).
- Echtes Videomaterial: Pixabay statt Pexels (Pexels vergibt derzeit keine API-Schlüssel). engine/stock.py, Schlüssel nur zur Laufzeit (PIXABAY_KEY), bei Laurin erfragen.
- Sound-Test 17.11. (UI-Blips, Whooshes, Zähl-Sound aus SFXMint) hat Laurin ALLE abgelehnt („sehr schlecht“) -> verworfen, alte Sounds bleiben.
  Diagramm-Sound: 17.11. zuerst zip bestätigt, danach paper_slide, ENDGÜLTIG diagram_whoosh (Laurins kurzer Whoosh, 17.11.) -> bars/breakdown/flow = diagram_whoosh.
- Effekte freigegeben: phone (Push-Nachricht auf Handy), calendar (Abreißkalender). NICHT freigegeben: kinetic, ticker, spot, Lichtleck (nur auf Wunsch).
- engine/demo_mix.py: schneller Probe-Mix einzelner Szenen (Stimme + Sounds + Musik) ohne Gesamt-Mix.
- Sound-Auswahl Mixkit (17.11.): Kartenpunkt-Variante 3 „Cinematic whoosh deep impact“ = zoom_deep_impact für den Zoom von der Karte in die 3D-Animation. Zahl zählt hoch: bisherigen Sound (tick) BEHALTEN. Weitere Wahl folgt.
  Neue Sound-Quelle: Mixkit (mixkit.co/free-sound-effects/<kategorie>/, Vorschau-MP3 unter assets.mixkit.co; Lizenz: kommerziell + YouTube ok, keine Namensnennung). Laurin wählt immer selbst aus Hörproben (3 Varianten je Situation).
- Weitere Wahl 17.11.: Geld = money_clink (Mixkit „Clinking coins“, ersetzt coins), Kalenderblatt = page_turn (Mixkit „Page turn single“).
  Abgelehnt: alle 3 Mixkit-Varianten für Diagramm, Textwort, Handy-Nachricht. ERLEDIGT 17.11.: Diagramm = zip (bestätigt), Textwort = text_click, Handy = phone_notify, Kurs-Grafik = data_loading (alle von Laurin).
- Handy-Nachricht (phone) = phone_notify (Laurins eigener Notification-Sound, 17.11.). Schlagwörter = text_click (Laurins Klick). Laurin hat ein Paket mit ~1000 Effekten und schickt gezielt Sounds.
- Zeitung (news) = news_spin (Laurins Sound) statt whoosh; Blitz + Stempel bleiben (17.11.).
- Endkarte: Kommentarfeld schiebt sich mit paper_slide rein (Laurins Sound); Frage tippt sich mit Tastatursound ein (SOUNDFN endcard), restliche Endkarten-Sounds bleiben (17.11.).
- Musik an Kapitelkarten (Laurin 17.11., ENDGÜLTIG 3. Fassung): alte Musik bricht genau beim Bass-Hit der Kapitelkarte ab (Karte +0,6 s, 40 ms Blende), Karte steht ohne Musik, neuer Track beginnt 4 s nach Kapitelbeginn leise (25 %) und wird über 2,5 s normal laut (mix_full.py CARD_CUT/CARD_IN/CARD_FI). Wechsel mitten im Kapitel wie bisher.
- Earth-Zoom (Laurin 17.11.): Kartenphase A_DUR 5,1 s statt 2,6 s, Zoom gleichmäßig langsamer über die ganze Länge des neuen Risers zoom_riser (Höhepunkt beim Durchstoßen, dann zoom_deep_impact). Szenen mit earthzoom brauchen ~2,5 s mehr Platz.
- Landkarte (route) + Earth-Zoom: Pins mit pin_pop (Laurins Pop-Sound, 17.11.), Ortsnamen tippen sich mit Tastatursound ein (SOUNDFN route); zip für die Linie bleibt.
- Musik ist kanal-eigen (Laurin 17.11.): die Krimi-Bibliothek assets/music gehört nur Goldsmith, nie an andere Kanäle geben; sound-library = nur Geräusche.
- EFFEKTE PRO KANAL (Laurin 17.11., ersetzt die frühere gemeinsame Bibliothek): sound-library/ ist nur noch Goldsmiths Bibliothek. Neue Goldsmith-Sounds von Laurin dorthin + Zeile in sound-library/README.md. Andere Kanäle (Meisterwerk, Unterbau, Denkmuster …) haben eigene Effekte in ihrem Repo und binden sound-library nicht ein.
- **Update (Laurin 19.11.2026): Gemeinsame Sound-Bibliothek für alle Kanäle** – zusätzlich zu diesem Ordner dürfen alle Effekte aus `laurindesruelles-max/sound-bibliothek` genutzt werden, gefiltert nach dem Stilprofil des Kanals (README dort, `sk.py find … --channel <kanal>`). Musik bleibt kanal-eigen. Die Regel vom 17.11. („nur eigene Effekte“) gilt damit nicht mehr.
- Sound-Durchgang 17.11. abgeschlossen: Laurin hat alle Effekte angehört. Unverändert bestätigt: Kapitelkarte (braam+boom), Stempel, Vorher/Nachher, Abreißkalender, Übergänge, Polaroid-Zoom, Desktop-Grafik, Zahl zählt hoch (tick).
- Zeitleiste (timeline): je Termin text_click (derselbe Klick wie bei Schlagwörtern, Laurin 17.11.); Pin-Sound und Tastatur abgelehnt.
- Schwärzung (redact): je Balken paper_slide (Laurin 17.11.), sub_drop beim Namen bleibt.
- Textmarker in der Akte (doc) = marker_stroke / marker_stroke2 (Laurins eigene Aufnahme, 17.11.) statt highlighter.
- Kurs-Grafik (chart) = data_loading (Laurins Data-Loading-Sound) während die Linie läuft + sub_drop bei der Zahl; Herzschlag und Ticks entfernt (17.11.).
- phone-Effekt: Benachrichtigungs-Box wächst jetzt mit dem Text (vorher lief der Text unten raus).

## Musik-Feinschliff mit audiokit (Laurin 18.11.2026)
vidIQ-Auswertung 18.11.: auch bei Goldsmith läuft die Musik pro Kapitel lange gleich und bleibt vor Enthüllungen auf einem Plateau. Deshalb in engine/mix_full.py (Sounds bleiben UNVERÄNDERT – Laurins Goldsmith-Sounds sind die Qualitäts-Referenz):
- Kapitel-Tracks > 75 s springen alle ~65 s auf eine andere, spannendere Stelle desselben Tracks (Charakter bleibt).
- Vor jeder bewussten Musikpause (spec "music_rests") 3 s Crescendo (+3,5 dB) in die Stille. Mehr music_rests an echten Enthüllungen setzen.
- Endkontrolle (Lautheit, Abstand Musik/Stimme) → build/ton_bericht.txt. Abschalten: GOLDSMITH_AK=0.

## Hook-Regeln (Laurin 19.11.2026 – gilt ab dem nächsten Video)
Grundlage: Auswertung erfolgreicher Ausreißer-Videos in allen 5 Nischen (vidIQ), Hook-Studie mit über 4.000 Hooks aus Videos mit über 1 Mio. Aufrufen, Aprilynne Alters Intro-Formel. Es gibt keinen einzelnen besten Hook-Typ – aber alle erfolgreichen Hooks haben diesen Aufbau:
1. **Thema in 0–5 s gesagt UND gezeigt** – genau das, was Titel und Thumbnail versprechen; das Thumbnail-Motiv ist im ersten Bild zu sehen. Kein Datum, kein Logo, keine Vorrede als erster Satz.
2. **Offene Frage / Rätsel spätestens bei 10–15 s.** Die Antwort kommt frühestens im letzten Drittel.
3. **Konkretes Versprechen vor Hook-Ende** (was man am Ende weiß, wie viele Punkte, wer dahintersteckt).
4. **Bestes Material zuerst:** die stärkste Animation / das stärkste Bild gehört in den Hook.
5. **Kurz:** Hook-Länge siehe Kanal-Regel unten. Kontext erst danach, nicht vorne stapeln.
6. **Rehook:** Jedes Kapitel endet mit einer neuen offenen Frage.

**Prüfung vor dem Rendern** (in qa.md eintragen): Sekunde, ab der das Thema klar ist (≤ 5), Sekunde der offenen Frage (≤ 15), Versprechen ja/nein, Hook-Länge (Wörter ÷ 2,4 = Sekunden).
**Nach 48 h:** Retention bei 30 s per vidIQ (audience_retention) ins Video-Log. Ziel ≥ 70 %. Unter 50 % → beim nächsten Video den Alternativ-Typ unten nehmen.
**Goldsmith-Hook:** **Provokante Behauptung mit „you“ + Frage** („Think politicians run America? Think again.“) → Wendung („It isn't.“) → konkretes Versprechen (Countdown oder „By the end, you'll know who …“). Firma/Thema aus dem Titel und das Thumbnail-Motiv in den ersten 5 s – der Earth Zoom darf erst danach kommen. **Länge ≤ 40 s.** (Luxottica: nur noch ~33 % nach 30 s – Thema kam zu spät.)

## Video 004 – GTA 5 (21./22.11.2026)
- Auswertung (vidIQ 21.11.): Luxottica 35 Aufrufe (6 Tage), Luxury Bonfire 3, GTA 6 4 Aufrufe nach 2 Tagen → der Kanal bekommt noch kaum Impressionen. Konsequenz: Suchbegriff im Titel nach vorn („GTA 5“), Thema als erste Zeile im Thumbnail; Retention-Daten erst bei mehr Aufrufen aussagekräftig.
- Stimme: `elevenlabs_v4` mit `dialogue=[{text, voice_type: preset, voice_id: Alistair}]` funktioniert (HANDWERK: nur ElevenLabs). Higgsfield erlaubt max. 8 gleichzeitige Jobs; einzelne Jobs bleiben manchmal ewig „queued“ → nach ~3 Min. neu einreichen.
- Faktencheck VOR dem Einsprechen hat 1 echten Fehler (Sensor-Tower-Zahl ≠ „Tag 1“) und 8 Ungenauigkeiten gefunden – nie überspringen.
- KI-Bilder bei Aussagen über echte Personen (Interview, Podcast) dürfen KEINE realistischen Gesichter zeigen, sonst wirken sie wie die genannte Person → Prompts „no people, no faces“.
- Rechenzeit: 2 Kerne. Blender (FAST=1, ~470 Frames) parallel zu part2 kostet ~30 Min. extra; Szenen rendern ~1 h. Bei Bedarf 3D zuerst rendern.
- YouTube-Beschreibung max. 5.000 Bytes (nicht Zeichen) – Quellenliste kürzen. Nach draft_update mit neuer media wird publishAt zurückgesetzt → danach publishAt erneut setzen und prüfen.
- earshot: `HF_HUB_DISABLE_XET=1` nötig, sonst scheitert der Modell-Download. Ende-Stille: Bild auf Tonlänge kürzen. „Lautestes 3-s-Fenster“ zu flach → Titelkarten-Treffer anheben.
- Engine: `part2.fmt` zeigt jetzt so viele Nachkommastellen wie der Zielwert (6.66 statt 6.7); `breakdown` hat `pre`/`suf` (Prozent-Anteile statt $); setup_workdir.sh kopiert kein music_tension.mp3 mehr (gelöscht).
- Noch nicht in der Engine: die neuen Effekte aus EFFEKTE.md (Akte wird zugeschoben, Wand wächst, Lampe schwenkt) – nur Stilprobe vorhanden. Nächster Schritt: in part2/effects einbauen.

## Erzähl-Bausteine nach Wissenswert-Vorbild (Laurin 22.11.2026, gilt ab dem nächsten Video)
Referenz: Wissenswert „Wie eine Spionin den größten CEO der Welt ruinierte“ (372 Tsd. Aufrufe in 2 Tagen, ~2× Kanalschnitt). Laurin: „hat richtig Spaß gemacht, viele echte Clips“.
- **Kaltstart als Szene mit Datum + Ort:** „Es ist der 6. Juni 2024. Taipeh, eine Bar …“ – Datum und Ort eingetippt (Tastatur-Sound), ein konkretes Foto/Moment als Anker. Keine Erklärung vor der Szene.
- **Eskalationstreppe im Hook:** 3–4 Stufen, jede größer als die vorige (Affäre → Spionage → Präsident informiert → Weltwirtschaft). Danach ein Versprechen in 3 Teilen („wie …, wie …, warum …“).
- **Anker-Foto als Rahmen:** Das Foto vom Anfang hängt als Polaroid an der Pinnwand und kommt am Ende verändert zurück („Dieses Foto zeigte nicht nur … es zeigte den Anfang …“).
- **Hauptfigur kurz menschlich machen:** nach dem Hook 60–90 s Herkunft/Aufstieg der Hauptperson, dann zurück zum Fall.
- **Fun-Facts als Würze:** alle 2–3 Min. ein überraschendes, belegtes Detail (z. B. Lederjacke für 900.000 $ versteigert, Firmenname aus dem Lateinischen). Nie unbelegt.
- **Zeitleiste mit echten Daten:** jede Wendung bekommt ein Datum im Bild (Bild-Drehbuch: exakt).
- **Schluss mit 3 Szenarien** (pessimistisch / optimistisch / dazwischen) als Akten-Abschluss, dann Kommentar-Frage („Welches Szenario glaubt ihr?“) + Glocke.
- **Echte Clips: mindestens 1 pro Minute**, immer in der Akten-Welt (Polaroid wird lebendig, alter Röhrenfernseher/Monitor auf dem Schreibtisch, Filmstreifen an der Wand). Quellen nur: Pixabay (`engine/stock.py`), Wikimedia Commons-Videos mit PD/CC0/CC BY/CC BY-SA, gemeinfreies US-Regierungsmaterial (`engine/sources.py`). **Nie** Nachrichtensender-Ausschnitte, Keynote-Mitschnitte oder YouTube-Videos anderer (Strike-/Monetarisierungsrisiko). Jede Clip-Lizenz in `qa.md` + Beschreibung.
- Bei Nachrichten-Themen, die große Kanäle schon gemacht haben: eigener Blickwinkel statt Nacherzählung.

- **2D-Motion-Graphics (23.11.2026):** Laurin fand die ANOM-Stilprobe (viel 2D-Animation, wenige 3D-Szenen, Bildwechsel alle 2–4 s) „richtig krass … genau so sollte ein Video aussehen“. Als **Erweiterung** (nichts überschreiben, echte Fakten/Quellen/Clips bleiben) gibt es jetzt das spec-Kind `motion` (engine/motion_fx.py). Gemini-Casting 23.11.: Pop-Sounds im Raster klangen billig → Papier-Slides; Zähler-Ticks leiser; Enthüllung (flip) und Verschlüsselung PREMIUM.

## Video 005 – Megaspeed (25.11.2026)
- Auswertung (vidIQ 25.11.): GTA 5 nach 2 Tagen 12 Aufrufe, GTA 6 4, Luxottica 35 → Impressionen weiter minimal. Konsequenz: großes News-Thema mit hoher Suchnachfrage (Nvidia) und Suchbegriff im Titel vorn.
- Faktencheck VOR dem Einsprechen fand 4 echte Fehler, darunter eine **brandneue Regeländerung** (BIS-Regel 16.11.2026 zu Remote-Zugriff) → bei News-Themen immer nach Änderungen der letzten 10 Tage fragen lassen.
- Zwei Kapitelkarten direkt hintereinander (Titel + Kapitel 1) = doppelter braam in 3 s → Titelkarte und Kapitel 1 nie in benachbarten Szenen.
- earshot „loudest 3 s above integrated“ war 1,9 LU (major) → mix_full.py hebt jetzt die erste Kapitelkarte 3,2 s um +4,5 dB an (TITLE_BOOST=0 schaltet ab).
- Upload-Kopie: bei > 12 Min reicht 3150k nicht (313 MB) → 2850k. Lautheit per Gain (+1,6 dB) + alimiter 0.84 statt loudnorm: −14,0 LUFS, −1,0 dBTP.
- Speicher: 2 part2-Prozesse + Blender/Remotion → OOM-Kills (Exit 137). Renderer in Schleife mit Neustart laufen lassen (/tmp-Runner prüft fehlende build/sN.mp4).
- Echte Clips: engine/clip_polaroid.py setzt jeden Pixabay-Clip als angepinntes Polaroid auf die Pinnwand (Laurin-Regel „immer in der Akten-Welt“).
- Freesound-Suche nach Server-Brummen lieferte nur Rausch-Teppiche → abgenommene Sounds behalten.
- Gemini-Casting: text_click in schneller Folge (Szene 7, words) und Stempel „RE-ENTRY BARRED“ wurden als etwas laut/stock empfunden → Laurin fragen, ob die Lautstärke angepasst werden soll (abgenommene Sounds nicht eigenmächtig geändert).

## Video 006 – Cargill (29.11.2026)
- Auswertung (vidIQ 29.11.): Megaspeed 10 Aufrufe nach 2 Tagen, GTA 5 16, Luxottica 36 → Impressionen weiter minimal; Thema mit großem Ausreißer-Beleg gewählt (Konkurrenz 238 Tsd. Aufrufe bei 2,1 Tsd. Abos), Suchbegriff „Cargill“ im Titel vorn und im Thumbnail.
- Themenwahl-Fallback: Laurin hat nicht geantwortet → nach 2 h Thema 1. Das vorgemerkte Thema (Megaspeed) war schon produziert; die geplante Aufgabe darf in einem automatischen Lauf nicht selbst geändert werden → Laurin um Entfernen des Absatzes gebeten.
- Faktencheck VOR dem Einsprechen fand 2 echte Fehler (Sikes „outsider“, Brasilien-Klage „this May“) und eine fehlende große Wendung (DOJ-Strafermittlung April 2026) → neue Szene 62. Immer nach „Was fehlt?“ fragen, nicht nur „Stimmt das?“.
- Bilddrehbuch-Prüfer liest Beträge wie „2.25“ als Uhrzeit → im Drehbuch „2,250,000“ schreiben. Spannungslöcher entstehen, wenn eine Antwort fällt, bevor die nächste Frage offen ist → Fragen überlappend setzen (nächste Frage 1–2 Szenen vor der Antwort).
- Wikimedia Commons war in dieser Sitzung gesperrt (Proxy 403) → keine Archivfotos; vorher Domain-Freigabe prüfen.
- Bild-/Ton-Jobs: Prompt-Listen gzip+base64 in die Higgsfield-Sandbox legen und per `{"ref":"sandbox:~/…#/b0"}` einreichen (spart Tokens). 16 Bildjobs parallel liefen ohne 429.
- 2 part2-Renderer mit 7 GB RAM: mehrere OOM-Kills, Runner-Schleife nach 4 Versuchen beendet → bei Bedarf Runner neu starten; Remotion/Blender vorher beenden.
- earshot: lautestes 3-s-Fenster nur 2,8 LU trotz TITLE_BOOST → zusätzlich +4 dB auf die Titelkarte; Lautheit per Gain + alimiter 0.70 (AAC-Überschwinger) → −14,1 LUFS, −1,2 dBTP, 0 major.
- vidiq_video_upload mit localFile geht aus der Sandbox nicht → Higgsfield media_upload (PUT braucht Header `If-None-Match: *`) → cloudfront-URL an vidIQ.

## Video 007 – Store Brands (02.12.2026)
- Auswertung (vidIQ 02.12.): Megaspeed 11 Aufrufe nach 5 Tagen, Cargill 10 Aufrufe + 2 Kommentare nach 1 Tag, GTA 5 16 → Impressionen weiter minimal. Konsequenz: stärkster Suchbegriff (Kirkland, Great Value, Aldi) vorn im Titel und als Thumbnail-Zeile 1; Thema aus Ausreißer-Beleg (Channel 4 „Supermarket Own-Brands“ 83×, „Who Really Makes Kirkland Tools“ 32×).
- Themenwahl-Fallback wieder ausgelöst (keine Antwort in 2 h → Thema 1). Vorgemerkter Megaspeed-Absatz steht noch im Prompt der Aufgabe → Laurin erneut gebeten, ihn zu entfernen.
- **Hook zu lang (53 s bis Titelkarte, Regel ≤ 40 s):** Datum + Kettenliste + Marktgröße vor dem Versprechen gestapelt. Nächstes Mal max. 4 Hook-Szenen / ~95 Wörter, Marktgröße erst nach dem Titel.
- Faktencheck VOR dem Einsprechen fand 4 echte Fehler (Keurig-Urteil „main claims“, „last fiscal year“, Aldi-Zigaretten „company itself tells“, PLMA $35 Mrd. unbelegt) und 2 neue Wendungen (Kirkland-Sahne-Rückruf nennt Hersteller Alamance Foods, zweites Walmart-Milchwerk) → wieder bewährt.
- Kosten: ElevenLabs v4 kostete ~54 Credits für 1.600 Wörter → das Video liegt mit ~79 Credits über der 45-Credit-Grenze. Bilder nur für Einstellungen erzeugen, die nicht von Vollbild-Effekten/Clips verdeckt sind (Liste per part2 SHOTS + spec berechnen) → 99 statt ~130 Bilder.
- part2 lädt immer `img/N.png`, auch wenn Szene N ganz von Effekten/Clips verdeckt ist → Platzhalter anlegen (Clip-Standbild bzw. N_b kopieren), sonst cv2-Absturz.
- Engine-Fixes: `timeline` zeigte „LAUNCH“ unter jedem ok-Termin → Label nur am letzten ok-Termin, Text per `"final"`; neue Art `"open"` (weder durchgestrichen noch Label). Remotion-`counter` mit Präfix „~$“ rendert ab 2 s ein Kachel-Bild → Präfix nur „$“, „approx.“ in die Caption. Aerial-Szene: Landfläche verdeckte den See (Box zu groß) – Flächen nie überlappen lassen.
- Pixabay „supermarket“ (21117) zeigt russische Schilder + viele Gesichter → passt nicht unter US-Fakten, raus. Clips immer auf Ort/Kontext prüfen, nicht nur auf Logos.
- Abgeschnittene Zeile in `doc` (lange Namenszeile) erst auf dem qa-Kontaktbogen gesehen → Szene neu rendern und per ffmpeg-overlay in die Upload-Kopie einsetzen (spart den 25-Min.-Gesamtmix).
- Gemini-Hinweise (nicht umgesetzt, abgenommene Sounds): Scroll-/Daten-Sound bei Zahl-Einblendung etwas mittig/laut, Sub-Treffer bei Insolvenz leicht matschig; Foley (Gefriertür) im Kaltstart wäre ein Plus.

## Video 008 – First Brands (06.12.2026)
- Auswertung (vidIQ 06.12.): Store Brands 84 Aufrufe nach 1,5 Tagen (bisher bestes Video), Cargill 32, Megaspeed 14 → Markennamen als Suchbegriffe vorn im Titel wirken → Titel „FRAM, Autolite, TRICO: …“. Auf dem Kanal ist außerdem „Jensen Huang's 11 Days“ (L300WxLBh6o, 05.12.) erschienen, das nicht im Repo-Log steht.
- Themenwahl-Fallback zum dritten Mal (keine Antwort in 2 h → Thema 1). Megaspeed-Absatz steht weiter im Prompt der Aufgabe.
- Faktencheck VOR dem Einsprechen: 1 echter Fehler (nur EIN Ex-Manager hatte vor der Anklage gestanden) + 9 zu starke Formulierungen (z. B. „sold for“ statt „passed off as worth“, Vorwürfe aus Zivilklagen als Tatsache) → bei Strafverfahren jede Aktionsbeschreibung einer Quelle zuordnen („prosecutors say“, „investors allege“, „according to the examiner“).
- Rechenzeit: Blender FAST=1 brauchte beim Luftbild mit Hochhäusern ~30 s/Frame (nicht 4,4) → 3D sofort nach dem Skript starten, Frames knapp planen (dio-Clips dürfen 0,65x verlangsamt werden: Szene 10 s → 130 Frames reichen). Ganzes Video: Ton → fertiger Mix ~4 h.
- Bild-/Ton-Ergebnisse ohne jobs_wait laden: engine/resolve_results.py (HEAD-Probe auf hf_<datum>_<hhmmss>_<job>.<ext>); Startzeit des Fensters VOR der Abgabe wählen, sonst „MISSING“.
- Engine-Fix: `doc` zoomte auf x=0.56 → linker Textrand bei Zoom 2x abgeschnitten → 0.5. `chain`-Labels mit „→“ werden abgeschnitten (Pfeil fehlt in Special Elite) → kurze pops nutzen.
- part2 braucht img/N.png auch für ganz verdeckte Szenen → Platzhalter (Nachbarbild) automatisch anlegen; split/parallax-Bilder (N, N_b, N_fg) gehören NICHT zur „need“-Liste → extra erzeugen.
- earshot critique braucht torch/transformers/librosa: PyTorch-Index ist gesperrt (Proxy 403) → `pip install torch transformers librosa` direkt von PyPI.
- Shell: `while read …; do python3 …; done < liste` – Befehle in der Schleife mit `</dev/null` aufrufen, sonst schlucken sie den Rest der Liste.
- Hook wieder 44 s (5 Szenen, 103 Wörter) – Regel ≤ 40 s: nächstes Mal 4 Szenen / ≤ 90 Wörter.
- Gemini-Hinweise (abgenommene Sounds nicht geändert, Laurin fragen): Zähl-Tick „dünn/digital“, ein Übergangs-Whoosh in Kap. 3 etwas laut, Tastatur/Papier im Hook etwas „hot“.

## Video 009 – Families (09.12.2026)
- Auswertung (vidIQ 09.12.): Store Brands 99 Aufrufe (bestes Video), Luxottica 38, Cargill 32, Megaspeed 16; „Jensen Huang's 11 Days“ nur 2 Aufrufe nach 4 Tagen → News ohne Markennamen floppt, Markennamen im Titel vorn bleiben Pflicht. 008 First Brands ist noch nicht veröffentlicht (Entwurf).
- Themenwahl: Laurin antwortete nach dem 2-h-Fallback mit Thema 3 → mitten in der Produktion von Thema 1 umgestellt (nur Recherche verloren). Fallback-Erinnerung erst feuern lassen, aber bei Antwort sofort wechseln.
- **Remotion-Kachelbilder:** counter- und flip-Clips hatten zufällige 3×3-Kachel-Frames (auch ohne „~$“) → Ursache concurrency 2. render.mjs nutzt jetzt standardmäßig concurrency 1 (MCONC=2 nur zum Testen). Clips nach dem Build stichprobenartig ansehen (Frames bei 1,5/3/4,5 s).
- flip mit "dur":"scene" braucht "len" (z. B. 7.0), sonst endet der 4-s-Clip mitten in der Enthüllung.
- Bild-Drehbuch: Spannungslöcher am Kapitelende → mk_bilddrehbuch.py kann jetzt „antwort:x|frage:y“ in einer Szene (Antwort am Ende, neue Frage am Anfang). Beträge wie „16.50“ werden als Uhrzeit gelesen → „1,650 cents“.
- Pixabay: nach ~13 Downloads in kurzer Zeit 429 → 3 s Pause zwischen Downloads, sonst später erneut. Clips mit Kindern/Grillspießen passten nicht → raus.
- earshot „loudest 3 s“ wieder zu niedrig (2,4 LU) trotz TITLE_BOOST → +4 dB auf Titelkarte in der Upload-Kopie (Bildspur kopiert) → 4,0 LU, launch-grade.
- Rendering: 79 Szenen mit 2 Prozessen ~1 h 50 min (keine OOM-Kills, Blender vorher fertig).
