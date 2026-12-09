import json, os
D = "/home/claude/goldsmith-pipeline/videos/009-families/"
G=[222,188,104]; R=[220,40,45]
sc = {
 1: [["words","Paper towels",[["PAPER TOWELS.","Paper towels"],["CHOCOLATE.","Chocolate candy"],["ZIPPER BAGS.","Zipper bags"],["DOG FOOD.","Dog food"],["A CHICKEN SANDWICH.","chicken sandwich"]]]],
 2: [["pop","Five different brands","FIVE BRANDS."],["pop","a handful of families","A HANDFUL OF FAMILIES.",R]],
 3: [["motion","According to Forbes",{"comp":"counter","props":{"label":"AMERICA'S 54 RICHEST FAMILIES","value":1.9,"dec":1,"prefix":"$","suffix":" TRILLION","caption":"FORBES ESTIMATE · JUNE 2026","items":"money"},"dur":6.0}],["pop","quarterly reports","NO QUARTERLY REPORTS.",R]],
 4: [["words","who gets your money",[["WHO GETS YOUR MONEY.","who gets your money"],["HOW THEY KEPT CONTROL.","kept control"],["WHY ONE CLOSES ON SUNDAYS.","closes every Sunday"]]]],
 6: [["earthzoom","July second",{"map":"ar_map.png","pin":[0.5,0.5],"label":["ROGERS, ARKANSAS","JULY 2, 1962"],"aerial":"dio/aerial","room":"dio/store","dur":"scene","post":{"blur":0,"focus":0.5},"post_aerial":{"blur":0}}]],
 7: [["pop","Sam Walton","SAM WALTON, 44.",G],["pop","discount store","A DISCOUNT STORE."]],
 8: [["typed","Eight years later",["1970","WALMART GOES PUBLIC"]],["counter","sixteen dollars",["$",16.5,"","FIRST SHARE PRICE"]]],
 9: [["counter","two hundred and eighty million",["~",280,"M","CUSTOMERS & MEMBERS EVERY WEEK"]]],
 10: [["motion","Last fiscal year",{"comp":"counter","props":{"label":"WALMART · FISCAL 2026 REVENUE","value":713,"prefix":"$","suffix":" BN","caption":"ONE YEAR OF SALES","items":"money"},"dur":5.5}],["typed","February third",["FEB 3, 2026","$1 TRILLION MARKET VALUE"]]],
 11: [["pop","belongs to the public","PUBLIC COMPANY."],["pop","buy a share tomorrow","ANYONE CAN BUY IN.",G]],
 12: [["bars","forty-four percent",{"title":"WHO OWNS WALMART? · BLOOMBERG, DEC 2025","items":[["WALTON FAMILY",44,"~44%"],["EVERYONE ELSE",56,"~56%"]],"hl":0,"source":"BLOOMBERG, DEC 2025","dur":"scene"}]],
 13: [["redact","richest family",{"top":"RICHEST FAMILY IN THE WORLD  ·  BLOOMBERG, DEC 2025","name":"THE WALTONS","bottom":"EST. FORTUNE: $520 BILLION (FORBES, JUNE 2026)","dur":"scene"}]],
 14: [["counter","two hundred and fifty-three",["+$",253,"B","IN TWO YEARS (FORBES EST.)"]]],
 15: [["typed","In nineteen eighty-three",["1983","MIDWEST CITY, OKLAHOMA"]],["counter","ten thousand nine hundred",["",10900,"+","STORES WORLDWIDE"]]],
 16: [["pop","three generations","3 GENERATIONS."],["pop","legal paperwork","LEGAL PAPERWORK.",G]],
 17: [["doc","Citing a Bloomberg",{"title":"PROPUBLICA  —  SEPT 28, 2021","lines":["ProPublica, citing a","Bloomberg series:","","\"... families such as","Walmart's Waltons, had","perfected the use of\"","GRATs."],"hl":[3,4,5],"source":"PROPUBLICA, 28 SEPT 2021","dur":"scene"}],["pop","little or no estate tax","LEGAL. LITTLE OR NO ESTATE TAX.",G]],
 18: [["pop","Fun fact","FUN FACT",G],["typed","in December",["DEC 9, 2025","NYSE TO NASDAQ"]]],
 19: [["pop","the family you can see","THE VISIBLE ONE."],["pop","staying invisible","THE INVISIBLE ONE.",R]],
 20: [["dio","Nineteen eleven",{"clip":"dio/kitchen","caption":"TACOMA, WASHINGTON · 1911 · RECONSTRUCTION","stamp":"","dur":"scene","post":{"blur":0}}]],
 21: [["pop","Forrest","FORREST MARS.",G],["pop","largest private companies","ONE OF THE LARGEST PRIVATE COMPANIES."]],
 22: [["quote","deliberately anonymous",["“As deliberately anonymous","as a business leader ... can be.”","FORTUNE MAGAZINE, 1967"]]],
 23: [["pop","prayed out loud","PRAYED OUT LOUD."],["pop","For Milky Way","“I PRAY FOR MILKY WAY ...”",G]],
 24: [["motion","Fun fact",{"comp":"flip","props":{"teaser":"Fun fact: what does M & M stand for ...","front":{"title":"M & M","icon":"doc"},"back":{"title":"MARS & MURRIE","sub":"MURRIE: SON OF A HERSHEY EXECUTIVE"},"at":2.6},"len":7.0,"dur":"scene"}]],
 25: [["typed","patented in nineteen forty-one",["MARCH 3, 1941","PATENT"]],["pop","rations","WORLD WAR II RATIONS."]],
 26: [["words","Snickers",[["SNICKERS.","Snickers"],["TWIX.","Twix"],["SKITTLES.","Skittles"],["BEN'S ORIGINAL.","Ben's Original"]]]],
 27: [["typed","In two thousand eight",["2008","WRIGLEY · CHEWING GUM"]],["counter","twenty-three billion",["~$",23,"B","WRIGLEY DEAL"]],["pop","Berkshire Hathaway","+ BERKSHIRE HATHAWAY MONEY."]],
 28: [["pop","went to the vet","IT WENT TO THE VET.",R]],
 29: [["words","Pedigree",[["PEDIGREE.","Pedigree"],["WHISKAS.","Whiskas"],["ROYAL CANIN.","Royal Canin"]]],["motion","According to Fortune",{"comp":"grid","props":{"label":"MARS VETERINARY HEALTH","icon":"store","value":3000,"prefix":"~","suffix":"","caption":"VET CLINICS & HOSPITALS (FORTUNE, 2024)","n":40,"hot":40},"dur":5.5}]],
 30: [["typed","In twenty seventeen",["2017","VCA ANIMAL HOSPITALS"]],["counter","nine point one",["$",9.1,"B","VCA DEAL"]]],
 31: [["split","So the company",{"left_img":"31","right_img":"31_b","left":"THE CHOCOLATE","right":"YOUR DOG","left_sub":"SAME COMPANY","right_sub":"SAME COMPANY","dur":"scene"}]],
 32: [["typed","in twenty twenty-four",["AUG 14, 2024","MARS + KELLANOVA"]],["motion","Kellanova",{"comp":"counter","props":{"label":"MARS BUYS KELLANOVA","value":35.9,"dec":1,"prefix":"$","suffix":" BN","caption":"INCLUDING DEBT · PRINGLES, CHEEZ-IT, POP-TARTS","items":"docs"},"dur":6.0}]],
 33: [["timeline","Getting every regulator",{"title":"MARS + KELLANOVA","steps":[["AUG 14, 2024","DEAL ANNOUNCED","ok"],["DEC 8, 2025","LAST APPROVAL (EU)","ok"]],"final":"DEAL DONE","dur":"scene"}]],
 34: [["counter","sixty-five billion",["$",65,"B+","2025 SALES, COMBINED"]],["pop","one hundred and thirty brands","130+ BRANDS.",G]],
 35: [["counter","one hundred and twenty-nine",["~$",129,"B","MARS FAMILY (FORBES EST.)"]],["pop","fifth generation","5TH GENERATION.",G]],
 36: [["pop","here's the twist","THE TWIST.",R],["pop","Frosted Flakes","YOUR CEREAL?"]],
 37: [["pop","split off","SPLIT OFF."],["typed","September twenty twenty-five",["SEPT 2025","WK KELLOGG CO: SOLD"]],["pop","another family","ANOTHER FAMILY.",R]],
 38: [["motion","The Ferrero family",{"comp":"map","props":{"label":"YOUR BREAKFAST","title":"TWO DYNASTIES","view":"world","pins":[{"lonlat":[-77.18,38.93],"label":"MARS FAMILY · USA"},{"lonlat":[8.03,44.70],"label":"FERRERO FAMILY · ITALY"}],"threads":"chain"},"dur":"scene"}]],
 39: [["typed","Wichita, Kansas",["WICHITA, KANSAS","THE PAPER TOWELS"]]],
 40: [["words","Brawny",[["BRAWNY.","Brawny"],["ANGEL SOFT.","Angel Soft"],["QUILTED NORTHERN.","Quilted Northern"],["DIXIE.","Dixie cups"]]],["pop","Georgia-Pacific","GEORGIA-PACIFIC.",G]],
 41: [["chain","Georgia-Pacific",[["GEORGIA-PACIFIC","Georgia-Pacific"],["KOCH","Koch"]]],["pop","never thought about","NEVER HEARD OF IT?",R]],
 42: [["typed","nineteen forty",["1940","FRED KOCH · WICHITA"]],["pop","Soviet Union","EARLIER: REFINERIES IN THE SOVIET UNION."]],
 43: [["typed","In two thousand five",["2005","KOCH BUYS GEORGIA-PACIFIC"]],["counter","twenty-one billion",["~$",21,"B","INCLUDING DEBT"]]],
 44: [["motion","Today, Forbes",{"comp":"counter","props":{"label":"KOCH · YEARLY REVENUE","value":125,"prefix":"$","suffix":" BN","caption":"NO. 2 PRIVATE COMPANY IN THE US (FORBES)","items":"docs"},"dur":"scene"}]],
 45: [["desktop","Because it's private",{"files":["KOCH_QUARTERLY_REPORT","KOCH_EARNINGS_CALL","KOCH_SHAREHOLDERS"],"open":0,"title":"SEARCH: KOCH QUARTERLY FILINGS","lines":["QUARTERLY REPORT: NONE","EARNINGS CALL: NONE","PUBLIC SHAREHOLDERS: NONE","(PRIVATE COMPANY)"],"stamp":"PRIVATE","dur":"scene"}]],
 46: [["typed","since nineteen sixty-seven",["1967","CHARLES KOCH TAKES OVER"]],["pop","Now ninety-one","AGE 91: STILL CO-CEO."],["pop","his son Chase","SON CHASE: EXECUTIVE VP.",G]],
 47: [["bars","Forbes estimates",{"title":"FAMILY FORTUNES · FORBES, JUNE 2026 (EST.)","items":[["WALTON",520,"$520B"],["KOCH",157,"$157B"],["MARS",129,"$129B"]],"hl":1,"source":"FORBES, JUNE 2026","dur":"scene"}]],
 48: [["pop","Fun fact","FUN FACT",G],["typed","in twenty twenty-four",["2024","NEW NAME: KOCH, INC."]],["pop","since nineteen sixty-eight","FIRST NAME CHANGE SINCE 1968."]],
 49: [["words","Back to the cart",[["BACK TO THE CART.","Back to the cart"],["3 TRACED.","Three strings traced"],["2 TO GO.","Two to go"]]]],
 50: [["typed","Racine, Wisconsin",["RACINE, WISCONSIN","THE ZIPPER BAGS"]]],
 51: [["typed","In eighteen eighty-six",["1886","PARQUET FLOORING"]],["pop","floor wax","1888: FLOOR WAX.",G]],
 52: [["brands","Ziploc",["Ziploc","Windex","Glade","Raid","OFF!","Pledge","Method","Mrs. Meyer's"]]],
 53: [["timeline","Five generations",{"title":"S.C. JOHNSON · FIVE GENERATIONS","steps":[["1886","SAMUEL CURTIS JOHNSON","ok"],["TODAY","FISK JOHNSON","ok"]],"final":"GENERATION 5","dur":"scene"}]],
 54: [["doc","The company says",{"title":"S.C. JOHNSON  —  COMPANY FACT SHEET","lines":["S.C. Johnson:","","\"One of the greatest","benefits of being a","private family company","is that we aren't","beholden to Wall Street.\""],"hl":[5,6],"source":"SCJOHNSON.COM, FACT SHEET","dur":"scene"}]],
 55: [["counter","thirty-nine billion",["~$",39,"B","JOHNSON FAMILY (FORBES EST.)"]]],
 56: [["pop","Frank Lloyd Wright","FRANK LLOYD WRIGHT.",G],["pop","nine inches","9 INCHES AT THE BASE."],["pop","eighteen and a half feet","18.5 FEET AT THE TOP.",G]],
 57: [["pop","for free","FREE TOURS.",G]],
 58: [["pop","The chicken sandwich","THE SANDWICH."],["pop","no rival would","NO RIVAL WOULD.",R]],
 59: [["dio","Nineteen forty-six",{"clip":"dio/grill","caption":"HAPEVILLE, GEORGIA · 1946 · RECONSTRUCTION","stamp":"","dur":"scene","post":{"blur":0}}]],
 60: [["parallax","They called it",{"dur":"scene"}],["pop","Dwarf Grill","THE DWARF GRILL.",G]],
 61: [["typed","nineteen sixty-seven",["1967","ATLANTA · FIRST CHICK-FIL-A"]]],
 62: [["motion","Last year",{"comp":"counter","props":{"label":"CHICK-FIL-A · 2025 U.S. SALES","value":23.9,"dec":1,"prefix":"$","suffix":" BN","caption":"SYSTEM-WIDE (FORTUNE)","items":"money"},"dur":"scene"}]],
 63: [["motion","At the end of last year",{"comp":"grid","props":{"label":"CHICK-FIL-A RESTAURANTS · END OF 2025","icon":"store","value":2863,"suffix":"","caption":"+ MORE THAN 400 LICENSED LOCATIONS","n":48,"hot":48},"dur":"scene"}]],
 64: [["stamp","closing on Sundays","CLOSED SUNDAYS"]],
 65: [["pop","seven days a week","7 DAYS A WEEK."],["pop","one day off","ONE DAY OFF.",G]],
 66: [["counter","one point two billion",["$",1.2,"B+","PER YEAR (ANALYSTS, 2019)"]],["quote","I never have",["“I never have.”","","ANDREW CATHY, CEO"]]],
 67: [["pop","ten thousand dollars","FRANCHISE FEE: $10,000.",G],["motion","one operator",{"comp":"grid","props":{"label":"WHO GETS A RESTAURANT?","icon":"person","value":200,"prefix":"~","suffix":" PICKED","caption":"OF ~100,000 APPLICANTS A YEAR (OPERATOR, VIA FOX 5)","n":50,"hot":1},"dur":"scene"}]],
 68: [["counter","forty billion",["~$",40,"B","CATHY FAMILY (FORBES EST.)"]]],
 69: [["pop","is this a problem","IS THIS A PROBLEM?",R],["pop","who you ask","IT DEPENDS."]],
 70: [["pop","decades, not quarters","DECADES, NOT QUARTERS.",G],["pop","dinner table","“...AT THE DINNER TABLE.”"]],
 71: [["typed","In twenty twenty",["2020","GAO REPORT"]],["pop","food stamps and Medicaid","WORKERS ON SNAP + MEDICAID.",R]],
 72: [["quote","supports efforts",["“We support efforts to","raise the minimum wage ...”","WALMART SPOKESPERSON, 2020"]]],
 73: [["stamp","was dismissed","DISMISSED"],["pop","never found liable","NEVER FOUND LIABLE.",G]],
 74: [["pop","choose to show","ONLY WHAT THEY CHOOSE TO SHOW.",R]],
 75: [["words","Five items",[["5 ITEMS.","Five items"],["5 STRINGS.","Five strings"],["5 FAMILIES.","Five families"]]]],
 76: [["pop","Scenario one","SCENARIO 1: STAY PRIVATE.",G]],
 77: [["pop","Scenario two","SCENARIO 2: SPLIT UP."]],
 78: [["pop","Scenario three","SCENARIO 3: FAMILY FIGHT.",R],["stamp","family drama","CASE OPEN"]],
 79: [["endcard","Which family",{"question":"Which family surprised you most?","dur":"scene"}]],
}
spec = {
 "chapters": {"5":["GOLDSMITH PRODUCTIONS","THE FAMILY FILE"],"11":["CHAPTER 1","THE STORE"],"20":["CHAPTER 2","THE CANDY BAR"],
   "39":["CHAPTER 3","THE PAPER TOWELS"],"50":["CHAPTER 4","THE ZIPPER BAG"],"58":["CHAPTER 5","THE SANDWICH"],"69":["CHAPTER 6","THE CATCH"],"75":["FINAL","THE VERDICT"]},
 "music": {"1":"crime_archive","6":"crime_trail","11":"crime_archive","16":"suspense_pulse","20":"crime_trail","28":"crime_pulse","36":"suspense_pulse",
           "39":"crime_pulse","45":"suspense_pulse","50":"crime_trail","58":"night_intro","64":"crime_pulse","69":"emotional_piano","75":"crime_archive"},
 "beats": {"2":[["a handful of families.",1.0]],"36":[["come with the deal.",1.2]],"64":[["closing on Sundays.",1.2]],"74":[["choose to show.",0.9]]},
 "music_rests": {"36":[0.0,1.8],"64":[0.0,1.8]},
 "flicker": [16,19,58,69],
 "fx": {"3":["money"],"10":["money"],"14":["money"],"34":["money"],"47":["money"],"9":["screens"],"18":["screens"]},
 "atmo": {"5":"dust","11":"dust","39":"dust","50":"dust","75":"dust"},
 "scenes": {str(k): v for k, v in sc.items()},
}
if os.path.exists(D+"ar_pin.json"): spec["scenes"]["6"][0][2]["pin"] = json.load(open(D+"ar_pin.json"))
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
