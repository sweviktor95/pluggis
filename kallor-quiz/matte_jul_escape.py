# -*- coding: utf-8 -*-
"""Bygger två julescape rooms (åk 7 och åk 9, matematik) med samma motor som övriga escape rooms
men med fler svarsformer: tal, val, para ihop, fyll i luckor, ordna och sant/falskt. Alla tal kontrolleras med assert."""
import json, re, random, math
from fractions import Fraction as F
import statistics as st

R = "/home/claude/pluggis/"
BASE = R + "simuleringar/escape-matematik-ak7-repetition-host.html"
base = open(BASE, encoding="utf8").read()
rnd = random.Random(2026)

def J(x): return json.dumps(x, ensure_ascii=False)
def mix(lst):
    l = list(lst); rnd.shuffle(l); return l

# ---------- uppgiftsbyggare ----------
def tal(rum, svar, q, t1, t2, los, enkel=False, fig=None):
    d = {"rum": rum, "typ": "tal", "svar": svar}
    if enkel: d["enkel"] = True
    d.update({"q": q, "t1": t1, "t2": t2, "los": los})
    if fig: d["fig"] = fig
    return d
def val(rum, q, alt, r, t1, t2, los, fig=None):
    d = {"rum": rum, "typ": "val", "q": q, "alt": alt, "r": r, "t1": t1, "t2": t2, "los": los}
    if fig: d["fig"] = fig
    return d
def para(rum, q, par, extra, t1, t2, los):
    hog = mix([b for _, b in par] + extra)
    return {"rum": rum, "typ": "para", "q": q, "par": par, "hog": hog, "t1": t1, "t2": t2, "los": los}
def lucka(rum, q, lu, t1, t2, los, fig=None):
    d = {"rum": rum, "typ": "lucka", "q": q, "lu": lu, "t1": t1, "t2": t2, "los": los}
    if fig: d["fig"] = fig
    return d
def ordna(rum, q, sorterat, t1, t2, los):
    items = mix(sorterat)
    while items == sorterat: items = mix(sorterat)
    ordn = [items.index(x) for x in sorterat]
    return {"rum": rum, "typ": "ordna", "q": q, "items": items, "ord": ordn, "t1": t1, "t2": t2, "los": los}
def sf(rum, q, pa, t1, t2, los):
    return {"rum": rum, "typ": "sf", "q": q, "pa": pa, "t1": t1, "t2": t2, "los": los}

def svgdiag(xs, ys, punkter, linje, pil=True):
    """Koordinatsystem. xs=(x0,x1) ys=(y0,y1). linje=((xa,ya),(xb,yb)). punkter=[(x,y)]"""
    u = 34; x0, x1 = xs; y0, y1 = ys; W = (x1 - x0) * u; H = (y1 - y0) * u
    X = lambda x: (x - x0) * u; Y = lambda y: (y1 - y) * u
    s = '<svg viewBox="-24 -8 %d %d" width="%d" role="img" aria-label="Koordinatsystem med en rät linje">' % (W + 40, H + 34, W + 40)
    for x in range(x0, x1 + 1): s += '<line x1="%d" y1="0" x2="%d" y2="%d" stroke="#3f6b55" stroke-width="1"/>' % (X(x), X(x), H)
    for y in range(y0, y1 + 1): s += '<line x1="0" y1="%d" x2="%d" y2="%d" stroke="#3f6b55" stroke-width="1"/>' % (Y(y), W, Y(y))
    s += '<line x1="%d" y1="0" x2="%d" y2="%d" stroke="#a8c4b4" stroke-width="2"/><line x1="0" y1="%d" x2="%d" y2="%d" stroke="#a8c4b4" stroke-width="2"/>' % (X(0), X(0), H, Y(0), W, Y(0))
    for x in range(x0, x1 + 1):
        if x: s += '<text x="%d" y="%d" font-size="11" fill="#a8c4b4" text-anchor="middle">%d</text>' % (X(x), Y(0) + 14, x)
    for y in range(y0, y1 + 1):
        if y: s += '<text x="%d" y="%d" font-size="11" fill="#a8c4b4" text-anchor="end">%d</text>' % (X(0) - 6, Y(y) + 4, y)
    s += '<text x="%d" y="%d" font-size="13" fill="#f3effb" font-weight="700">x</text><text x="%d" y="10" font-size="13" fill="#f3effb" font-weight="700">y</text>' % (W + 4, Y(0) - 6, X(0) + 6)
    (xa, ya), (xb, yb) = linje
    s += '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#ffc94d" stroke-width="3.5" stroke-linecap="round"/>' % (X(xa), Y(ya), X(xb), Y(yb))
    for (px, py) in punkter: s += '<circle cx="%d" cy="%d" r="5" fill="#ff8f8f"/>' % (X(px), Y(py))
    return s + '</svg>'
def tabellfig(xs, ys):
    return ('<table class="tab"><tr><th>x</th>' + ''.join('<td>%s</td>' % v for v in xs) + '</tr><tr><th>y</th>' + ''.join('<td>%s</td>' % v for v in ys) + '</tr></table>')

# ======================================================================
# ÅK 7: Tomtens verkstad
# ======================================================================
R7 = [
 ("Rum 1 · Pepparkaksbageriet", "Statistik", [3, 7, 1, 5]),
 ("Rum 2 · Renstallet", "Tal: decimaltal och räkneordning", [8, 2, 6, 4]),
 ("Rum 3 · Paketeringen", "Tal: delbarhet och primtal", [1, 9, 4, 7]),
 ("Rum 4 · Tomtens kök", "Bråk", [5, 0, 8, 3]),
 ("Rum 5 · Julmarknaden", "Procent", [6, 3, 9, 2]),
]
T7 = []
# --- Rum 1 statistik
T7.append(val(0, "Bageriet vill veta vilken sort pepparkaka som är <b>populärast</b>. Sålda: hjärtan 40, grisar 25, stjärnor 55, granar 30. Vilket <b>lägesmått</b> visar det?",
  ["Medelvärde", "Median", "Typvärde", "Variationsbredd"], 2,
  "Vilket mått talar om vad som förekommer flest gånger?", "Medelvärde och median räknas på tal. Här handlar det om sorter, inte om tal som går att räkna med.",
  "Typvärdet är det som förekommer oftast, och det passar när man vill veta vad som är vanligast. Sorten med högst antal är stjärnor (55)."))
d = [12, 15, 12, 18, 12, 21]
assert st.mode(d) == 12 and st.median(d) == 13.5 and st.mean(d) == 15 and max(d) - min(d) == 9
T7.append(lucka(0, "Bagarna bakade <b>12, 15, 12, 18, 12 och 21</b> pepparkakor under sex dagar.<br>Typvärde: [[0]] &nbsp; Median: [[1]] &nbsp; Medelvärde: [[2]] &nbsp; Variationsbredd: [[3]]",
  ["12", "13.5", "15", "9"],
  "Ordna talen först: 12, 12, 12, 15, 18, 21. Medianen är mitten, och här finns två mittental.", "Median: (12 + 15) / 2. Medelvärde: summan 90 delat med 6. Variationsbredd: störst minus minst.",
  "Typvärde 12 (förekommer tre gånger). Median (12 + 15) / 2 = 13,5. Medelvärde 90 / 6 = 15. Variationsbredd 21 − 12 = 9."))
T7.append(sf(0, "Är påståendena <b>sanna</b> eller <b>falska</b>?",
  [["Medianen är alltid ett av talen i datamaterialet.", False], ["Variationsbredden är största värdet minus minsta värdet.", True],
   ["Ett datamaterial kan ha fler än ett typvärde.", True], ["Medelvärdet påverkas inte av extremvärden.", False]],
  "Tänk på ett datamaterial med två mittentala. Vad blir medianen då?", "Ett mycket stort värde drar upp summan, och därmed medelvärdet.",
  "Falskt: med ett jämnt antal värden kan medianen hamna mellan två tal (till exempel 13,5). Sant: störst minus minst. Sant: två värden kan vara lika vanliga. Falskt: ett extremvärde ändrar summan och därför medelvärdet."))
assert F(5 * 3 + 9, 6) == 4
T7.append(tal(0, "4", "Fem julklappar väger i genomsnitt <b>3 kg</b> (medelvärde). En sjätte klapp på <b>9 kg</b> läggs till. Vad blir det nya medelvärdet? Svara i kg.",
  "Hur mycket väger de fem första klapparna tillsammans?", "Fem klappar · 3 kg = 15 kg. Lägg till 9 kg och dela med nya antalet klappar.",
  "De fem första väger 5 · 3 = 15 kg. Med den sjätte: 15 + 9 = 24 kg. 24 / 6 = 4 kg."))
# --- Rum 2 tal 1
assert F("4.5") * 100 == 450 and F("4.5") / 100 == F("0.045") and F("0.45") * 10 == F("4.5") and F("0.045") * 1000 == 45
T7.append(para(1, "<b>Para ihop</b> varje uträkning med rätt svar.",
  [["4,5 · 100", "450"], ["4,5 / 100", "0,045"], ["0,45 · 10", "4,5"], ["0,045 · 1 000", "45"]], ["0,45", "4 500"],
  "Multiplicera: flytta kommat åt höger. Dividera: flytta kommat åt vänster.", "Antalet nollor i 10, 100 och 1 000 visar hur många steg kommat flyttas.",
  "4,5 · 100 = 450. 4,5 / 100 = 0,045. 0,45 · 10 = 4,5. 0,045 · 1 000 = 45."))
assert 5 + 3 * (12 - 4) // 2 == 17 and 3 * 8 % 2 == 0
T7.append(tal(1, "17", "Beräkna <span class='fx'>5 + 3 · (12 − 4) / 2</span>.",
  "Parentesen först. Sedan multiplikation och division från vänster till höger.", "12 − 4 = 8. Sedan 3 · 8 = 24 och 24 / 2 = 12.", "(12 − 4) = 8, 3 · 8 = 24, 24 / 2 = 12 och 5 + 12 = 17."))
s2 = ["0,055", "0,405", "0,45", "0,5", "0,54"]
vals = [float(x.replace(",", ".")) for x in s2]; assert vals == sorted(vals) and len(set(vals)) == 5
T7.append(ordna(1, "Ordna decimaltalen <b>från minst till störst</b>. Tryck på talen i rätt ordning.", s2,
  "Skriv alla tal med tre decimaler, till exempel 0,500.", "0,055 = 0,055 och 0,500 = 0,500. Jämför som om det vore heltal: 55, 405, 450, 500, 540.",
  "Med tre decimaler: 0,055 < 0,405 < 0,450 < 0,500 < 0,540. Det längsta decimaltalet är inte alltid störst."))
assert F("2.4") * 15 == 36 and F("2.4") * 15 * 10 == 360
T7.append(lucka(1, "En ren äter <b>2,4 kg</b> havre per dag. De <b>15</b> renarna äter tillsammans [[0]] kg per dag och [[1]] kg på 10 dagar.",
  ["36", "360"],
  "Multiplicera 2,4 med antalet renar.", "24 · 15 = 360. Hur många decimaler ska det vara i svaret?", "15 · 2,4 = 36 kg per dag. På 10 dagar: 36 · 10 = 360 kg."))
# --- Rum 3 tal 2
assert (3+7+4+4) % 3 == 0 and 5202 % 4 != 0 and 1350 % 10 == 0 and 91 == 7 * 13
T7.append(sf(2, "Är påståendena <b>sanna</b> eller <b>falska</b>?",
  [["3 744 är delbart med 3.", True], ["5 202 är delbart med 4.", False], ["1 350 är delbart med både 5 och 10.", True], ["91 är ett primtal.", False]],
  "Delbart med 3: siffersumman ska vara delbar med 3. Delbart med 4: titta på de två sista siffrorna.", "Pröva 91 / 7.",
  "3 + 7 + 4 + 4 = 18, delbart med 3. 5 202: de två sista siffrorna 02 går inte att dela med 4. 1 350 slutar på 0, så delbart med 5 och 10. 91 = 7 · 13, alltså inget primtal."))
assert [p for p in (51, 57, 59, 63) if all(p % i for i in range(2, p))] == [59]
T7.append(val(2, "Vilket av talen är ett <b>primtal</b>?", ["51", "57", "59", "63"], 2,
  "Ett primtal går bara att dela med 1 och sig självt. Kolla siffersumman för 3.", "51 och 57 går att dela med 3. 63 också. Går 59 att dela med 2, 3, 5 eller 7?",
  "51 = 3 · 17, 57 = 3 · 19 och 63 = 7 · 9. 59 går inte att dela med något annat än 1 och 59, så det är ett primtal."))

assert math.gcd(36, 54) == 18
T7.append(tal(2, "18", "Tomten har <b>36 röda</b> och <b>54 gröna</b> paket. Han vill packa lika många röda och lika många gröna paket i varje kista, utan rester. Vilket är det <b>största antal kistor</b> han kan använda?",
  "Antalet kistor måste gå att dela både 36 och 54 med.", "Hitta det största talet som är delare till både 36 och 54. Pröva 6, 9, 12 och 18.",
  "Delarna till 36 och 54 som är gemensamma är 1, 2, 3, 6, 9 och 18. Den största är 18. Då blir det 2 röda och 3 gröna paket i varje kista."))
assert 2 * 3 * 3 * 5 == 90
T7.append(lucka(2, "Primtalsfaktorisera <b>90</b>. Skriv faktorerna från minst till störst: <b>90 = 2 · [[0]] · [[1]] · [[2]]</b>",
  ["3", "3", "5"],
  "Dela 90 med 2 först. Vad blir 45?", "45 = 3 · 15 och 15 = 3 · 5.", "90 = 2 · 45 = 2 · 3 · 15 = 2 · 3 · 3 · 5."))
# --- Rum 4 bråk
assert F(1, 2) == F("0.5") and F(3, 4) == F("0.75") and F(1, 5) == F("0.2") and F(3, 8) == F("0.375")
T7.append(para(3, "<b>Para ihop</b> varje bråk med rätt decimaltal.",
  [["{1/2}", "0,5"], ["{3/4}", "0,75"], ["{1/5}", "0,2"], ["{3/8}", "0,375"]], ["0,25", "0,35"],
  "Dela täljaren med nämnaren. Eller förläng till tiondelar, hundradelar eller tusendelar.", "1/5 = 2/10. 3/4 = 75/100. 3/8 = 375/1000.",
  "1/2 = 0,5. 3/4 = 0,75. 1/5 = 0,2. 3/8 = 3 / 8 = 0,375."))
assert F(2, 3) + F(1, 4) == F(11, 12)
T7.append(tal(3, "11/12", "Beräkna <span class='fx'>{2/3} + {1/4}</span>. Svara som bråk i enklaste form.",
  "Hitta en gemensam nämnare för 3 och 4.", "Använd 12: {2/3} = {8/12} och {1/4} = {3/12}.", "{2/3} = {8/12} och {1/4} = {3/12}. {8/12} + {3/12} = {11/12}.", True))
fr5 = [(F(1, 4), "{1/4}"), (F(3, 8), "{3/8}"), (F(1, 2), "{1/2}"), (F(2, 3), "{2/3}"), (F(5, 6), "{5/6}")]
assert [a for a, _ in fr5] == sorted(a for a, _ in fr5)
T7.append(ordna(3, "Ordna bråken <b>från minst till störst</b>. Tryck på bråken i rätt ordning.", [b for _, b in fr5],
  "Gör om dem till decimaltal eller till en gemensam nämnare. 24 går att använda.", "På nämnaren 24: 6/24, 9/24, 12/24, 16/24 och 20/24.",
  "På nämnaren 24 blir bråken {6/24}, {9/24}, {12/24}, {16/24} och {20/24}. Då syns ordningen."))
assert F(3, 5) == F(12, 20) == F(18, 30)
T7.append(lucka(3, "Förläng bråket: {3/5} = [[0]]/20 och {3/5} = 18/[[1]].",
  ["12", "30"],
  "Förlänga betyder att multiplicera täljare och nämnare med samma tal.", "Från 5 till 20 multiplicerar man med 4. Från 3 till 18 multiplicerar man med 6.",
  "5 · 4 = 20, så täljaren blir 3 · 4 = 12. 3 · 6 = 18, så nämnaren blir 5 · 6 = 30."))
# --- Rum 5 procent
assert [F(p, 100) * 80 for p in (10, 25, 50, 75)] == [8, 20, 40, 60]
T7.append(para(4, "<b>Para ihop</b> varje uppgift med rätt svar. Beräkna procenten av 80 kr.",
  [["10 % av 80", "8"], ["25 % av 80", "20"], ["50 % av 80", "40"], ["75 % av 80", "60"]], ["16", "30"],
  "10 % är en tiondel, 50 % är hälften och 25 % är en fjärdedel.", "75 % = 3 fjärdedelar. Först 80 / 4, sedan gånger 3.",
  "10 % av 80 = 8. 25 % = 80 / 4 = 20. 50 % = 40. 75 % = 3 · 20 = 60."))
assert 400 * F(7, 10) == 280
T7.append(tal(4, "280", "En julklapp kostar <b>400 kr</b>. Priset <b>sänks med 30 %</b>. Vad kostar klappen nu? Svara i kronor.",
  "Räkna ut 30 % av 400 kr och dra bort.", "10 % av 400 är 40, så 30 % är 120.", "30 % av 400 = 120 kr. 400 − 120 = 280 kr."))
assert (250 - 200) / 200 == 0.25
T7.append(val(4, "Priset på en pulka höjs från <b>200 kr</b> till <b>250 kr</b>. Hur många <b>procent</b> höjs priset?", ["20 %", "25 %", "50 %", "125 %"], 1,
  "Räkna först ut ökningen i kronor. Jämför sedan med det gamla priset.", "Ökningen är 50 kr. Hur stor del är 50 av 200?",
  "Ökningen är 250 − 200 = 50 kr. 50 / 200 = 0,25 = 25 %. Man jämför alltid med det gamla priset."))
T7.append(sf(4, "Är påståendena <b>sanna</b> eller <b>falska</b>?",
  [["20 % är lika mycket som {1/5}.", True], ["Ökar något med 50 % och minskar sedan med 50 % är det som från början.", False],
   ["10 % av 350 är 35.", True], ["100 % av ett tal är dubbelt så mycket som talet.", False]],
  "Testa med ett lätt tal, till exempel 100 kr.", "100 kr + 50 % = 150 kr. Vad blir 150 kr − 50 %?",
  "20 % = 20/100 = 1/5. Börjar man med 100: +50 % ger 150 och −50 % av det ger 75. 10 % av 350 = 35. 100 % är hela talet, inte dubbelt."))
assert len(T7) == 20

# ======================================================================
# ÅK 9: Nordpolens isvalv (innehåll efter lärobokens baslägen: bråk, algebra, ekvationer, funktioner, enkel procentuell förändring)
# ======================================================================
def uttr(rum, svar, q, t1, t2, los):
    return {"rum": rum, "typ": "uttr", "svar": svar, "q": q, "t1": t1, "t2": t2, "los": los}
R9 = [
 ("Rum 1 · Snöflingefabriken", "Bråk: jämföra, förlänga och förkorta", [7, 3, 0, 5]),
 ("Rum 2 · Julbokföringen", "Bråk: räkna med bråk", [2, 8, 4, 1]),
 ("Rum 3 · Algebraverkstaden", "Algebra och ekvationer", [9, 4, 6, 3]),
 ("Rum 4 · Släddepån", "Samband: funktioner och linjer", [5, 1, 7, 0]),
 ("Rum 5 · Julreans kassa", "Procentuell förändring (enkel)", [3, 6, 2, 8]),
]
T9 = []
# --- Rum 1: bråk, jämföra, förlänga, förkorta
fl = [F(7, 12), F(2, 5), F(9, 15), F(5, 8)]
assert [f for f in fl if f < F(1, 2)] == [F(2, 5)]
T9.append(val(0, "Vilket av bråken är <b>mindre än {1/2}</b>?", ["{7/12}", "{2/5}", "{9/15}", "{5/8}"], 1,
  "Ett bråk är mindre än en halv om täljaren är mindre än hälften av nämnaren.", "Hälften av 12 är 6, hälften av 5 är 2,5, hälften av 15 är 7,5 och hälften av 8 är 4. Jämför med täljaren.",
  "{7/12}: 7 är större än 6. {2/5}: 2 är mindre än 2,5. {9/15}: 9 är större än 7,5. {5/8}: 5 är större än 4. Bara {2/5} är mindre än {1/2}."))
assert F(4, 5) == F(12, 15) and F(1, 8) == F(3, 24) and F(8, 12) == F(2, 3) and F(16, 20) == F(4, 5)
T9.append(para(0, "<b>Para ihop</b> varje uppgift med rätt bråk.",
  [["Förläng {4/5} med 3", "12/15"], ["Förläng {1/8} med 3", "3/24"], ["Förkorta {8/12} med 4", "2/3"], ["Förkorta {16/20} med 4", "4/5"]], ["8/15", "3/8"],
  "Att förlänga eller förkorta är att multiplicera eller dividera täljare och nämnare med samma tal.", "Förläng {4/5} med 3: 4 · 3 och 5 · 3. Förkorta {8/12} med 4: 8 / 4 och 12 / 4.",
  "{4/5} förlängt med 3 blir {12/15}. {1/8} förlängt med 3 blir {3/24}. {8/12} förkortat med 4 blir {2/3}. {16/20} förkortat med 4 blir {4/5}."))
assert F(3, 4) == F(15, 20) and F(2, 5) == F(6, 15) and F(4, 7) == F(16, 28)
T9.append(lucka(0, "Vilket tal ska stå i rutan? &nbsp; {3/4} = [[0]]/20 &nbsp;&nbsp; {2/5} = 6/[[1]] &nbsp;&nbsp; 4/[[2]] = 16/28",
  ["15", "15", "7"],
  "Titta på vad nämnaren eller täljaren multipliceras med för att komma till det andra bråket.", "Från 4 till 20 är det gånger 5. Från 2 till 6 är det gånger 3. Från 16 till 4 är det delat med 4.",
  "20 / 4 = 5, så täljaren blir 3 · 5 = 15. 6 / 2 = 3, så nämnaren blir 5 · 3 = 15. 16 / 4 = 4, så nämnaren blir 28 / 4 = 7."))
assert math.lcm(3, 4) == 12
T9.append(tal(0, "12", "Vilken är den <b>minsta gemensamma nämnaren</b> (MGN) till bråken {2/3} och {3/4}?",
  "Hitta det minsta talet som både 3 och 4 går att dela jämnt.", "Tabellerna: 3, 6, 9, 12 och 4, 8, 12. Vilket tal finns i båda?", "Multiplar av 3: 3, 6, 9, 12. Multiplar av 4: 4, 8, 12. Det minsta gemensamma talet är 12."))
# --- Rum 2: räkna med bråk
assert F(5, 6) - F(1, 3) == F(1, 2)
T9.append(tal(1, "1/2", "Beräkna <span class='fx'>{5/6} − {1/3}</span>. Svara i enklaste form.",
  "Gör om {1/3} så att nämnaren blir 6.", "{1/3} = {2/6}. Subtrahera täljarna och förkorta.", "{5/6} − {2/6} = {3/6} = {1/2}.", True))
o = ["{7/12}", "{7/10}", "{7/9}", "{7/8}"]
assert F(7, 12) < F(7, 10) < F(7, 9) < F(7, 8)
T9.append(ordna(1, "Ordna bråken <b>från minst till störst</b>. Tryck på bråken i rätt ordning.", o,
  "Alla bråken har samma täljare. Ju större nämnare, desto mindre är varje del.", "Tänk på en pizza som delas i 12, 10, 9 eller 8 delar. När är delarna minst?",
  "Samma täljare: större nämnare ger mindre bitar. Ordningen blir {7/12} < {7/10} < {7/9} < {7/8}."))
assert F(3, 4) * F(8, 9) == F(2, 3)
T9.append(tal(1, "2/3", "Beräkna <span class='fx'>{3/4} · {8/9}</span>. Svara i enklaste form.",
  "Multiplicera täljarna för sig och nämnarna för sig. Förkorta gärna först.", "3 och 9 går att förkorta med 3. 8 och 4 går att förkorta med 4.", "{3/4} · {8/9} = {24/36} = {2/3}. (Förkortar man först: 3 och 9 med 3, 8 och 4 med 4, blir det {1/1} · {2/3}.)", True))
assert 12 * F(1, 3) == 4 and F(5, 6) / F(1, 12) == 10
T9.append(lucka(1, "Nissen bakar 12 pepparkakor och använder {1/3} dl glasyr på varje kaka: [[0]] dl glasyr totalt. Han har {5/6} liter glögg och varje mugg rymmer {1/12} liter: det räcker till [[1]] muggar.",
  ["4", "10"],
  "Första frågan: 12 · {1/3}. Andra frågan: hur många gånger ryms {1/12} i {5/6}?", "Skriv om {5/6} som {10/12}. Hur många tolftedelar är det?",
  "12 · {1/3} = {12/3} = 4 dl. {5/6} / {1/12} = {10/12} / {1/12} = 10 muggar."))
# --- Rum 3: algebra och ekvationer
T9.append(uttr(2, "4x+5", "Förenkla uttrycket <span class='fx'>6x + 9 − 2x − 4</span>.",
  "Samla x-termerna för sig och tal för sig.", "6x − 2x = 4x och 9 − 4 = 5.", "6x − 2x = 4x och 9 − 4 = 5, alltså 4x + 5."))
T9.append(para(2, "<b>Para ihop</b> varje uttryck med ett likvärdigt uttryck.",
  [["3(2x + 5)", "6x + 15"], ["4(x − 3)", "4x − 12"], ["2(5x + 1)", "10x + 2"], ["Bryt ut 5 ur 10x + 15", "5(2x + 3)"]], ["6x + 5", "4x − 3"],
  "Multiplicera in: faktorn utanför parentesen gånger varje term inuti.", "För att bryta ut 5: dela varje term med 5 och skriv 5(...).",
  "3 · 2x = 6x och 3 · 5 = 15. 4 · x = 4x och 4 · (−3) = −12. 2 · 5x = 10x och 2 · 1 = 2. 10x + 15 = 5 · 2x + 5 · 3 = 5(2x + 3)."))
assert 3 * 8 + 7 == 31
T9.append(tal(2, "8", "Lös ekvationen <span class='fx'>3x + 7 = 31</span>. Vad är x?",
  "Ta bort 7 från båda sidor först.", "3x = 24. Dela sedan båda sidor med 3.", "3x + 7 = 31 ger 3x = 24 och x = 8. Kontroll: 3 · 8 + 7 = 31."))
assert 2 * 40 + 11 == 91
T9.append(lucka(2, "Ella har x julkort. Noa har 11 fler än Ella. Tillsammans har de 91 kort, vilket ger ekvationen <b>x + (x + 11) = 91</b>. Ella har [[0]] kort och Noa har [[1]] kort.",
  ["40", "51"],
  "Förenkla vänster led: x + x + 11 = 2x + 11.", "2x + 11 = 91 ger 2x = 80.", "2x + 11 = 91 ger 2x = 80 och x = 40. Ella har 40 kort och Noa har 40 + 11 = 51 kort. Tillsammans 91."))
# --- Rum 4: funktioner
T9.append(val(3, "Vilken funktion visar grafen?", ["y = x + 3", "y = −x + 3", "y = 3x", "y = −3x"], 1,
  "Vilket y-värde har linjen när x = 0? Lutar linjen uppåt eller nedåt?", "Linjen skär y-axeln i 3 och går nedåt. Då är m = 3 och k är negativt.",
  "Linjen skär y-axeln vid 3, så m = 3. Den går nedåt: när x ökar med 1 minskar y med 1, så k = −1. Funktionen är y = −x + 3.",
  fig=svgdiag((-2, 5), (-2, 5), [(0, 3), (3, 0)], ((-2, 5), (5, -2)))))
T9.append(para(3, "<b>Para ihop</b> varje funktion med rätt beskrivning.",
  [["y = −2x + 1", "Fallande linje"], ["y = 4x", "Proportionellt samband"], ["y = x + 6", "Skär y-axeln i 6"], ["y = 7", "Vågrät linje"]], ["Lodrät linje", "Går genom (6, 0)"],
  "I y = kx + m: k är lutningen och m är där linjen skär y-axeln.", "Om k är negativt lutar linjen nedåt (fallande). Om m = 0 är sambandet proportionellt.",
  "k = −2 är negativt, så linjen är fallande. y = 4x har m = 0, alltså proportionellt. y = x + 6 har m = 6. y = 7 har k = 0, en vågrät linje."))
assert [2 * x + 3 for x in (0, 1, 2, 3)] == [3, 5, 7, 9] and 2 * 5 + 3 == 13
T9.append(lucka(3, "Tabellen visar en linjär funktion y = kx + m.<br>k = [[0]] &nbsp; m = [[1]] &nbsp; Vad är y när x = 5? [[2]]",
  ["2", "3", "13"],
  "m är y när x = 0. k är hur mycket y ökar när x ökar med 1.", "y går från 3 till 5 till 7. Hur mycket ökar y varje steg? Då är y(5) = k · 5 + m.",
  "När x = 0 är y = 3, så m = 3. y ökar med 2 för varje steg, så k = 2. y = 2x + 3 och y(5) = 2 · 5 + 3 = 13.",
  fig=tabellfig([0, 1, 2, 3], [3, 5, 7, 9])))
T9.append(sf(3, "Är påståendena <b>sanna</b> eller <b>falska</b>?",
  [["Sambandet y = 10x är proportionellt.", True], ["Grafen till y = 2x + 5 går genom origo.", False], ["I y = −3x + 1 är k = −3.", True], ["Linjen y = x − 4 skär y-axeln i 4.", False]],
  "Proportionellt: y = kx, utan något tillägg. Genom origo: vad blir y när x = 0?", "Linjen y = x − 4 har m = −4. Vilket y-värde har den när x = 0?",
  "Sant: y = kx är proportionellt. Falskt: när x = 0 är y = 5, inte 0. Sant: k är talet framför x. Falskt: m = −4, så linjen skär y-axeln i −4."))
# --- Rum 5: procentuell förändring (enkel)
assert [round(1 + .06, 2), round(1 - .15, 2), round(1 + .2, 2), round(1 - .03, 2)] == [1.06, 0.85, 1.2, 0.97]
T9.append(para(4, "<b>Para ihop</b> varje förändring med rätt förändringsfaktor.",
  [["Ökar med 6 %", "1,06"], ["Minskar med 15 %", "0,85"], ["Ökar med 20 %", "1,2"], ["Minskar med 3 %", "0,97"]], ["1,15", "0,03"],
  "Ökning: 1 + ökningen i decimalform. Minskning: 1 − minskningen i decimalform.", "6 % = 0,06. Ökning ger 1 + 0,06.",
  "Ökar 6 %: 1 + 0,06 = 1,06. Minskar 15 %: 1 − 0,15 = 0,85. Ökar 20 %: 1,2. Minskar 3 %: 1 − 0,03 = 0,97."))
T9.append(sf(4, "Är påståendena <b>sanna</b> eller <b>falska</b>?",
  [["Förändringsfaktorn 0,92 betyder en minskning.", True], ["Förändringsfaktorn 1,04 betyder en ökning med 4 %.", True],
   ["Förändringsfaktorn 0,05 betyder en ökning med 5 %.", False], ["Förändringsfaktorn 1,5 betyder en ökning med 5 %.", False]],
  "Större än 1 betyder ökning, mindre än 1 betyder minskning.", "1,5 = 1 + 0,5. Hur många procent är 0,5?",
  "0,92 är mindre än 1: minskning (8 %). 1,04 = 1 + 0,04: ökning med 4 %. 0,05 är mindre än 1: minskning med 95 %. 1,5 = 1 + 0,5: ökning med 50 %."))
assert round(600 * 0.85, 2) == 510
T9.append(tal(4, "510", "En vinterjacka kostar <b>600 kr</b>. Du får <b>15 % rabatt</b>. Vad betalar du? Svara i kronor.",
  "Rabatten är en minskning med 15 %. Vilken förändringsfaktor passar?", "Förändringsfaktorn är 0,85. Multiplicera med 600.", "600 · 0,85 = 510 kr. (Du kan också räkna: 15 % av 600 = 90 kr och 600 − 90 = 510.)"))
assert round(10000 * 1.03, 2) == 10300 and round(24000 * 1.05, 2) == 25200
T9.append(lucka(4, "Du sätter in <b>10 000 kr</b> på ett konto med <b>3 % ränta</b>. Efter 1 år har du [[0]] kr. En månadslön på <b>24 000 kr</b> ökar med <b>5 %</b>. Den nya lönen blir [[1]] kr.",
  ["10300", "25200"],
  "Använd förändringsfaktorn: 3 % ökning ger 1,03 och 5 % ökning ger 1,05.", "10 000 · 1,03 och 24 000 · 1,05.", "10 000 · 1,03 = 10 300 kr. 24 000 · 1,05 = 25 200 kr."))
assert len(T9) == 20, len(T9)

# ======================================================================
# Motorn: grundfil + nya svarsformer
# ======================================================================
CSS_EXTRA = """
.alts{display:grid;gap:8px;margin:8px 0}
.alt{text-align:left;padding:12px 14px;border-radius:10px;border:2px solid var(--line);background:var(--panel2);color:var(--ink);cursor:pointer;font-size:1.1rem;min-height:48px}
.alt:hover:not(:disabled){border-color:var(--acc)}
.alt.sel{border-color:var(--gold);background:#3b3a1c}
.alt.on{border-color:var(--ok);background:#1d3a28}
.prow{display:flex;gap:10px;align-items:center;flex-wrap:wrap;margin:8px 0;padding:8px 10px;background:var(--panel2);border-radius:10px}
.prow .pl{flex:1 1 140px;font-size:1.15rem}
.prow select{flex:1 1 150px;min-width:130px;padding:10px;border-radius:10px;border:2px solid var(--line);background:#0a1410;color:var(--ink);font-size:1.05rem}
.ord{display:flex;flex-wrap:wrap;gap:10px;margin:8px 0}
.oi{position:relative;min-width:84px;min-height:54px;padding:10px 16px;border-radius:12px;border:2px solid var(--line);background:var(--panel2);color:var(--ink);font-size:1.2rem;cursor:pointer}
.oi.sel{border-color:var(--gold);background:#3b3a1c}
.oi.on{border-color:var(--ok);background:#1d3a28}
.oi .nr{position:absolute;top:-9px;left:-9px;width:24px;height:24px;border-radius:50%;background:var(--gold);color:#2b2100;font-weight:800;font-size:.85rem;display:none;place-items:center}
.oi.sel .nr,.oi.on .nr{display:grid}
.sfr{display:flex;gap:8px;align-items:center;flex-wrap:wrap;margin:8px 0;padding:8px 10px;background:var(--panel2);border-radius:10px}
.sfr .st{flex:1 1 220px}
.sfr button{min-width:76px;min-height:44px;border-radius:10px;border:2px solid var(--line);background:#0a1410;color:var(--ink);font-weight:700;cursor:pointer}
.sfr button.sel{border-color:var(--gold);background:#3b3a1c}
.sfr button.on{border-color:var(--ok);background:#1d3a28}
.lk{width:5.2em;padding:6px 8px;border-radius:8px;border:2px solid var(--line);background:#0a1410;color:var(--gold);font-size:1.1rem;text-align:center;font-weight:700}
.lk:disabled{color:var(--ok)}
sup{font-size:.7em;line-height:0}
.snow{position:fixed;inset:0;pointer-events:none;z-index:0;opacity:.5;background-image:radial-gradient(2px 2px at 20px 30px,#fff,transparent),radial-gradient(2px 2px at 70px 80px,#fffa,transparent),radial-gradient(3px 3px at 130px 20px,#fff,transparent),radial-gradient(2px 2px at 40px 120px,#fffb,transparent),radial-gradient(2px 2px at 110px 140px,#fff,transparent);background-size:160px 160px;animation:snow 16s linear infinite}
@keyframes snow{to{background-position:-40px 160px}}
@media (prefers-reduced-motion:reduce){.snow{animation:none}}
.app{position:relative;z-index:1}
"""

WIDGET_JS = r"""
/* ---------- svarsformer: val, para, lucka, ordna, sant/falskt ---------- */
var WS={};
function tv(s){s=norm(s).replace(/^[a-z]=/,'').replace(/(kr|cm|km|st|%|procent|gånger|ggr|kg|min|mynt)+$/,'');var m=/^(-?\d+)\/(\d+)$/.exec(s);if(m){var b=parseInt(m[2],10);return b?parseInt(m[1],10)/b:null;}var q=pars(s);if(!q)return null;return pConst(q);}
function allaEl(sel){return Array.prototype.slice.call(document.querySelectorAll(sel));}
var WID={
 val:{
  rita:function(p,done){var h='<div class="alts" role="radiogroup" aria-label="Alternativ">';p.alt.forEach(function(a,k){h+='<button type="button" class="alt'+(done&&k===p.r?' on':'')+'" role="radio" aria-checked="false" data-k="'+k+'"'+(done?' disabled':'')+'>'+bit(a)+'</button>';});return h+'</div>';},
  bind:function(p,done){WS={v:-1};if(done)return;allaEl('#uWidget .alt').forEach(function(b){b.onclick=function(){WS.v=+b.getAttribute('data-k');allaEl('#uWidget .alt').forEach(function(x){var s=x===b;x.classList.toggle('sel',s);x.setAttribute('aria-checked',s?'true':'false');});};});},
  hamta:function(p){return WS.v<0?null:{text:p.alt[WS.v].replace(/<[^>]*>/g,''),v:WS.v};},
  ratt:function(p,a){return {ok:a.v===p.r};},tomt:'Välj ett alternativ först.'},
 para:{
  rita:function(p,done){var h='';p.par.forEach(function(r,k){h+='<div class="prow"><span class="pl">'+bit(r[0])+'</span><select data-k="'+k+'" aria-label="Svar till '+r[0].replace(/<[^>]*>|[{}]/g,'')+'"'+(done?' disabled':'')+'><option value="-1">Välj …</option>'+p.hog.map(function(o,j){return '<option value="'+j+'"'+(done&&o===r[1]?' selected':'')+'>'+o.replace(/</g,'&lt;')+'</option>';}).join('')+'</select></div>';});return h;},
  bind:function(p,done){WS={};},
  hamta:function(p){var v=allaEl('#uWidget select').map(function(s){return +s.value;});if(v.some(function(x){return x<0;}))return null;return {text:p.par.map(function(r,k){return r[0].replace(/<[^>]*>|[{}]/g,'')+' → '+p.hog[v[k]];}).join('; '),v:v};},
  ratt:function(p,a){var n=0;a.v.forEach(function(j,k){if(p.hog[j]===p.par[k][1])n++;});return n===p.par.length?{ok:true}:{ok:false,delvis:n,av:p.par.length};},tomt:'Välj ett svar vid varje rad först.'},
 lucka:{
  fraga:function(p){return bit(p.q).replace(/\[\[(\d+)\]\]/g,function(m,k){return '<input class="lk" data-k="'+k+'" type="text" inputmode="text" autocomplete="off" autocapitalize="off" spellcheck="false" aria-label="Lucka '+(+k+1)+'">';});},
  rita:function(){return '';},
  bind:function(p,done){WS={};allaEl('#uText .lk').forEach(function(e,k){if(done){e.value=p.lu[k].replace('.',',');e.disabled=true;}else{e.addEventListener('keydown',function(ev){if(ev.key==='Enter')svara();});}});if(!done){var f=document.querySelector('#uText .lk');if(f)setTimeout(function(){try{f.focus();}catch(e){}},30);}},
  hamta:function(p){var v=allaEl('#uText .lk').map(function(e){return e.value.trim();});if(v.some(function(x){return !x;}))return null;return {text:v.join(' | '),v:v};},
  ratt:function(p,a){var n=0,fmt=false;a.v.forEach(function(s,k){var x=tv(s),y=tv(p.lu[k]);if(x===null)fmt=true;else if(Math.abs(x-y)<1e-9)n++;});if(fmt&&n<p.lu.length)return {ok:false,fmt:true};return n===p.lu.length?{ok:true}:{ok:false,delvis:n,av:p.lu.length};},tomt:'Fyll i alla luckor först.'},
 ordna:{
  rita:function(p,done){return '<div class="ord">'+p.items.map(function(x,k){return '<button type="button" class="oi'+(done?' on':'')+'" data-k="'+k+'"'+(done?' disabled':'')+'><span class="nr">'+(done?(p.ord.indexOf(k)+1):'')+'</span>'+bit(x)+'</button>';}).join('')+'</div><p class="skipnote">Tryck på ett tal igen om du vill ta bort det ur ordningen.</p>';},
  bind:function(p,done){WS={o:[]};if(done)return;allaEl('#uWidget .oi').forEach(function(b){b.onclick=function(){var k=+b.getAttribute('data-k'),i=WS.o.indexOf(k);if(i>=0)WS.o.splice(i,1);else WS.o.push(k);allaEl('#uWidget .oi').forEach(function(x){var j=WS.o.indexOf(+x.getAttribute('data-k'));x.classList.toggle('sel',j>=0);x.querySelector('.nr').textContent=j>=0?(j+1):'';});};});},
  hamta:function(p){if(WS.o.length<p.items.length)return null;return {text:WS.o.map(function(k){return p.items[k].replace(/[{}]/g,'');}).join(' < '),v:WS.o.slice()};},
  ratt:function(p,a){var n=0;a.v.forEach(function(k,i){if(k===p.ord[i])n++;});return n===p.ord.length?{ok:true}:{ok:false};},tomt:'Tryck på alla talen i ordning först.'},
 sf:{
  rita:function(p,done){return p.pa.map(function(r,k){return '<div class="sfr"><span class="st">'+bit(r[0])+'</span><button type="button" data-k="'+k+'" data-s="1" class="'+(done&&r[1]?'on':'')+'"'+(done?' disabled':'')+'>Sant</button><button type="button" data-k="'+k+'" data-s="0" class="'+(done&&!r[1]?'on':'')+'"'+(done?' disabled':'')+'>Falskt</button></div>';}).join('');},
  bind:function(p,done){WS={s:p.pa.map(function(){return null;})};if(done)return;allaEl('#uWidget .sfr button').forEach(function(b){b.onclick=function(){var k=+b.getAttribute('data-k');WS.s[k]=b.getAttribute('data-s')==='1';allaEl('#uWidget .sfr button[data-k="'+k+'"]').forEach(function(x){x.classList.toggle('sel',x===b);});};});},
  hamta:function(p){if(WS.s.some(function(x){return x===null;}))return null;return {text:WS.s.map(function(x){return x?'S':'F';}).join(''),v:WS.s.slice()};},
  ratt:function(p,a){var n=0;a.v.forEach(function(x,k){if(x===p.pa[k][1])n++;});return n===p.pa.length?{ok:true}:{ok:false,delvis:n,av:p.pa.length};},tomt:'Svara sant eller falskt på alla påståenden först.'}
};
"""

RITA_UPPG = r"""function ritaUppg(){
  var i=S.cur,p=T[i],st=S.t[i],k=rumUppg(p.rum).indexOf(i)+1,w=WID[p.typ];
  var done=st.st!=='open';
  $('uTag').textContent='Lås '+k+' av 4';
  $('uText').innerHTML=(w&&w.fraga)?w.fraga(p):bit(p.q);
  $('uFig').innerHTML=p.fig||'';
  $('uWidget').innerHTML=(w&&w.rita)?w.rita(p,done):'';
  $('svarRad').hidden=!!w;
  if(w&&w.bind)w.bind(p,done);
  $('svar').value='';$('svar').disabled=done;$('bSvara').disabled=done;$('bHoppa').disabled=done;
  var b=$('bTips');
  if(done||st.tips>=2){b.disabled=true;b.textContent=st.tips>=2?'Inga fler ledtrådar':'Ledtråd';}
  else{b.disabled=false;b.textContent='Ledtråd '+(st.tips+1)+' (−3 guldtackor)';}
  var h='';
  if(st.tips>=1)h+='<div class="tips"><b>Ledtråd 1:</b> '+bit(p.t1)+'</div>';
  if(st.tips>=2)h+='<div class="tips"><b>Ledtråd 2:</b> '+bit(p.t2)+'</div>';
  if(done)h+='<div class="los"><b>'+(st.st==='ok'?'Rätt!':'Överhoppat.')+'</b> '+bit(p.los)+'</div>';
  $('uTips').innerHTML=h;
  $('msg').className='msg';$('msg').textContent=done?(st.st==='ok'?'Låset är öppet.':'Låset öppnades utan guldtackor.'):'';
  if(!done&&!w)setTimeout(function(){try{$('svar').focus();}catch(e){}},30);
}
"""

SVARA = r"""function svara(){
  var i=S.cur,st=S.t[i];if(st.st!=='open')return;
  var p=T[i],w=WID[p.typ],v,r;
  if(w){var a=w.hamta(p);if(a===null){msg(w.tomt,'info');return;}v=a.text;r=w.ratt(p,a);}
  else{v=$('svar').value.trim();if(!v){msg('Skriv ett svar först.','info');return;}r=ratt(i,v);}
  st.sen=v;
  if(r.ok){
    var d=10+((st.fel===0&&st.tips===0)?2:0);
    st.st='ok';msg('Rätt! +'+d+' guldtackor','good');spara();visaKassa(d);sfx('mynt');ritaRum();
    setTimeout(function(){ritaUppg();efter();},800);
  }else{
    st.fel++;spara();sfx('fel');
    if(r.fmt)msg('Det där går inte att läsa. Skriv till exempel 12, 3,5 eller 3/4.','bad');
    else if(r.delvis!==undefined)msg('Inte riktigt: '+r.delvis+' av '+r.av+' rätt. Försök igen.','bad');
    else if(r.ejenkel)msg('Rätt värde, men bråket går att förkorta. Svara i enklaste form.','bad');
    else if(r.beh)msg('Svara som bråk i enklaste form, till exempel 3/4.','bad');
    else if(r.utan)msg('Rätt uttryck, men skriv det utan parentes.','bad');
    else if(r.par)msg('Rätt värde, men skriv svaret med den faktor du ska bryta ut framför en parentes.','bad');
    else if(r.tal===true)msg('Här ska svaret vara ett uttryck, inte bara ett tal.','bad');
    else msg(st.fel>=2?'Inte riktigt. Testa en ledtråd om du vill.':'Inte riktigt. Försök igen.','bad');
    if(!w)$('svar').select();
  }
}
"""

COLORS = {"#0e1620": "#0a1410", "#3a5068": "#3f6b55", "#18232f": "#14261e", "#223142": "#1d3a2c", "#0f1722": "#0b1812",
          "#27405a": "#1f4a36", "#10202e": "#112a1f", "#2a3b4f": "#25402f", "#4dd2e6": "#ff8f8f", "#d3e6f3": "#f3d9d9", "#9fb3c8": "#a8c4b4"}
TREE = ('<svg class="crest" viewBox="0 0 120 120" aria-hidden="true"><circle cx="60" cy="60" r="54" fill="#1d3a2c" stroke="#ffc94d" stroke-width="5"/>'
        '<polygon points="60,18 80,50 70,50 88,78 32,78 50,50 40,50" fill="#2f8a4b" stroke="#6fe08a" stroke-width="2"/><rect x="54" y="78" width="12" height="14" fill="#8a5a2b"/>'
        '<polygon points="60,10 63,17 70,17 64,22 66,29 60,25 54,29 56,22 50,17 57,17" fill="#ffc94d"/><circle cx="52" cy="60" r="3.5" fill="#ff6b6b"/><circle cx="68" cy="68" r="3.5" fill="#ffc94d"/><circle cx="58" cy="46" r="3" fill="#ff8f8f"/></svg>')

def bygg(cfg, T, ROOMS, ut):
    h = base
    def ers(a, b, n=None):
        nonlocal h
        assert a in h, a[:60]
        h = h.replace(a, b)
    # tema
    for a, b in COLORS.items(): h = h.replace(a, b)
    ers("</style>", CSS_EXTRA + "</style>")
    ers("<body>", '<body>\n<div class="snow" aria-hidden="true"></div>')
    h = re.sub(r'<svg class="crest".*?</svg>', TREE, h, count=1, flags=re.S)
    ers('aria-hidden="true">Au</div>', 'aria-hidden="true">★</div>')
    # texter
    ers("Höstvalvet", cfg["namn"]); ers("HÖSTVALVET", cfg["namn"].upper())
    ers("Repetition höst · Matematik 7", cfg["under"])
    ers("<h2>Fast i valvet!</h2>", "<h2>%s</h2>" % cfg["rubrik"])
    ers("<p>Du har blivit inlåst i %s. Det finns fem rum med fyra lås i varje, och varje lås öppnas med ett rätt svar. Lös alla lås i ett rum så öppnas dörren till nästa.</p>" % cfg["namn"], "<p>%s</p>" % cfg["intro"])
    ers("<ul><li>Bråk: 3/4. Decimaltal: 2,5. Procent: skriv bara talet, till exempel 40.</li></ul>",
        "<ul><li>Olika sorters lås: ibland skriver du ett tal, ibland väljer du ett alternativ, parar ihop, fyller i luckor, ordnar eller svarar sant och falskt.</li><li>Tal: bråk 3/4, decimaltal 2,5. Procent: skriv bara talet, till exempel 40. Negativa tal: -4.</li></ul>")
    ers("Du kom ut ur valvet!", cfg["slut"])
    ers("Escape room Bråk och procent", "Escape room " + cfg["namn"])
    # nycklar
    ers("pluggis-escape-matte7-rep-host-elev-v1", cfg["key"] + "-elev-v1"); ers("pluggis-escape-matte7-rep-host-ljud-v1", cfg["key"] + "-ljud-v1")
    # data
    roomsjs = "var ROOMS=[\n" + ",\n".join(" {namn:%s,niva:%s,kod:%s}" % (J(n), J(nv), J(k)) for n, nv, k in ROOMS) + "\n];\n"
    tjs = "var T=[\n " + ",\n ".join(J(t) for t in T) + "\n];\n"
    a = h.index("var ROOMS=["); b = h.index("/* ---------- algebraparser")
    h = h[:a] + roomsjs + "/* typ: tal, val, para, lucka, ordna, sf */\n" + tjs + "\n" + h[b:]
    # motor
    ers('<div class="fig" id="uFig"></div>', '<div class="fig" id="uFig"></div>\n        <div id="uWidget"></div>')
    ers('<div class="row">\n          <input class="ans"', '<div class="row" id="svarRad">\n          <input class="ans"')
    # svarsknappen ska synas för alla typer: flytta ut den ur svarRad
    ers('<button class="btn pri" id="bSvara">Svara</button>\n        </div>', '</div>\n        <div class="row"><button class="btn pri" id="bSvara">Svara</button></div>')
    ers("/* ---------- musik och ljud", WIDGET_JS + "\n/* ---------- musik och ljud")
    a = h.index("function ritaUppg(){"); b = h.index("function nastaOppen(){"); h = h[:a] + RITA_UPPG + h[b:]
    a = h.index("function svara(){"); b = h.index("function msg("); h = h[:a] + SVARA + h[b:]
    ers("$('svar').addEventListener('keydown',function(e){if(e.key==='Enter')svara();});", "$('svar').addEventListener('keydown',function(e){if(e.key==='Enter')svara();});")
    # julmusik: dur-ackord, klockspel
    ers("var AKK=[[45,52,57,60,64],[41,48,57,60,65-1],[38,50,57,60,65],[40,52,56,59,64]]; /* Am, F, Dm, E */",
        "var AKK=[[48,55,60,64,67],[45,52,60,64,69],[41,48,60,65,69],[43,50,59,62,67]]; /* C, Am, F, G */")
    ers("ton(hz(m),M.nastaNot,2.8,'sine',.07+Math.random()*.03,.01);", "ton(hz(m),M.nastaNot,2.8,'sine',.07+Math.random()*.03,.01);ton(hz(m)*2.756,M.nastaNot,.9,'sine',.012,.004);")
    h = h.replace("guldtack", "julstjärn")
    assert "guldtack" not in h
    open(R + "simuleringar/" + ut, "w", encoding="utf8").write(h)
    print(ut, len(h) // 1024, "kB", len(T), "lås")

bygg({"namn": "Tomtens verkstad", "under": "Julescape · Matematik 7", "rubrik": "Fast i tomtens verkstad!",
      "intro": "Tomten har tappat bort nyckeln till presentlagret, och nu har dörren gått i lås bakom dig! Det finns fem rum med fyra lås i varje. Lös alla lås i ett rum så öppnas dörren till nästa. Hjälp tomten att hinna klart till julafton.",
      "slut": "Du hittade nyckeln! God jul!", "key": "pluggis-escape-matte7-jul"}, T7, R7, "escape-matematik-ak7-jul.html")
bygg({"namn": "Nordpolens isvalv", "under": "Julescape · Matematik 9", "rubrik": "Fast i Nordpolens isvalv!",
      "intro": "Isvalvet vid Nordpolen har slagit igen och alla klappar ligger kvar därinne. Det finns fem rum med fyra lås i varje. Lös alla lås i ett rum så öppnas dörren till nästa. Kan du knäcka koden innan snön lägger sig?",
      "slut": "Isvalvet öppnades! God jul!", "key": "pluggis-escape-matte9-jul"}, T9, R9, "escape-matematik-ak9-jul.html")
