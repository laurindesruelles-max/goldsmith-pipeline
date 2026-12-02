"""Erzeugt bilddrehbuch.json aus scenes.json + spec.json (Satz/Teilsatz -> Bild-Ereignis)."""
import json, re
D = "/home/claude/goldsmith-pipeline/videos/007-store-brands/"
sc = json.load(open(D+"scenes.json")); sp = json.load(open(D+"spec.json"))
KIND = {"typed":"Ort und Datum tippen","pop":"Polaroid anpinnen","words":"Roter Faden","chain":"Roter Faden","stamp":"Stempel",
        "counter":"Zahl auf Papier","quote":"Beweis-Ausdruck","doc":"Textmarker","redact":"Schwärzung","split":"Vorher/Nachher",
        "earthzoom":"Earth Zoom","dio":"Rekonstruktion im Polaroid","timeline":"Zeitstrahl am Faden","calendar":"Abreißkalender",
        "bars":"Diagramm baut sich auf","endcard":"Aktenstapel (`motion` stack)","desktop":"Beweis-Ausdruck","breakdown":"Diagramm baut sich auf","quote":"Beweis-Ausdruck"}
MOT = {"flow":"Ablauf mit Fortschrittsbalken (`motion` flow)","counter":"Große Zahl (`motion` counter)","map":"Karte mit Fäden (`motion` map)","flow":"Ablauf mit Fortschrittsbalken (`motion` flow)",
       "flip":"Akte dreht sich um (`motion` flip)","grid":"Raster (`motion` grid)","cipher":"Verschlüsselung (`motion` cipher)","stack":"Aktenstapel (`motion` stack)"}
BASE = ["Foto erwacht", "Lampe schwenkt", "Polaroid anpinnen", "Foto erwacht", "Wand wächst"]
OVR = {13:"Lampe schwenkt", 22:"Lampe schwenkt", 38:"Schattenriss", 59:"Lampe schwenkt", 71:"Wand wächst", 2:"Verdeckte Karte", 45:"Lupe", 70:"Lampe schwenkt"}
CLIPS = json.load(open(D+"clips.json")) if __import__("os").path.exists(D+"clips.json") else {}
NUM = [("October eighteenth, twenty twenty-four","October 18, 2024"),("two hundred and eighty-three billion dollar","283 billion dollar"),("Nineteen ninety-five","1995"),
       ("two dozen","24"),("one in four","1 in 4"),("fiscal twenty twenty-five","fiscal 2025"),("ninety billion dollars","90 billion dollars"),("nineteen ninety-three","1993"),
       ("ninety percent","90 percent"),("twelve states","12 states"),("three point four billion dollars","3.4 billion dollars"),("January twenty thirteen","January 2013"),
       ("four point nine five billion dollars","4,950 million dollars"),("eight hundred and fifty million dollars","850 million dollars"),("two years","2 years"),
       ("February twenty sixteen","February 2016"),("two point seven billion","2.7 billion dollars"),("Thirty-two plants","32 plants"),("October twenty twenty-four","October 2024"),
       ("February twenty fourteen","February 2014"),("twelve years","12 years"),("twenty twenty-seven","2027"),("February twenty twenty-six","February 2026"),
       ("two point nine billion dollars","2.9 billion dollars"),("seventy percent","70 percent"),("Autumn twenty sixteen","Autumn 2016"),("Two dozen for twenty-nine ninety-nine","24 balls for 30 dollars"),
       ("eleven of its patents","11 patents"),("twenty eighteen","2018"),("June 2018","June 2018"),("one hundred and sixty-five million dollar","165 million dollar"),
       ("December twenty twenty-five","December 2025"),("three hundred and fifty million dollars","350 million dollars"),("more than a hundred dairy farmers in eight states","100 dairy farmers in 8 states"),
       ("November twelfth, twenty nineteen","November 12, 2019"),("four ninety-nine since two thousand nine","4.99 dollars since 2009"),("October twenty nineteen","October 2019"),
       ("four hundred and fifty million dollar","450 million dollar"),("two million birds","2 million birds"),("fiscal twenty twenty-five","fiscal 2025"),
       ("a hundred and fifty-seven million","157 million"),("twenty twenty-two","2022"),("January twenty twenty-six","January 2026"),("nineteen sixty","1960"),
       ("nineteen seventy-nine","1979"),("twenty twenty-five","2025"),("ninety brands into roughly twenty-six","90 brands into 26"),("two thousand eight hundred stores","2,800 stores"),
       ("twenty twenty-one","2021"),("twenty-five to thirty percent","25 to 30 percent"),("twenty billion dollars","20 billion dollars")]
NQ = {1:"frage:who",22:"antwort:who",6:"frage:help",43:"antwort:help",26:"frage:mistake",29:"antwort:mistake",34:"frage:keurig",36:"antwort:keurig",
      42:"frage:golf",48:"antwort:golf",47:"frage:supplier",53:"antwort:supplier",52:"frage:chicken",58:"antwort:chicken",57:"frage:aldi",62:"antwort:aldi",
      61:"frage:fair",70:"antwort:fair",69:"frage:end",74:"antwort:end",14:"frage:names",18:"antwort:names"}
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
