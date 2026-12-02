import json, os
D = "/home/claude/goldsmith-pipeline/videos/007-store-brands/"
G=[222,188,104]; R=[220,40,45]
sc = {
 1: [["words","The frozen waffles",[["GREAT VALUE.","Great Value"],["GOOD & GATHER.","Good and Gather"],["BREAKFAST BEST.","Breakfast Best"]]]],
 2: [["pop","They didn't","THEY DIDN'T.",R]],
 3: [["typed","October eighteenth",["OCTOBER 18, 2024","WAFFLE RECALL · LISTERIA RISK"]],["pop","hundreds of products","500+ PRODUCTS.",R]],
 4: [["motion","Walmart",{"comp":"grid","props":{"label":"ONE SUPPLIER","icon":"store","value":6,"suffix":"","caption":"OF THE CHAINS ON THE RECALL LIST","n":24,"hot":6},"dur":"scene"}]],
 5: [["motion","Last year",{"comp":"counter","props":{"label":"U.S. STORE-BRAND SALES · 2025","value":282.8,"dec":1,"prefix":"$","suffix":" BN","caption":"A RECORD (PLMA / CIRCANA)","items":"money"},"dur":"scene"}]],
 6: [["words","who's behind",[["WHO MAKES THEM.","who's behind"],["WHY THE BIG BRANDS HELP.","why the big brands"]]]],
 8: [["earthzoom","Nineteen",{"map":"wa_map.png","pin":[0.5,0.5],"label":["KIRKLAND, WASHINGTON","1995"],"aerial":"dio/aerial","room":"dio/room","dur":"scene","post":{"blur":0,"focus":0.5},"post_aerial":{"blur":0}}]],
 9: [["pop","Signature","SIGNATURE.",G]],
 10: [["typed","about two dozen",["1995","~24 PRODUCTS"]],["breakdown","Today",{"total":100,"parts":[["STORE BRANDS",23.5,"23.5%"],["NAME BRANDS",76.5,"76.5%"]],"pre":"","suf":"%","hl":0,"note":"SHARE OF ITEMS SOLD, U.S. 2025 (PLMA)","dur":"scene"}]],
 11: [["motion","By fiscal",{"comp":"counter","props":{"label":"KIRKLAND SIGNATURE SALES · FY2025","value":90,"prefix":"$","suffix":" BN","caption":"APPROX. · COCA-COLA 2025: $47.9 BN","items":"money"},"dur":"scene"}]],
 12: [["typed","Walmart had launched",["1993","GREAT VALUE"]],["pop","more than ninety percent","ALDI: 90%+ OWN LABEL.",G]],
 13: [["pop","None of these stores","WHO OWNS THE FACTORIES?",R],["pop","never found out who","NEVER FIND OUT."]],
 15: [["desktop","When Kirkland",{"files":["RECALL_NOV_2026","KIRKLAND_SUPPLIERS","WAFFLES_2024"],"open":0,"title":"RECALL NOTICE · NOV 7, 2026","lines":["PRODUCT: KIRKLAND WHIPPED CREAM","STATES: 12","ISSUED BY: ALAMANCE FOODS","(THE ACTUAL MAKER)"],"stamp":"NAME FOUND","dur":"scene"}]],
 16: [["chain","Duracell",[["DURACELL","Duracell"],["KIMBERLY-CLARK","Kimberly-Clark"]]],["pop","Kirkland diapers","CONFIRMED BY COSTCO (CNN, 2022).",G]],
 17: [["quote","custom roasted",["“Custom","roasted by Starbucks”","OLDER KIRKLAND HOUSE BLEND BAGS"]],["pop","that line is gone","NOW: GONE.",R]],
 18: [["stamp","does not make","FALSE"]],
 20: [["doc","Manufacturers",{"title":"CNN BUSINESS  —  AUGUST 2022","lines":["Prof. Jan-Benedict Steenkamp (UNC):","","\"Manufacturers don't want it","to be known because it undermines","the power of their own brands.\""],"hl":[3,4],"source":"CNN, AUG 2022","dur":"scene"}]],
 21: [["split","If the cheap box",{"left_img":"21","right_img":"21_b","left":"STORE BRAND","right":"NAME BRAND","left_sub":"SAME MAKER?","right_sub":"WHY PAY MORE?","dur":"scene"}]],
 22: [["motion","a company most",{"comp":"flip","props":{"teaser":"Behind the store brands ...","front":{"title":"THE STORE'S OWN LABEL","icon":"store"},"back":{"title":"TREEHOUSE FOODS","sub":"OAK BROOK, ILLINOIS"},"at":2.0},"dur":"scene"}]],
 23: [["typed","TreeHouse Foods",["TREEHOUSE FOODS","OAK BROOK, ILLINOIS"]]],
 24: [["words","crackers",[["CRACKERS.","crackers"],["COFFEE.","coffee"],["BROTH.","broth"],["PICKLES.","pickles"],["WAFFLES.","and waffles"]]]],
 25: [["counter","three point four billion",["~$",3.4,"B","NET SALES PER YEAR (2024-2025)"]]],
 26: [["pop","very expensive mistake","AN EXPENSIVE MISTAKE.",R]],
 27: [["typed","In January",["JANUARY 2013","CONAGRA BUYS RALCORP"]],["counter","four point nine five",["$",4.95,"B","PURCHASE PRICE (EQUITY)"]]],
 28: [["pop","It didn't work","IT DIDN'T WORK.",R],["counter","eight hundred and fifty",["$",852,"M","WRITE-DOWNS, 2014 (FORTUNE)"]]],
 29: [["typed","In February",["FEBRUARY 2016","SOLD TO TREEHOUSE"]],["bars","two point seven billion",{"title":"RALCORP: BOUGHT VS. SOLD","items":[["2013: CONAGRA PAID",4.95,"$4.95B"],["2016: TREEHOUSE PAID",2.7,"$2.7B"]],"hl":1,"source":"CONAGRA / TREEHOUSE FILINGS","dur":"scene"}]],
 30: [["pop","one of the biggest","ONE OF THE BIGGEST.",G]],
 31: [["typed","in October",["OCTOBER 2024","SO MANY FREEZERS"]]],
 32: [["dio","The recall named",{"clip":"dio/waffle","caption":"ONE PLANT · RECONSTRUCTION","stamp":"500+ LABELS","dur":"scene","post":{"blur":0}}]],
 33: [["stamp","Many disguises","MANY DISGUISES"]],
 35: [["typed","In February",["FEBRUARY 11, 2014","TREEHOUSE v. KEURIG"]],["pop","claiming","ALLEGED: MONOPOLIZATION."]],
 36: [["timeline","twelve years later",{"title":"TREEHOUSE v. KEURIG","steps":[["FEB 2014","LAWSUIT FILED","ok"],["SEP 2026","KEY CLAIMS PROCEED","ok"],["2027?","POSSIBLE TRIAL","open"]],"final":"STILL ALIVE","dur":"scene"}]],
 37: [["typed","In February",["FEBRUARY 11, 2026","TAKEN PRIVATE"]],["counter","two point nine billion",["~$",2.9,"B","DEAL VALUE (INVESTINDUSTRIAL)"]]],
 38: [["pop","even harder to trace","EVEN HARDER TO TRACE.",R]],
 39: [["pop","very companies","THEIR OWN COMPETITORS.",R]],
 40: [["typed","A study",["TUCK SCHOOL, DARTMOUTH","GROCERY DATA · SPAIN"]],["motion","More than seventy",{"comp":"grid","props":{"label":"STORE-BRAND SUPPLIERS · SPAIN","icon":"factory","value":70,"prefix":"","suffix":"%+","caption":"ALSO MAKE NATIONAL BRANDS (TUCK, 2024)","n":20,"hot":14},"dur":"scene"}]],
 41: [["motion","Because a factory",{"comp":"flow","props":{"label":"WHY A BRAND HELPS ITS RIVAL","steps":["Idle machines","Store order","Lights on"],"packet":"doc","nodes":[{"label":"HALF-EMPTY FACTORY","icon":"factory"},{"label":"STORE-BRAND ORDER","icon":"store"},{"label":"FULL SHIFTS","icon":"money"}]},"dur":"scene"}]],
 42: [["pop","golf ball","A GOLF BALL.",G]],
 43: [["typed","Autumn",["AUTUMN 2016","KIRKLAND GOLF BALL"]],["counter","twenty-nine ninety-nine",["$",29.99,"","FOR 24 BALLS"]]],
 44: [["pop","It sold out","SOLD OUT.",G]],
 45: [["redact","Nassau Golf",{"top":"WHO MADE THE KIRKLAND BALL?  ·  GOLF.COM, DEC 2016","name":"NASSAU GOLF · SOUTH KOREA","bottom":"REPORTED, NOT CONFIRMED BY THE MAKER","dur":"scene"}]],
 46: [["counter","eleven",["",11," PATENTS","CLAIMED BY ACUSHNET (TITLEIST)"]]],
 47: [["motion","Costco didn't wait",{"comp":"stack","props":{"label":"THE GOLF BALL WAR","cards":[["2016","Acushnet letter"],["MAR 2017","Costco sues first"],["2017","Acushnet countersues"]],"symbol":"§","question":"Who wins?"},"dur":"scene"}]],
 48: [["typed","In twenty eighteen",["2018","SETTLED · TERMS SECRET"]],["stamp","was gone","DISCONTINUED"]],
 49: [["pop","become the supplier","BECOME THE SUPPLIER.",G]],
 50: [["dio","Walmart opens",{"clip":"dio/milk","caption":"FORT WAYNE, INDIANA · 2018 · RECONSTRUCTION","stamp":"$165M","dur":"scene","post":{"blur":0}}]],
 51: [["typed","in December",["DECEMBER 2025","VALDOSTA, GEORGIA · $350M"]]],
 52: [["counter","more than a hundred",["",100,"+ FARMERS","CONTRACTS ENDED · 8 STATES"]]],
 53: [["calendar","On November",{"pages":["JUNE 2018","2019","NOV 12, 2019"],"last":"CHAPTER 11"}]],
 54: [["counter","four ninety-nine",["$",4.99,"","ROTISSERIE CHICKEN · SINCE 2009"]]],
 55: [["pop","its own chicken","ITS OWN CHICKEN OPERATION.",G]],
 56: [["motion","Fremont",{"comp":"map","props":{"label":"LINCOLN PREMIUM POULTRY","title":"FREMONT, NEBRASKA","view":[-96.5,41.4,1300],"pins":[{"lonlat":[-96.5,41.43],"label":"FREMONT, NE"}],"threads":"none","pulse":True,"counter":{"value":2,"suffix":"M","label":"BIRDS PER WEEK (PLANNED)"}},"dur":"scene"}],["typed","October",["OCTOBER 2019","$450M+ INVESTMENT"]]],
 57: [["motion","Costco sold",{"comp":"counter","props":{"label":"ROTISSERIE CHICKENS SOLD · FY2025","value":157.4,"dec":1,"prefix":"","suffix":" MILLION","caption":"COSTCO, 2026 ANNUAL MEETING","items":"docs"},"dur":"scene"}]],
 58: [["motion","has its own file",{"comp":"stack","props":{"label":"THE CHICKEN FILE","cards":[["2022","Shareholder suit · dismissed"],["JAN 2026","'No preservatives' suit"],["STATUS","Costco denies"]],"symbol":"§","question":"Is the $4.99 price worth it?"},"dur":"scene"}]],
 59: [["pop","most secretive","THE MOST SECRETIVE GROCER.",R]],
 60: [["pop","two Aldis","FUN FACT: TWO ALDIS.",G],["typed","Around nineteen sixty",["~1960","KARL & THEO ALBRECHT SPLIT"]],["pop","cigarettes","OVER CIGARETTES?"]],
 61: [["motion","Karl's half",{"comp":"map","props":{"label":"ONE FAMILY, TWO COMPANIES","title":"ALDI SÜD  ·  ALDI NORD","view":"europe","pins":[{"lonlat":[6.9,51.4],"label":"ALDI NORD · ESSEN"},{"lonlat":[6.97,51.43],"label":"ALDI SÜD · MÜLHEIM"}],"threads":[[0,1]],"highlight":["276"]},"dur":"scene"}]],
 62: [["typed","in nineteen seventy-nine",["1979","CALIFORNIA"]],["motion","Its name",{"comp":"flip","props":{"teaser":"Its name ...","front":{"title":"A SMALL CALIFORNIA CHAIN","icon":"store"},"back":{"title":"TRADER JOE'S","sub":"BOUGHT BY THEO ALBRECHT, 1979"},"at":1.2},"dur":"scene"}]],
 63: [["chain","two of America's",[["ALDI","two of America's"],["TRADER JOE'S","store-brand shops"],["THE ALBRECHTS","same German family"]]]],
 64: [["counter","about ninety brands",["",90," → 26","ALDI US BRANDS (2025)"]],["motion","Its American chain",{"comp":"grid","props":{"label":"ALDI U.S.","icon":"store","value":2800,"prefix":"~","suffix":"","caption":"STORES BY END OF 2026 (PLAN)","n":60,"hot":0},"dur":"scene"}]],
 65: [["typed","In twenty twenty-one",["APRIL 2021","LONDON HIGH COURT"]],["chain","Cuthbert",[["CUTHBERT (ALDI)","Cuthbert"],["COLIN (M&S)","its own Colin"]]],["pop","settled out of court","SETTLED."]],
 66: [["pop","not a scam","NOT A SCAM.",G]],
 67: [["pop","twenty-five to thirty percent","25-30% CHEAPER.",G],["counter","twenty billion",["~$",20,"B","SAVED · FIRST HALF 2026 (PLMA EST.)"]]],
 68: [["pop","same recipe","SAME FACTORY ≠ SAME RECIPE."]],
 69: [["bars","barely grown",{"title":"2026 SALES GROWTH (THROUGH NOV 1)","items":[["STORE BRANDS",0.3,"+0.3%"],["NAME BRANDS",1.9,"+1.9%"]],"hl":0,"source":"PLMA / CIRCANA, NOV 2026","dur":"scene"}],["pop","record share","RECORD: 23.7% OF ITEMS.",G]],
 70: [["pop","In our view","OUR VIEW:"],["pop","who made it","WHO MADE IT?",R]],
 71: [["pop","same factory door","THE SAME FACTORY DOOR.",G]],
 72: [["pop","Scenario one","SCENARIO 1: NAME THE MAKER.",G]],
 73: [["pop","Scenario two","SCENARIO 2: NOTHING CHANGES."]],
 74: [["pop","Scenario three","SCENARIO 3: STORES OWN THE FACTORIES.",R],["stamp","disappear","CASE OPEN"]],
 75: [["endcard","Which store brand",{"question":"Which store brand is secretly a big name?","dur":"scene"}]],
}
spec = {
 "chapters": {"7":["GOLDSMITH PRODUCTIONS","THE STORE BRAND FILE"],"14":["CHAPTER 1","THE DISGUISE"],"23":["CHAPTER 2","THE INVISIBLE GIANT"],
   "39":["CHAPTER 3","THE DOUBLE LIFE"],"49":["CHAPTER 4","THE STORE BECOMES THE FACTORY"],"59":["CHAPTER 5","THE BROTHERS"],"66":["CHAPTER 6","THE CATCH"],"71":["FINAL","THE VERDICT"]},
 "music": {"1":"crime_archive","8":"crime_trail","14":"crime_pulse","19":"suspense_pulse","23":"crime_archive","31":"suspense_pulse","39":"crime_trail","42":"crime_pulse",
           "49":"suspense_pulse","54":"crime_trail","59":"night_intro","63":"crime_archive","66":"emotional_piano","71":"crime_archive"},
 "beats": {"2":[["They didn't.",1.2]],"13":[["never found out who.",1.0]],"33":[["Many disguises.",1.2]],"48":[["was gone.",0.9]],"53":[["filed for bankruptcy.",0.8]]},
 "music_rests": {"13":[0.0,1.8],"33":[0.0,1.6],"53":[0.0,1.6]},
 "flicker": [13,22,38,59],
 "fx": {"5":["money"],"11":["money"],"25":["money"],"27":["money"],"37":["money"],"21":["screens"],"72":["screens"]},
 "atmo": {"7":"dust","13":"dust","26":"dust","38":"dust","70":"dust"},
 "scenes": {str(k): v for k, v in sc.items()},
}
if os.path.exists(D+"wa_pin.json"): spec["scenes"]["8"][0][2]["pin"] = json.load(open(D+"wa_pin.json"))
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
