import json, os
G=[222,188,104]; R=[220,40,45]
sc = {
 1: [["words","The burger",[["THE BURGER.","The burger"],["THE CHOCOLATE.","The chocolate bar"],["THE SALT.","The salt"]]],["pop","One company","ONE COMPANY?",R]],
 2: [["motion","Last year",{"comp":"counter","props":{"label":"CARGILL REVENUE · FISCAL 2026","value":164,"prefix":"$","suffix":" BN","caption":"COCA-COLA, 2025: $47.9 BN","items":"money"},"dur":"scene"}]],
 3: [["pop","no stock ticker","NO STOCK TICKER."],["pop","twenty-one billionaires","21 BILLIONAIRES.",G]],
 4: [["pop","Often, they don't","OFTEN, THEY DON'T.",R],["motion","Behind many",{"comp":"flip","props":{"teaser":"Behind the brands ...","front":{"title":"THE BRANDS YOU KNOW","icon":"store"},"back":{"title":"CARGILL","sub":"THE COMPANY BEHIND MANY OF THEM"},"at":2.2},"dur":"scene"}]],
 5: [["words","how one family",[["HOW IT WAS BUILT.","how one family"],["HOW IT STAYED HIDDEN.","how it stayed hidden"],["WHAT YOU PAY.","what it means"]]]],
 7: [["earthzoom","Eighteen",{"map":"midwest_map.png","pin":[0.5,0.5],"label":["CONOVER, IOWA","1865"],"aerial":"dio/aerial","room":"dio/room","dur":"scene","post":{"blur":0,"focus":0.5},"post_aerial":{"blur":0}}]],
 8: [["typed","A young man",["W. W. CARGILL","GRAIN STORAGE · CONOVER"]]],
 9: [["chain","Farmers grow",[["FARMERS","Farmers grow"],["TRAINS","Trains carry"],["THE WAREHOUSE","Whoever owns"]]]],
 10: [["typed","In eighteen sixty-seven",["1867","LIME SPRINGS, IOWA"]],["pop","his brothers","+ HIS BROTHERS."]],
 11: [["pop","town by town","TOWN BY TOWN.",G]],
 12: [["typed","in October",["OCTOBER 1909","A TRIP TO MONTANA"]],["pop","pneumonia","PNEUMONIA.",R]],
 13: [["pop","no will","NO WILL.",R],["pop","tangle of debt","A TANGLE OF DEBT."]],
 14: [["stamp","liquidated","LIQUIDATION?"]],
 15: [["dio","One man",{"clip":"dio/office","caption":"1909 · RECONSTRUCTION","stamp":"TAKEOVER","dur":"scene","post":{"blur":0}}]],
 16: [["counter","two point two five",["$",2.25,"M","GOLD NOTES (CARGILL HISTORY)"]],["typed","By nineteen fifteen",["1915","DEBTS PAID"]]],
 17: [["chain","the Cargills",[["THE CARGILLS","the Cargills"],["THE MACMILLANS","the MacMillans"]]],["pop","great lengths","KEEP IT PRIVATE.",G]],
 18: [["pop","between the farm","FROM FARM TO FORK.",G]],
 19: [["motion","It buys crops",{"comp":"flow","props":{"label":"THE CARGILL MACHINE","steps":["Buy","Store","Ship","Process"],"packet":"doc","nodes":[{"label":"FARMERS","icon":"person"},{"label":"STORAGE","icon":"store"},{"label":"SHIPS","icon":"ship"},{"label":"FACTORIES","icon":"factory"}]},"dur":"scene"}]],
 20: [["pop","some of it does","SOME OF IT DOES.",G]],
 21: [["typed","Truvia",["TRUVIA · 2008","WITH COCA-COLA"]]],
 22: [["pop","Diamond Crystal","DIAMOND CRYSTAL SALT."],["pop","salt for the roads","ROAD SALT, TOO.",G]],
 23: [["typed","Its Nutrena",["NUTRENA FEED","CARGILL BRAND SINCE 1945"]]],
 24: [["breakdown","one of four meatpackers",{"total":100,"parts":[["THE BIG FOUR",85,"~85%"],["EVERYONE ELSE",15,"~15%"]],"pre":"","suf":"%","hl":0,"note":"U.S. BEEF PROCESSING (USDA VIA INVESTIGATE MIDWEST)","dur":"scene"}]],
 25: [["motion","nicknamed",{"comp":"stack","props":{"label":"THE GRAIN TRADERS","cards":[["A","ADM"],["B","BUNGE"],["C","CARGILL"],["D","LOUIS DREYFUS"]],"symbol":"?","question":"Who moves the world's grain?"},"dur":"scene"}]],
 26: [["typed","Together",["75-90%","OF GLOBAL GRAIN TRADE (EST., THE GUARDIAN)"]]],
 27: [["pop","two of the four are private","2 OF 4: PRIVATE.",R]],
 28: [["motion","Today",{"comp":"map","props":{"label":"CARGILL TODAY","title":"70 COUNTRIES","view":"world","pins":[{"lonlat":[-93.47,44.92],"label":"MINNETONKA, MN"}],"threads":"none","swarm":120,"counter":{"value":155000,"suffix":"+","label":"EMPLOYEES"}},"dur":"scene"}]],
 29: [["pop","almost nobody knows","FUN FACT.",G],["pop","built ships","SHIPS FOR THE NAVY."]],
 30: [["typed","At a shipyard",["SAVAGE, MINNESOTA","WORLD WAR II"]],["counter","eighteen ships",["",18,"","SHIPS + 4 TOWBOATS (MNOPEDIA)"]]],
 31: [["pop","move almost anything","IT COULD MOVE ANYTHING."]],
 32: [["typed","Summer",["SUMMER 1972","SOVIET UNION"]]],
 33: [["motion","Its buyers",{"comp":"map","props":{"label":"THE GREAT GRAIN ROBBERY","title":"U.S. WHEAT TO THE USSR","view":"world","pins":[{"id":"840","label":"USA"},{"id":"643","label":"USSR"}],"threads":[[0,1]],"pulse":True},"dur":"scene"}],["pop","about a quarter","~1/4 OF THE U.S. WHEAT CROP.",G]],
 34: [["counter","three hundred million",["$",300,"M","U.S. EXPORT SUBSIDIES"]]],
 35: [["dio","Cargill sold",{"clip":"dio/port","caption":"1972 · RECONSTRUCTION","stamp":"~1M TONS","dur":"scene","post":{"blur":0}}]],
 36: [["typed","In nineteen seventy-three",["1973","FOOD PRICES SURGE"]]],
 37: [["quote","Great Grain Robbery",["“The Great","Grain Robbery”","HOW IT BECAME KNOWN"]],["pop","what do a few","WHO KNOWS MORE?",G]],
 38: [["pop","its silence","ITS SILENCE."]],
 39: [["typed","Its headquarters",["LAKE MINNETONKA, MN","\"THE LAKE OFFICE\""]]],
 40: [["split","A public company",{"left_img":"40","right_img":"40_b","left":"PUBLIC COMPANY","right":"CARGILL","left_sub":"REPORTS EVERY QUARTER","right_sub":"SHARES WHAT IT CHOOSES","dur":"scene"}]],
 41: [["motion","According to Forbes",{"comp":"counter","props":{"label":"CARGILL-MACMILLAN FAMILY · FORBES 2026","value":67.9,"dec":1,"prefix":"$","suffix":" BN","caption":"ABOUT 88% OWNERSHIP · 100+ MEMBERS","items":"money"},"dur":"scene"}]],
 42: [["motion","Twenty-one",{"comp":"grid","props":{"label":"ONE FAMILY","icon":"person","value":21,"suffix":"","caption":"BILLIONAIRES (FORBES, 2026)","n":24,"hot":21},"dur":4.6}]],
 43: [["typed","The last family",["1995","LAST FAMILY CEO STEPS DOWN"]],["pop","Brian Sikes","CEO: BRIAN SIKES (NOT FAMILY)."]],
 44: [["typed","In twenty eleven",["2011","A CRACK IN THE FAMILY FORTRESS"]]],
 45: [["pop","Margaret A. Cargill","MARGARET A. CARGILL TRUSTS."],["pop","needed cash","THEY NEEDED CASH.",G]],
 46: [["motion","So instead",{"comp":"flip","props":{"teaser":"Instead of an IPO ...","front":{"title":"OPEN THE BOOKS?","icon":"lock"},"back":{"title":"GIVE UP 64% OF MOSAIC","sub":"SPLIT-OFF WORTH $24.3 BN (2011)"},"at":2.0},"dur":"scene"}]],
 47: [["pop","doors stayed closed","THE DOORS STAYED CLOSED.",R]],
 48: [["typed","Ivory Coast",["IVORY COAST","THE WORLD'S TOP COCOA SOURCE"]]],
 49: [["desktop","In two thousand five",{"files":["DOE_v_NESTLE_2005","COCOA_SUPPLY","SOY_BRAZIL"],"open":0,"title":"DOE v. NESTLE USA","lines":["FILED: 2005, LOS ANGELES","PLAINTIFFS: MEN FROM MALI","DEFENDANTS: NESTLE USA,","CARGILL AND OTHERS"],"stamp":"ALLEGATIONS","dur":"scene"}]],
 50: [["pop","aided and abetted","ALLEGED: AIDING AND ABETTING."]],
 51: [["counter","sixteen years",["",16," YEARS","IN COURT (2005-2021)"]]],
 52: [["typed","June seventeenth",["JUNE 17, 2021","U.S. SUPREME COURT"]],["stamp","eight to one","8-1"]],
 53: [["doc","The justices",{"title":"NESTLE USA, INC. v. DOE  —  U.S. SUPREME COURT, 2021","lines":["\"Nearly all the conduct that","they say aided and abetted","forced labor ...","occurred in Ivory Coast.\"","","Plaintiffs must allege more domestic","conduct than general corporate activity."],"hl":[3,6],"source":"U.S. SUPREME COURT, NO. 19-416, JUNE 17, 2021","dur":"scene"}]],
 54: [["typed","In twenty nineteen",["JULY 2019","MIGHTY EARTH REPORT"]]],
 55: [["redact","Cargill: the worst",{"top":"REPORT TITLE  ·  MIGHTY EARTH, JULY 2019","name":"THE WORST COMPANY IN THE WORLD","bottom":"A CAMPAIGN GROUP'S ACCUSATION","dur":"scene"}]],
 56: [["pop","committed to ending","CARGILL: COMMITTED TO ENDING DEFORESTATION."]],
 57: [["typed","In May twenty twenty-three",["MAY 2023","CLIENTEARTH COMPLAINT"]],["pop","declined to examine","2025: NOT EXAMINED FURTHER."]],
 58: [["motion","Brazilian labour",{"comp":"map","props":{"label":"BRAZIL · SOY SUPPLY CHAIN","title":"R$109M LAWSUIT","view":[-58,-10,500],"pins":[{"lonlat":[-63.9,-8.76],"label":"RONDONIA"}],"threads":"none","highlight":["076"],"pulse":True},"dur":"scene"}],["pop","The case is ongoing","CASE ONGOING."]],
 59: [["pop","without admitting wrongdoing","NO ADMISSION OF WRONGDOING."]],
 60: [["counter","thirty-two and a half",["$",32.5,"M","BEEF SETTLEMENT · APPROVED MAY 2026"]]],
 61: [["typed","And in November",["NOVEMBER 2025","PRESIDENT ORDERS DOJ PROBE"]]],
 62: [["motion","Then, this April",{"comp":"stack","props":{"label":"BEEF PRICES · FEDERAL PROBE","cards":[["NOV 2025","Probe ordered"],["APR 2026","Criminal probe (Bloomberg)"],["CHARGES","None"]],"symbol":"§","question":"Who sets the price of beef?"},"dur":"scene"}]],
 63: [["typed","In December",["DECEMBER 2024","~8,000 JOBS CUT"]]],
 64: [["pop","turkey plant in Arkansas","ARKANSAS PLANT: CLOSED."],["pop","shrinking","TURKEY: SHRINKING.",G]],
 65: [["typed","In August",["AUGUST 2026","REVENUE: $164 BILLION"]],["bars","But it cut",{"title":"DIVIDEND TO THE OWNERS","items":[["FY 2025",1.5,"~$1.5B"],["FY 2026",0.865,"$865M"]],"hl":1,"source":"BLOOMBERG, AUG 2025 / AUG 2026","dur":"scene"}]],
 66: [["pop","more than half","Q1 PROFIT: -52%.",R],["pop","one-time tax gain","(A ONE-TIME TAX GAIN IN 2025)"]],
 67: [["pop","to be fair","TO BE FAIR ..."]],
 68: [["motion","None of the cases",{"comp":"stack","props":{"label":"STATUS · NOV 2026","cards":[["CONVICTIONS","None"],["BEEF PROBE","No charges"],["SETTLEMENTS","No admission"]],"symbol":"§","question":"Villain, or simply too big?"},"dur":"scene"}]],
 69: [["pop","isn't a crime","PRIVATE IS NOT A CRIME.",G]],
 70: [["pop","In our view","OUR VIEW:"],["pop","quiet influence","HOW MUCH INFLUENCE IS TOO MUCH?",G]],
 71: [["pop","Follow the string","FOLLOW THE STRING.",G]],
 72: [["pop","Scenario one","SCENARIO 1: CRACKDOWN.",R]],
 73: [["pop","Scenario two","SCENARIO 2: NOTHING CHANGES."]],
 74: [["pop","Scenario three","SCENARIO 3: CARGILL GOES PUBLIC.",G],["stamp","sees inside","CASE OPEN"]],
 75: [["endcard","Which scenario",{"question":"Which scenario is coming?","dur":"scene"}]],
}
spec = {
 "chapters": {"6":["GOLDSMITH PRODUCTIONS","THE CARGILL FILE"],"18":["CHAPTER 1","THE MACHINE"],"32":["CHAPTER 2","THE GRAIN ROBBERY"],
   "38":["CHAPTER 3","THE SILENCE"],"48":["CHAPTER 4","THE ACCUSATIONS"],"63":["CHAPTER 5","THE CRACKS"],"67":["CHAPTER 6","THE CATCH"],"71":["FINAL","THE VERDICT"]},
 "music": {"1":"crime_archive","7":"crime_trail","12":"suspense_pulse","18":"crime_pulse","25":"crime_trail","32":"suspense_pulse","38":"night_intro","44":"crime_archive",
           "48":"suspense_pulse","54":"crime_trail","59":"crime_pulse","63":"crime_archive","67":"emotional_piano","71":"crime_archive"},
 "beats": {"4":[["Often, they don't.",1.2]],"14":[["liquidated.",1.0]],"47":[["behind them?",1.0]],"55":[["in the world.",1.0]],"62":[["No one has been charged.",0.8]]},
 "music_rests": {"14":[0.0,1.8],"52":[0.0,1.6],"55":[0.0,2.0]},
 "flicker": [13,14,47,62],
 "fx": {"2":["money"],"16":["money"],"41":["money"],"60":["money"],"65":["money"],"46":["screens"],"74":["screens"]},
 "atmo": {"6":"dust","13":"dust","17":"dust","38":"dust","47":"dust"},
 "scenes": {str(k): v for k, v in sc.items()},
}
if os.path.exists("midwest_pin.json"): spec["scenes"]["7"][0][2]["pin"] = json.load(open("midwest_pin.json"))
json.dump(spec, open("/home/claude/goldsmith-pipeline/videos/006-cargill/spec.json","w"), indent=1, ensure_ascii=False)
if os.path.isdir("/home/claude/work/v3"): json.dump(spec, open("/home/claude/work/v3/spec.json","w"), indent=1, ensure_ascii=False)
# Anker-Prüfung
S = {x["n"]: x["vo"] for x in json.load(open("/home/claude/goldsmith-pipeline/videos/006-cargill/scenes.json"))}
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
print("ok", len(sc), "bad anchors:", bad)
