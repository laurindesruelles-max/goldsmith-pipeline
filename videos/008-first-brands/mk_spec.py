import json, os
D = "/home/claude/goldsmith-pipeline/videos/008-first-brands/"
G=[222,188,104]; R=[220,40,45]
sc = {
 1: [["words","The oil filter",[["OIL FILTER.","oil filter"],["SPARK PLUGS.","spark plugs"],["WIPER BLADES.","wiper blades"]]],["pop","One company","ONE COMPANY.",R]],
 2: [["bars","twelve million",{"title":"FIRST BRANDS · BANKRUPTCY FILING, SEPT 2025","items":[["CASH",0.012,"$12M"],["LIABILITIES",9,"$9B+"]],"hl":0,"source":"U.S. ATTORNEY SDNY, JAN 2026","dur":"scene"}]],
 3: [["pop","less than nine thousand","REAL INVOICE: $8,976.24"],["pop","four hundred and sixty-three","PASSED OFF AS: $463,734.92",R]],
 4: [["typed","federal fraud trial",["FEDERAL FRAUD TRIAL","MANHATTAN · FEB 2027"]],["pop","He denies everything","HE DENIES EVERYTHING.",G]],
 5: [["words","how the money",[["HOW THE MONEY MOVED.","how the money"],["WHO GOT PAID.","who got paid"],["WHAT HAPPENS TO YOUR PARTS.","the parts in your garage"]]]],
 7: [["earthzoom","September fifteenth",{"map":"oh_map.png","pin":[0.5,0.5],"label":["CLEVELAND, OHIO","SEPT 15, 2025"],"aerial":"dio/aerial","room":"dio/office","dur":"scene","post":{"blur":0,"focus":0.5},"post_aerial":{"blur":0}}]],
 8: [["pop","doesn't","PAYMENT: NOT SENT.",R]],
 9: [["dio","For years",{"clip":"dio/dock","caption":"PARTS WAREHOUSE · RECONSTRUCTION","stamp":"","dur":"scene","post":{"blur":0}}]],
 10: [["pop","Jefferies","PER JEFFERIES, OCT 7, 2025"],["pop","stopped arriving","THE MONEY STOPPED.",R]],
 11: [["motion","One of its funds",{"comp":"counter","props":{"label":"POINT BONITA FUND · EXPOSURE","value":715,"prefix":"$","suffix":" M","caption":"FIRST BRANDS INVOICES (JEFFERIES)","items":"docs"},"dur":4.5}],["pop","Within two weeks","13 DAYS LATER: BANKRUPT.",R]],
 12: [["pop","Patrick James","PATRICK JAMES.",G]],
 13: [["motion","He was born",{"comp":"map","props":{"label":"PATRICK JAMES","title":"KUALA LUMPUR → OHIO","view":"world","pins":[{"lonlat":[101.69,3.14],"label":"KUALA LUMPUR · 1964"},{"lonlat":[-81.94,40.81],"label":"WOOSTER, OHIO"}],"threads":"chain"},"dur":"scene"}]],
 14: [["pop","Fun fact","FUN FACT: HE RAN THE CAMPUS BAR.",G],["pop","invested in stocks","STUDENT STOCK CLUB."]],
 15: [["pop","lawsuits","LAWSUITS."],["pop","settled","SEVERAL SETTLED."]],
 16: [["typed","In twenty thirteen",["2013","CROWNE GROUP"]],["pop","Lots of them","BUY. BUY. BUY.",R]],
 17: [["typed","In twenty fourteen",["2014","TRICO · WIPERS"]],["pop","Jefferies","FINANCING: JEFFERIES."]],
 18: [["typed","twenty fifteen",["2015","GREENSILL CAPITAL"]],["pop","collapsed","GREENSILL: COLLAPSED 2021.",R]],
 19: [["typed","In twenty nineteen",["2019","FRAM + AUTOLITE"]],["counter","three hundred and six",["$",306,"M","FRAM DEAL (COURT EXAMINER)"]]],
 20: [["typed","On August eighteenth",["AUGUST 18, 2020","FIRST BRANDS GROUP"]],["chain","Raybestos",[["RAYBESTOS","Raybestos"],["CHAMPION LABS","Champion Laboratories"]]]],
 21: [["counter","a dollar seventy-five",["$",1.75,"","PER SHARE · HORIZON GLOBAL (2023)"]]],
 22: [["motion","By twenty twenty-four",{"comp":"counter","props":{"label":"FIRST BRANDS · 2024","value":5,"prefix":"$","suffix":" BN+","caption":"YEARLY SALES · ~26,000 EMPLOYEES","items":"money"},"dur":"scene"}]],
 23: [["pop","almost nobody","NOBODY KNEW THE NAME."],["pop","How do you pay","HOW DO YOU PAY FOR IT?",R]],
 24: [["pop","An invoice","AN INVOICE.",G]],
 25: [["calendar","might not pay",{"pages":["DAY 1","DAY 90","DAY 180"],"last":"STILL UNPAID"}]],
 26: [["motion","So companies sell",{"comp":"flow","props":{"label":"FACTORING · HOW IT WORKS","steps":["Invoice","Sold","Cash today"],"packet":"doc","nodes":[{"label":"FIRST BRANDS","icon":"factory"},{"label":"FINANCE FIRM","icon":"bank"},{"label":"CASH NOW","icon":"money"}]},"dur":5.5}],["pop","perfectly legal","PERFECTLY LEGAL.",G]],
 27: [["motion","Jefferies said",{"comp":"grid","props":{"label":"WHO OWED THE MONEY","icon":"store","value":5,"suffix":"","caption":"BLUE-CHIP RETAILERS (JEFFERIES)","n":20,"hot":5},"dur":5.5}],["pop","What could go wrong","WHAT COULD GO WRONG?",R]],
 28: [["counter","eight thousand",["$",8976.24,"","ONE REAL INVOICE (PROSECUTORS)"]]],
 29: [["counter","seventeen thousand",["$",17826.26,"","SOLD TO LENDER 1 AS"]]],
 30: [["motion","Three days later",{"comp":"flip","props":{"teaser":"Three days later ...","front":{"title":"$8,976.24","icon":"doc"},"back":{"title":"$463,734.92","sub":"SOLD TO LENDER 2 AS (ALLEGED)"},"at":2.0},"dur":"scene"}]],
 31: [["stamp","Three prices","SOLD TWICE"]],
 32: [["motion","Instead, they allege",{"comp":"flow","props":{"label":"WHO HELD THE CASH? (ALLEGED)","steps":["Retailer pays","First Brands collects","Fund in the dark"],"packet":"money","nodes":[{"label":"RETAILER","icon":"store"},{"label":"FIRST BRANDS","icon":"factory"},{"label":"FUND","icon":"bank"}],"branch":{"after":1,"label":"COLLECTED","icon":"lock","text":"HIDDEN"}},"dur":"scene"}]],
 33: [["counter","two point seven billion",["$",2.7,"B","FAKE RECEIVABLES (PROSECUTORS)"]]],
 34: [["typed","Supply-chain finance",["CHANNEL 2","SUPPLY-CHAIN FINANCE"]]],
 35: [["pop","round trips","“ROUND TRIPS.”",R],["quote","getting out of control",["“Getting out","of control.”","EXECUTIVE, 2021 (PER PROSECUTORS)"]]],
 36: [["typed","July twenty twenty-five",["JULY 2025","“NO OFF-BALANCE-SHEET FINANCING”"]],["counter","about two billion",["~$",2,"B","EXISTED (PROSECUTORS)"]]],
 37: [["pop","inventory","INVENTORY.",G]],
 38: [["redact","entities wholly owned",{"top":"WHO OWNED THE BUYERS?  ·  U.S. ATTORNEY SDNY, JAN 2026","name":"PATRICK JAMES","bottom":"ENTITIES WHOLLY OWNED BY HIM (ALLEGED)","dur":"scene"}]],
 39: [["split","But the goods",{"left_img":"39","right_img":"39_b","left":"LENDER A","right":"LENDER B","left_sub":"SAME GOODS","right_sub":"ALREADY PLEDGED (ALLEGED)","dur":"scene"}]],
 40: [["doc","The FBI",{"title":"FBI NEW YORK  —  JAN 29, 2026","lines":["FBI New York:","","\"These executives","allegedly inflated","invoices, double- and","triple- pledged","collateral ...\""],"hl":[3,4,5,6],"source":"U.S. ATTORNEY SDNY, 29 JAN 2026","dur":"scene"}]],
 41: [["stamp","Ponzi","“PONZI”"]],
 42: [["desktop","bridge files",{"files":["BRIDGE_FILE_01","BRIDGE_FILE_02","TARGETS"],"open":0,"title":"“BRIDGE FILES” · PER INDICTMENT","lines":["REAL NUMBERS","INTO ADJUSTED NUMBERS","TO HIT TARGETS","(ALLEGED)"],"stamp":"ALLEGED","dur":"scene"}]],
 43: [["pop","Stephen Graham","EX-CFO STEPHEN GRAHAM: GUILTY PLEA.",G],["quote","false and misleading",["“...contained false and","misleading information.”","STEPHEN GRAHAM · MARCH 2026"]]],
 44: [["motion","about seven hundred",{"comp":"grid","props":{"label":"TRANSFERS TO JAMES OR HIS ENTITIES","icon":"money","value":720,"prefix":"$","suffix":"M","caption":"36 TRANSFERS · 2021–2025 (EXAMINER)","n":36,"hot":36},"dur":"scene"}]],
 45: [["quote","liquidity generating",["“A liquidity generating and","value extracting enterprise.”","COURT EXAMINER · APRIL 2026"]],["pop","Fun fact","FUN FACT: THE EXAMINER RAN OUT OF BUDGET.",G]],
 46: [["words","seventeen exotic cars",[["17 EXOTIC CARS.","seventeen exotic cars"],["$500K PRIVATE CHEF.","private chef"],["$3M TOWNHOUSE RENT.","in rent"]]]],
 47: [["parallax","In twenty twenty-one",{"dur":"scene"}],["typed","the Hamptons",["THE HAMPTONS · 2021","$18.75 MILLION"]]],
 48: [["stamp","None of this","NOT PROVEN"]],
 49: [["calendar","Back to September",{"pages":["SEPT 15, 2025","SEPT 22, 2025","SEPT 28, 2025"],"last":"BANKRUPTCY"}]],
 50: [["typed","Houston, Texas",["HOUSTON, TEXAS","CHAPTER 11"]],["pop","twelve million dollars in cash","CASH: $12 MILLION.",R]],
 51: [["pop","vanished","“VANISHED.”",R],["pop","not a finding","A CLAIM, NOT A FINDING."]],
 52: [["bars","UBS funds",{"title":"EXPOSED TO FIRST BRANDS","items":[["JEFFERIES FUND",715,"$715M"],["UBS FUNDS",500,"$500M+"]],"hl":0,"source":"JEFFERIES / UBS, OCT 2025","dur":5.5}],["pop","It shut down","RAISTONE: SHUT DOWN.",R]],
 53: [["typed","On October thirteenth",["OCTOBER 13, 2025","CEO RESIGNS"]],["pop","sued its own founder","COMPANY v. FOUNDER.",R]],
 54: [["typed","On January twenty-ninth",["JANUARY 29, 2026","INDICTMENT UNSEALED"]],["motion","his brother Edward",{"comp":"map","props":{"label":"UNITED STATES v. JAMES","title":"OHIO → MANHATTAN","view":[-78,41,1600],"pins":[{"lonlat":[-81.69,41.5],"label":"ARRESTS · OHIO"},{"lonlat":[-74.0,40.71],"label":"SDNY · MANHATTAN"}],"threads":"chain"},"dur":"scene"}]],
 55: [["quote","obtained billions",["“Billions for First Brands —","and millions for themselves.”","U.S. ATTORNEY JAY CLAYTON"]]],
 56: [["counter","nine counts",["",9," COUNTS","PATRICK JAMES · INDICTMENT"]],["stamp","up to life","UP TO LIFE"]],
 57: [["motion","One former executive",{"comp":"stack","props":{"label":"GUILTY PLEAS","cards":[["JAN 26, 2026","Peter Brumbergs · SVP finance"],["MAR 2, 2026","Stephen Graham · ex-CFO"]],"symbol":"§","question":"Both now cooperate."},"dur":"scene"}]],
 58: [["pop","not guilty","NOT GUILTY.",G],["counter","fifty million",["$",50,"M","BOND · PARTLY SECURED BY HAMPTONS HOME"]]],
 59: [["pop","your car","YOUR CAR?",R]],
 60: [["dio","In January",{"clip":"dio/line","caption":"FILTER LINE · 2026 · RECONSTRUCTION","stamp":"WOUND DOWN","dur":"scene","post":{"blur":0}}]],
 61: [["pop","fire sale","FIRE SALE.",R],["counter","twenty-five million",["$",25,"M","12 BRANDS' RIGHTS + ROYALTIES"]]],
 62: [["bars","three hundred and six",{"title":"BOUGHT VS. SOLD","items":[["2019: FRAM DEAL",306,"$306M"],["2026: 12 BRANDS' RIGHTS",25,"$25M"]],"hl":1,"source":"COURT EXAMINER / COURT FILINGS","dur":"scene"}]],
 63: [["pop","Raybestos","RAYBESTOS: TO FRICTION ONE."],["pop","Centric","CENTRIC: TO MPA.",G],["typed","In April",["APRIL 2026","INDIANA · LAST 38 WORKERS"]]],
 64: [["motion","About four thousand",{"comp":"grid","props":{"label":"THE HUMAN COST","icon":"factory","value":17,"suffix":" PLANTS","caption":"CLOSED · ~4,000 JOBS GONE","n":30,"hot":17},"dur":5.0}],["pop","one thousand six hundred and thirty","1,630 PENSIONS TAKEN OVER."]],
 65: [["counter","two hundred and forty-five",["$",245,"M+","ADVISER FEES BY MARCH 2026"]]],
 66: [["typed","On August twenty-fourth",["AUGUST 24, 2026","HOUSTON · CHAPTER 7"]],["stamp","nothing left","NOTHING LEFT"]],
 67: [["pop","presumed innocent","PRESUMED INNOCENT.",G],["pop","unequivocally denies","DENIES ALL CHARGES."]],
 68: [["pop","predatory lenders","“PREDATORY LENDERS.”"],["pop","without checking","WHY DIDN'T THEY CHECK?",R]],
 69: [["motion","But it's now",{"comp":"stack","props":{"label":"THE LENDERS IN COURT","cards":[["FEB 2026","Fund investors v. Jefferies"],["MAR 2026","Western Alliance v. Jefferies"]],"symbol":"§","question":"Who should have looked?"},"dur":"scene"}]],
 70: [["split","turned on each other",{"left_img":"70","right_img":"70_b","left":"PATRICK'S LAWYERS","right":"EDWARD'S LAWYERS","left_sub":"“ED ALONE ORGANIZED”","right_sub":"“AN IRON GRIP”","dur":"scene"}]],
 71: [["timeline","The trial",{"title":"UNITED STATES v. JAMES","steps":[["JUL 13, 2026","TRIAL (FIRST DATE)","x"],["FEB 9, 2027","TRIAL","ok"]],"final":"MANHATTAN","dur":"scene"}]],
 72: [["pop","Remember the oil filter","THE OIL FILTER.",G],["pop","far less","WORTH FAR LESS.",R]],
 73: [["pop","Scenario one","SCENARIO 1: CONVICTED.",G]],
 74: [["pop","Scenario two","SCENARIO 2: ACQUITTED."]],
 75: [["pop","Scenario three","SCENARIO 3: NEVER FOUND.",R],["stamp","never found","CASE OPEN"]],
 76: [["endcard","Which scenario",{"question":"Which scenario is most likely?","dur":"scene"}]],
}
spec = {
 "chapters": {"6":["GOLDSMITH PRODUCTIONS","THE FIRST BRANDS FILE"],"12":["CHAPTER 1","THE COLLECTOR"],"24":["CHAPTER 2","THE INVOICE"],
   "37":["CHAPTER 3","THE SHADOW COMPANIES"],"49":["CHAPTER 4","THE COLLAPSE"],"59":["CHAPTER 5","YOUR PARTS"],"67":["CHAPTER 6","THE CATCH"],"72":["FINAL","THE VERDICT"]},
 "music": {"1":"crime_archive","7":"crime_trail","12":"crime_archive","18":"crime_pulse","24":"suspense_pulse","30":"crime_pulse","37":"crime_trail","43":"suspense_pulse",
           "49":"crime_pulse","54":"suspense_pulse","59":"crime_trail","63":"night_intro","67":"emotional_piano","72":"crime_archive"},
 "beats": {"1":[["One company behind them.",1.0]],"31":[["Three prices.",1.2]],"41":[["paid back old lenders.",0.9]],"66":[["nothing left to reorganize.",1.0]],"48":[["proven in court.",0.8]]},
 "music_rests": {"31":[0.0,1.8],"41":[0.0,1.6],"66":[2.0,2.0]},
 "flicker": [12,23,37,68],
 "fx": {"2":["money"],"11":["money"],"22":["money"],"33":["money"],"44":["money"],"62":["money"],"8":["screens"],"42":["screens"]},
 "atmo": {"6":"dust","12":"dust","24":"dust","37":"dust","72":"dust"},
 "scenes": {str(k): v for k, v in sc.items()},
}
if os.path.exists(D+"oh_pin.json"): spec["scenes"]["7"][0][2]["pin"] = json.load(open(D+"oh_pin.json"))
json.dump(spec, open(D+"spec.json","w"), indent=1, ensure_ascii=False)
if os.path.isdir("/home/claude/work/v3"): json.dump(spec, open("/home/claude/work/v3/spec.json","w"), indent=1, ensure_ascii=False)
S = {x["n"]: x["vo"] for x in json.load(open(D+"scenes.json"))}
bad = []
for n, els in sc.items():
    for e in els:
        if e[1] not in S[n]: bad.append((n, e[1]))
        if e[0] in ("chain", "words"):
            for _, a in e[2]:
                if a not in S[n]: bad.append((n, a))
for n, bl in spec["beats"].items():
    for b in bl:
        if b[0] not in S[int(n)]: bad.append((n, b[0]))
nm = sum(1 for v in sc.values() for e in v if e[0]=="motion")
print("ok", len(sc), "motion", nm, "bad anchors:", bad)
