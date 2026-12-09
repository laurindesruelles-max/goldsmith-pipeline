"""Erzeugt bilddrehbuch.json aus scenes.json + spec.json (Satz/Teilsatz -> Bild-Ereignis)."""
import json, re
D = "/home/claude/goldsmith-pipeline/videos/009-families/"
sc = json.load(open(D+"scenes.json")); sp = json.load(open(D+"spec.json"))
KIND = {"typed":"Ort und Datum tippen","pop":"Polaroid anpinnen","words":"Roter Faden","chain":"Roter Faden","stamp":"Stempel",
        "counter":"Zahl auf Papier","quote":"Beweis-Ausdruck","doc":"Textmarker","redact":"Schwärzung","split":"Vorher/Nachher",
        "earthzoom":"Earth Zoom","dio":"Rekonstruktion im Polaroid","timeline":"Zeitstrahl am Faden","calendar":"Abreißkalender",
        "bars":"Diagramm baut sich auf","endcard":"Aktenstapel (`motion` stack)","desktop":"Beweis-Ausdruck","breakdown":"Diagramm baut sich auf","quote":"Beweis-Ausdruck"}
MOT = {"flow":"Ablauf mit Fortschrittsbalken (`motion` flow)","counter":"Große Zahl (`motion` counter)","map":"Karte mit Fäden (`motion` map)","flow":"Ablauf mit Fortschrittsbalken (`motion` flow)",
       "flip":"Akte dreht sich um (`motion` flip)","grid":"Raster (`motion` grid)","cipher":"Verschlüsselung (`motion` cipher)","stack":"Aktenstapel (`motion` stack)"}
BASE = ["Foto erwacht", "Lampe schwenkt", "Polaroid anpinnen", "Foto erwacht", "Wand wächst"]
OVR = {16:"Lampe schwenkt", 19:"Lampe schwenkt", 58:"Lampe schwenkt", 69:"Lampe schwenkt", 75:"Wand wächst", 1:"Verdeckte Karte", 2:"Verdeckte Karte", 22:"Schattenriss"}
CLIPS = json.load(open(D+"clips.json")) if __import__("os").path.exists(D+"clips.json") else {}
NUM = [("fifty-four","54"),("one point nine trillion dollars","1.9 trillion dollars"),("July second, nineteen sixty-two","July 2, 1962"),("forty-four-year-old","44-year-old"),
 ("Eight years later","8 years later"),("sixteen dollars and fifty cents","1,650 cents"),("two hundred and eighty million","280 million"),("seven hundred and thirteen billion dollars","713 billion dollars"),
 ("February third, twenty twenty-six","February 3, 2026"),("one trillion dollars","1 trillion dollars"),("forty-four percent","44 percent"),("five hundred and twenty billion dollars","520 billion dollars"),
 ("two hundred and fifty-three billion","253 billion dollars"),("two years","2 years"),("nineteen eighty-three","1983"),("ten thousand nine hundred","10,900"),("three generations","3 generations"),
 ("December twenty twenty-five","December 2025"),("Nineteen eleven","1911"),("nineteen sixty-seven","1967"),("nineteen forty-one","1941"),("two thousand eight","2008"),
 ("twenty-three billion dollars","23 billion dollars"),("three thousand","3,000"),("twenty seventeen","2017"),("nine point one billion dollars","9.1 billion dollars"),
 ("twenty twenty-four","2024"),("thirty-five point nine billion dollars","35.9 billion dollars"),("December eighth, twenty twenty-five","December 8, 2025"),
 ("sixty-five billion dollars","65 billion dollars"),("one hundred and thirty","130"),("one hundred and twenty-nine billion dollars","129 billion dollars"),
 ("September twenty twenty-five","September 2025"),("nineteen forty","1940"),("two thousand five","2005"),("twenty-one billion dollars","21 billion dollars"),
 ("one hundred and twenty-five billion dollars","125 billion dollars"),("ninety-one","91"),("one hundred and fifty-seven billion dollars","157 billion dollars"),
 ("nineteen sixty-eight","1968"),("Three strings","3 strings"),("Two to go","2 to go"),("eighteen eighty-six","1886"),("Two years later","2 years later"),("Five generations","5 generations"),
 ("thirty-nine billion dollars","39 billion dollars"),("nine inches","9 inches"),("eighteen and a half feet","18.5 feet"),("Nineteen forty-six","1946"),
 ("twenty-three point nine billion dollars","23.9 billion dollars"),("two thousand eight hundred and sixty-three","2,863"),("four hundred","400"),("seven days","7 days"),
 ("twenty-four hours","24 hours"),("twenty nineteen","2019"),("one point two billion dollars","1.2 billion dollars"),("ten thousand dollars","10,000 dollars"),
 ("one hundred thousand","100,000"),("two hundred","200"),("forty billion dollars","40 billion dollars"),("twenty twenty","2020"),("Five items","5 items"),("Five strings","5 strings"),
 ("Five families","5 families"),("one hundred years","100 years"),("Five different","5 different")]
NQ = {3:"frage:secret",45:"antwort:secret",4:"frage:sunday",65:"antwort:sunday|frage:fee",16:"frage:keep",17:"antwort:keep",19:"frage:invisible",22:"antwort:invisible",28:"frage:vet",30:"antwort:vet",36:"frage:cereal",38:"antwort:cereal",39:"frage:towels",41:"antwort:towels",50:"frage:zip",52:"antwort:zip",58:"frage:rival",64:"antwort:rival",69:"frage:problem|antwort:fee",74:"antwort:problem",76:"frage:future",79:"antwort:future",11:"frage:owner",12:"antwort:owner"}
def nq(n, j, L):
    v = NQ.get(n, "")
    parts = v.split("|")
    fr = [p for p in parts if p.startswith("frage")]; an = [p for p in parts if not p.startswith("frage")]
    if j == 0 and fr: return fr[0]
    if j == L-1 and an: return an[0]
    return ""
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
                      "neugier": nq(n, j, len(cs)), "kapitel":kap, "szene":n})
json.dump(shots, open(D+"bilddrehbuch.json","w"), indent=1, ensure_ascii=False)
print(len(shots))
