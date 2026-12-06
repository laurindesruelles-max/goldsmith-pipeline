"""Erzeugt bilddrehbuch.json aus scenes.json + spec.json (Satz/Teilsatz -> Bild-Ereignis)."""
import json, re
D = "/home/claude/goldsmith-pipeline/videos/008-first-brands/"
sc = json.load(open(D+"scenes.json")); sp = json.load(open(D+"spec.json"))
KIND = {"typed":"Ort und Datum tippen","pop":"Polaroid anpinnen","words":"Roter Faden","chain":"Roter Faden","stamp":"Stempel",
        "counter":"Zahl auf Papier","quote":"Beweis-Ausdruck","doc":"Textmarker","redact":"Schwärzung","split":"Vorher/Nachher",
        "earthzoom":"Earth Zoom","dio":"Rekonstruktion im Polaroid","timeline":"Zeitstrahl am Faden","calendar":"Abreißkalender",
        "bars":"Diagramm baut sich auf","endcard":"Aktenstapel (`motion` stack)","desktop":"Beweis-Ausdruck","breakdown":"Diagramm baut sich auf","quote":"Beweis-Ausdruck"}
MOT = {"flow":"Ablauf mit Fortschrittsbalken (`motion` flow)","counter":"Große Zahl (`motion` counter)","map":"Karte mit Fäden (`motion` map)","flow":"Ablauf mit Fortschrittsbalken (`motion` flow)",
       "flip":"Akte dreht sich um (`motion` flip)","grid":"Raster (`motion` grid)","cipher":"Verschlüsselung (`motion` cipher)","stack":"Aktenstapel (`motion` stack)"}
BASE = ["Foto erwacht", "Lampe schwenkt", "Polaroid anpinnen", "Foto erwacht", "Wand wächst"]
OVR = {12:"Lampe schwenkt", 23:"Lampe schwenkt", 37:"Schattenriss", 68:"Lampe schwenkt", 72:"Wand wächst", 1:"Verdeckte Karte", 3:"Lupe"}
CLIPS = json.load(open(D+"clips.json")) if __import__("os").path.exists(D+"clips.json") else {}
NUM = [("twenty twenty-five","2025"),("twelve million dollars","12 million dollars"),("nine billion dollars","9 billion dollars"),("less than nine thousand dollars","less than 9,000 dollars"),
 ("four hundred and sixty-three thousand, seven hundred and thirty-four dollars","463,734 dollars"),("four hundred and sixty-three thousand","463,000 dollars"),("September fifteenth","September 15"),
 ("seven hundred and fifteen million dollars","715 million dollars"),("two weeks","2 weeks"),("nineteen sixty-four","1964"),("twenty thirteen","2013"),("twenty fourteen","2014"),
 ("twenty fifteen","2015"),("twenty twenty-one","2021"),("twenty nineteen","2019"),("three hundred and six million dollars","306 million dollars"),("August eighteenth, twenty twenty","August 18, 2020"),
 ("a dollar seventy-five","175 cents"),("twenty twenty-four","2024"),("five billion dollars","5 billion dollars"),("twenty-six thousand","26,000"),
 ("eight thousand, nine hundred and seventy-six dollars and twenty-four cents","8,976.24 dollars"),("seventeen thousand, eight hundred and twenty-six dollars","17,826 dollars"),("Three days","3 days"),
 ("two point seven billion dollars","2.7 billion dollars"),("July","July"),("two billion dollars","2 billion dollars"),("seven hundred and twenty million dollars","720 million dollars"),("thirty-six","36"),
 ("seventeen exotic cars","17 exotic cars"),("five hundred thousand dollar","500,000 dollar"),("three million dollars","3 million dollars"),("eighteen point seven five million dollars","18,750,000 dollars"),
 ("September twenty-eighth","September 28"),("two point three billion dollars","2.3 billion dollars"),("five hundred million dollars","500 million dollars"),("eighty percent","80 percent"),
 ("twenty twenty-six","2026"),("October thirteenth","October 13"),("January twenty-ninth","January 29"),("nine counts","9 counts"),("fifty million dollars","50 million dollars"),
 ("twenty-five million dollars","25 million dollars"),("thirty-eight","38"),("four thousand","4,000"),("Seventeen plants","17 plants"),("three pension plans","3 pension plans"),
 ("one thousand six hundred and thirty","1,630"),("two hundred and forty-five million dollars","245 million dollars"),("August twenty-fourth","August 24"),("February ninth, twenty twenty-seven","February 9, 2027"),
 ("about nine other","about 9 other")]
NQ = {3:"frage:invoice",30:"antwort:invoice",5:"frage:paid",44:"antwort:paid",23:"frage:pay",26:"antwort:pay",36:"frage:inventory",39:"antwort:inventory",43:"frage:collapse",53:"antwort:collapse",51:"frage:parts",62:"antwort:parts",61:"frage:fair",70:"antwort:fair",71:"frage:end",75:"antwort:end",10:"frage:why",22:"antwort:why",11:"frage:man",13:"antwort:man"}
def chunks(vo):
    out = []
    for s in re.split(r"(?<=[.?!])\s+", vo):
        w = s.split()
        if len(w) <= 13: out.append(s); continue
        parts = re.split(r"(?<=,)\s+", s); cur = ""
        for p in parts:
            if cur and len((cur+" "+p).split()) > 12: out.append(cur); cur = p
            else: cur = (cur+" "+p).strip()
        if cur: out.append(cur)
    res = []
    for c in out:  # harte Grenze 14 Woerter
        w = c.split()
        while len(w) > 14: res.append(" ".join(w[:11])); w = w[11:]
        res.append(" ".join(w))
    return res
shots = []; bi = 0; kap = 0
for s in sc:
    n = s["n"]; els = sp["scenes"].get(str(n), []); used = set()
    if str(n) in sp["chapters"]:
        kap += 1
        shots.append({"satz":"", "sek":4.4, "zeigt":f"Akte rutscht über den Tisch, Deckblatt zeigt {sp['chapters'][str(n)][1]}", "animation":"Akte wird zugeschoben",
                      "inhalt":["erklaerung"], "genauigkeit":"schema", "neugier":"", "kapitel":kap})
    cs = chunks(s["vo"])
    for j, c in enumerate(cs):
        anim = None; zeigt = None
        for k, e in enumerate(els):
            if k in used: continue
            if e[1] in c:
                used.add(k)
                anim = MOT[e[2]["comp"]] if e[0] == "motion" else KIND.get(e[0], "Polaroid anpinnen")
                if e[0] == "pop" and n in OVR: anim = OVR[n]
                zeigt = f"Im Bild erscheint {anim} mit Inhalt {json.dumps(e[2], ensure_ascii=False)[:120]}"
                break
        if anim is None:
            if f"{n}:{j}" in CLIPS: anim = "Foto erwacht"; zeigt = "Echter Clip im Polaroid an der Pinnwand: " + CLIPS[f"{n}:{j}"]
            else:
                anim = OVR.get(n) or BASE[bi % len(BASE)]; bi += 1
                v = s["vis_all"][min(j, len(s["vis_all"])-1)].split(",")[0]
                zeigt = f"2,5D-Bild mit Tiefe: {v}"
        satz = c
        for a, b in NUM: satz = satz.replace(a, b)
        hard = bool(re.search(r"\d", satz)) or any(x in c.lower() for x in ("january","february","march","may","june","august","september","october","november","december"))
        inh = ["zeit"] if re.search(r"\b(19|20)\d\d\b", satz) else []
        if re.search(r"\d", satz): inh.append("zahl")
        if not inh: inh = ["geschehen"] if anim not in BASE else ["erklaerung"]
        gen = "exakt" if hard or anim in MOT.values() or anim in ("Stempel","Beweis-Ausdruck","Textmarker") else "schema"
        if anim in ("Lampe schwenkt","Wand wächst") and not hard: gen = "stimmung"; inh = ["gefuehl"]
        shots.append({"satz":satz, "zeigt":zeigt, "animation":anim, "inhalt":inh, "genauigkeit":gen,
                      "neugier": (NQ.get(n, "") if (j == 0 if NQ.get(n,"").startswith("frage") else j == len(cs)-1) else ""), "kapitel":kap, "szene":n})
json.dump(shots, open(D+"bilddrehbuch.json","w"), indent=1, ensure_ascii=False)
print(len(shots))
