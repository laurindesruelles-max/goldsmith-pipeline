"""Erzeugt bilddrehbuch.json aus scenes.json + spec.json (Satz/Teilsatz -> Bild-Ereignis)."""
import json, re
D = "/home/claude/goldsmith-pipeline/videos/006-cargill/"
sc = json.load(open(D+"scenes.json")); sp = json.load(open(D+"spec.json"))
KIND = {"typed":"Ort und Datum tippen","pop":"Polaroid anpinnen","words":"Roter Faden","chain":"Roter Faden","stamp":"Stempel",
        "counter":"Zahl auf Papier","quote":"Beweis-Ausdruck","doc":"Textmarker","redact":"Schwärzung","split":"Vorher/Nachher",
        "earthzoom":"Earth Zoom","dio":"Rekonstruktion im Polaroid","timeline":"Zeitstrahl am Faden","calendar":"Abreißkalender",
        "bars":"Diagramm baut sich auf","endcard":"Aktenstapel (`motion` stack)"}
MOT = {"counter":"Große Zahl (`motion` counter)","map":"Karte mit Fäden (`motion` map)","flow":"Ablauf mit Fortschrittsbalken (`motion` flow)",
       "flip":"Akte dreht sich um (`motion` flip)","grid":"Raster (`motion` grid)","cipher":"Verschlüsselung (`motion` cipher)","stack":"Aktenstapel (`motion` stack)"}
BASE = ["Foto erwacht", "Lampe schwenkt", "Polaroid anpinnen", "Foto erwacht", "Wand wächst"]
OVR = {13:"Schattenriss", 14:"Lampe schwenkt", 27:"Verdeckte Karte", 38:"Lampe schwenkt", 47:"Lampe schwenkt", 71:"Wand wächst", 53:"Lupe"}
CLIPS = json.load(open(D+"clips.json")) if __import__("os").path.exists(D+"clips.json") else {}
NUM = [("Eighteen sixty-five","1865"),("eighteen sixty-seven","1867"),("eighteen ninety-five","1895"),("nineteen-oh-nine","1909"),("nineteen fifteen","1915"),
       ("nineteen forty-five","1945"),("nineteen seventy-two","1972"),("nineteen seventy-three","1973"),("nineteen ninety-five","1995"),("two thousand eight","2008"),
       ("two thousand five","2005"),("twenty eleven","2011"),("twenty nineteen","2019"),("twenty twenty-one","2021"),("twenty twenty-three","2023"),
       ("twenty twenty-four","2024"),("twenty twenty-five","2025"),("a hundred and sixty-four billion dollars","164 billion dollars"),
       ("twenty-one billionaires","21 billionaires"),("Twenty-one","21"),("two point two five million dollars","2,250,000 dollars"),
       ("eighty-five percent","85 percent"),("seventy-five and ninety percent","75 and 90 percent"),("seventy countries","70 countries"),
       ("a hundred and fifty-five thousand","155,000"),("eighteen ships","18 ships"),("four towboats","4 towboats"),("three and a half thousand","3,500"),
       ("three hundred million dollars","300 million dollars"),("one million tons","1 million tons"),("eighty-eight percent","88 percent"),
       ("a hundred members","100 members"),("sixty-seven point nine billion dollars","67.9 billion dollars"),("sixty-four percent","64 percent"),
       ("twenty-four point three billion dollars","24.3 billion dollars"),("Twenty-four billion dollars","24 billion dollars"),("sixteen years","16 years"),
       ("June seventeenth","June 17"),("eight to one","8 to 1"),("a hundred and nine million reais","109 million reais"),
       ("thirty-two and a half million dollars","32.5 million dollars"),("five percent","5 percent"),("eight thousand jobs","8,000 jobs"),
       ("eight hundred and sixty-five million","865 million"),("one and a half billion","1.5 billion")]
NQ = {1:"frage:who",4:"antwort:who",3:"frage:family",15:"antwort:family",12:"frage:survive",16:"antwort:survive",14:"frage:private",47:"antwort:private",
      18:"frage:what",24:"antwort:what",31:"frage:1972",35:"antwort:1972",37:"frage:know",40:"antwort:know",46:"frage:behind",55:"antwort:behind",
      49:"frage:court",53:"antwort:court",54:"frage:forest",58:"antwort:forest",57:"frage:price",62:"antwort:price",61:"frage:cracks",66:"antwort:cracks",
      65:"frage:villain",70:"antwort:villain",69:"frage:end",74:"antwort:end"}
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
