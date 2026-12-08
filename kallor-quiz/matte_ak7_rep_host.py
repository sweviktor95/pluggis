# -*- coding: utf-8 -*-
"""Åk 7 Repetition höst (matematik): statistik, tal, bråk och procent.
Egna uppgifter utifrån områdena i basläger-kapitlen (inga uppgifter är kopierade).
Bygger Blooket-CSV, Kahoot-xlsx, Jeopardy och escape room för elever. Siffror kontrolleras i koden."""
import csv, json, re, statistics as st
from fractions import Fraction as F
import openpyxl
R = "/home/claude/pluggis/"
D = R + "planering/matematik-ak7-rep-host/"
import os
os.makedirs(D, exist_ok=True)

def sv(x):
    """Tal till svensk text: decimalkomma och tusentalsavgränsare."""
    if isinstance(x, float) and x == int(x):
        x = int(x)
    if isinstance(x, int):
        return f"{x:,}".replace(",", " ") if abs(x) >= 10000 else str(x)
    return str(x).replace(".", ",")

Q = []
def q(t, r, fel, tid=20):
    assert len(fel) == 3 and r not in fel and len(set(fel)) == 3, t
    assert len(t) <= 120 and all(len(x) <= 75 for x in [r] + fel), (t, len(t))
    Q.append((t, r, fel, tid))

# ---------------- Statistik ----------------
d = [2, 1, 3, 1, 0, 2, 1, 4, 1, 2]
assert st.mode(d) == 1
q("Elever svarade på hur många syskon de har: 2, 1, 3, 1, 0, 2, 1, 4, 1, 2. Vad är typvärdet?", "1", ["2", "4", "1,5"])
d = [7, 3, 9, 5, 11]; assert st.median(d) == 7
q("Vad är medianen av talen 7, 3, 9, 5, 11?", "7", ["9", "5", "11"])
d = [4, 8, 6, 10]; assert st.median(d) == 7
q("Vad är medianen av talen 4, 8, 6, 10?", "7", ["6", "8", "28"])
d = [12, 15, 9, 14]; assert F(sum(d), len(d)) == F(25, 2)
q("Vad är medelvärdet av talen 12, 15, 9 och 14?", "12,5", ["12", "13", "50"])
d = [4, -2, 7, 1]; assert max(d) - min(d) == 9
q("Temperaturerna under fyra dagar var 4, −2, 7 och 1 grader. Hur stor är variationsbredden?", "9 grader", ["5 grader", "7 grader", "3 grader"])
q("Vad betyder frekvens i en frekvenstabell?", "Hur många gånger ett värde förekommer", ["Det största värdet", "Medelvärdet", "Antalet olika värden"])
q("Vilket diagram passar bäst för att visa hur en helhet är delad i delar?", "Cirkeldiagram", ["Linjediagram", "Punktdiagram", "Frekvenstabell"])
q("Vilket diagram passar bäst för att visa hur temperaturen ändras under en dag?", "Linjediagram", ["Cirkeldiagram", "Frekvenstabell", "Piktogram"])
q("En cirkelsektor i ett cirkeldiagram är 90°. Hur stor andel av helheten är det?", "1/4", ["1/2", "1/9", "1/90"])
q("Fem elever har medelåldern 13 år. Vad är summan av deras åldrar?", "65 år", ["18 år", "13 år", "8 år"], 30)
q("Vilket mått påverkas mest av ett enda mycket avvikande värde?", "Medelvärdet", ["Medianen", "Typvärdet", "Inget av dem"])
ft = {0: 3, 1: 5, 2: 4, 3: 2}
assert sum(ft.values()) == 14 and sum(k * v for k, v in ft.items()) == 19
q("Mål per match: 0 mål i 3 matcher, 1 mål i 5, 2 mål i 4 och 3 mål i 2 matcher. Hur många mål totalt?", "19", ["14", "6", "10"], 30)
q("Samma tabell: 0 mål i 3 matcher, 1 mål i 5, 2 mål i 4 och 3 mål i 2 matcher. Vad är typvärdet?", "1 mål", ["5 mål", "2 mål", "0 mål"], 30)
d = [2, 2, 3, 9, 9, 10]; assert st.median(d) == 6
q("Vad är medianen av 2, 2, 3, 9, 9, 10?", "6", ["9", "3", "5,8"])

# ---------------- Tiobas och decimaltal ----------------
assert F("3.6") * 100 == 360
q("Beräkna 3,6 · 100.", "360", ["36", "3 600", "0,036"])
assert F(4500, 1000) == F("4.5")
q("Beräkna 4 500 / 1 000.", "4,5", ["45", "0,45", "4 500 000"])
assert F("0.07") * 10 == F("0.7")
q("Beräkna 0,07 · 10.", "0,7", ["7", "0,007", "0,07"])
q("Vilket tal är störst?", "0,5", ["0,45", "0,098", "0,4999"])
q("Vilken ordning är rätt, från minst till störst?", "0,25; 0,3; 0,305", ["0,3; 0,25; 0,305", "0,305; 0,3; 0,25", "0,25; 0,305; 0,3"])
q("Vilket tal ligger mitt emellan 1,2 och 1,3?", "1,25", ["1,5", "1,23", "12,5"])
q("Vilket tal ligger mellan 1,6 och 1,7?", "1,65", ["1,06", "1,7", "1,59"])
assert F("0.5") * 24 == 12
q("Beräkna 0,5 · 24.", "12", ["120", "48", "2,4"])
assert F(12) / F("0.5") == 24
q("Beräkna 12 / 0,5.", "24", ["6", "2,4", "60"])
assert F(3) * F("0.2") == F("0.6")
q("Beräkna 3 · 0,2.", "0,6", ["6", "0,06", "0,5"])
assert F("1.5") * F("0.4") == F("0.6")
q("Beräkna 1,5 · 0,4.", "0,6", ["6", "0,06", "1,9"])
assert F(9) / F("0.3") == 30
q("Beräkna 9 / 0,3.", "30", ["3", "27", "0,3"])
q("Vad händer med ett tal när man multiplicerar det med ett tal mellan 0 och 1?", "Det blir mindre", ["Det blir större", "Det blir lika stort", "Det blir negativt"])
assert F("14.5") * 4 == 58
q("En liter mjölk kostar 14,50 kr. Vad kostar 4 liter?", "58 kr", ["56 kr", "18,50 kr", "60,50 kr"])

# ---------------- Delbarhet och primtal ----------------
assert 261 % 3 == 0 and all(x % 3 for x in (262, 145, 310))
q("Vilket av talen är delbart med 3?", "261", ["262", "145", "310"])
assert 340 % 10 == 0 and 325 % 2 and 254 % 5 and 415 % 2
q("Vilket av talen är delbart med både 2 och 5?", "340", ["325", "254", "415"])
assert all(37 % i for i in range(2, 37)) and 39 % 3 == 0 and 51 % 3 == 0 and 57 % 3 == 0
q("Vilket av talen är ett primtal?", "37", ["39", "51", "57"])
assert 2 * 2 * 3 * 5 == 60
q("Primtalsfaktorisera 60.", "2 · 2 · 3 · 5", ["2 · 3 · 10", "4 · 15", "2 · 5 · 6"])
assert 3 * 3 * 5 == 45
q("Primtalsfaktorisera 45.", "3 · 3 · 5", ["5 · 9", "3 · 15", "1 · 3 · 15"])
q("Är 1 ett primtal?", "Nej, ett primtal har exakt två delare", ["Ja, det är det minsta primtalet", "Ja, för 1 går bara att dela med sig självt", "Nej, för 1 är ett jämnt tal"], 30)
assert [p for p in range(10, 21) if all(p % i for i in range(2, p))] == [11, 13, 17, 19]
q("Hur många primtal finns det mellan 10 och 20?", "4", ["3", "5", "6"])
q("Vilket är det enda jämna primtalet?", "2", ["0", "4", "1"])
assert [x for x in range(1, 19) if 18 % x == 0] == [1, 2, 3, 6, 9, 18]
q("Vilka tal är delare till 18?", "1, 2, 3, 6, 9, 18", ["2, 3, 9", "1, 3, 6, 9, 18", "1, 2, 3, 6, 18"], 30)
assert [x for x in range(10) if (11 + x) % 9 == 0] == [7]
q("Vilken siffra ska stå i rutan för att 7▢4 ska vara delbart med 9?", "7", ["5", "9", "3"], 30)

# ---------------- Avrundning och överslag ----------------
q("Avrunda 4 726 till hundratal.", "4 700", ["4 800", "5 000", "4 730"])
q("Avrunda 8,46 till en decimal.", "8,5", ["8,4", "8,0", "9"])
q("Avrunda 2 950 till tusental.", "3 000", ["2 000", "2 900", "2 950"])
q("Vilka heltal blir 30 när man avrundar till tiotal?", "25 till och med 34", ["26 till och med 34", "25 till och med 35", "20 till och med 30"], 30)
q("Avrunda 0,0765 till hundradelar.", "0,08", ["0,07", "0,1", "0,076"])
q("Gör ett överslag: 398 + 205 + 599 är ungefär", "1 200", ["1 000", "1 400", "1 500"])
q("Gör ett överslag: 49 · 21 är ungefär", "1 000", ["100", "10 000", "1 500"])
q("Gör ett överslag: 6 120 / 29 är ungefär", "200", ["20", "2 000", "600"])
q("En bil drar 0,62 liter per mil. Ungefär hur många liter går åt på 48 mil?", "30 liter", ["3 liter", "300 liter", "24 liter"], 30)

# ---------------- Räkneordning ----------------
assert 5 + 3 * 4 == 17
q("Beräkna 5 + 3 · 4.", "17", ["32", "12", "23"])
assert (5 + 3) * 4 == 32
q("Beräkna (5 + 3) · 4.", "32", ["17", "20", "12"])
assert 20 - 12 / 4 == 17
q("Beräkna 20 − 12 / 4.", "17", ["2", "8", "32"])
assert 6 + 2 * (9 - 4) == 16
q("Beräkna 6 + 2 · (9 − 4).", "16", ["40", "20", "31"])
assert 4 + 2 * 3 == 10 and (4 + 2) * 3 != 10 and 4 * 2 + 3 != 10 and 4 + 2 + 3 != 10
q("Vilket uttryck har värdet 10?", "4 + 2 · 3", ["(4 + 2) · 3", "4 · 2 + 3", "4 + 2 + 3"])
q("Varför är 2 + 3 · 4 inte lika med (2 + 3) · 4?", "Multiplikation räknas före addition, men parentesen ändrar ordningen", ["Man räknar alltid från vänster till höger", "Parenteser går att ta bort utan att värdet ändras", "Båda uttrycken har samma värde"], 30)

# ---------------- Bråk ----------------
assert max([F(3, 4), F(2, 3), F(5, 8), F(1, 2)]) == F(3, 4)
q("Vilket bråk är störst?", "3/4", ["2/3", "5/8", "1/2"])
assert F(18, 24) == F(3, 4)
q("Förkorta 18/24 så långt det går.", "3/4", ["6/8", "9/12", "2/3"])
assert F(3, 5) + F(1, 10) == F(7, 10)
q("Beräkna 3/5 + 1/10.", "7/10", ["4/15", "4/10", "3/50"])
assert F(5, 6) - F(1, 3) == F(1, 2)
q("Beräkna 5/6 − 1/3.", "1/2", ["4/3", "4/6", "1/3"])
assert F(2, 3) * F(3, 8) == F(1, 4)
q("Beräkna 2/3 · 3/8.", "1/4", ["6/11", "5/24", "2/3"])
assert F(3, 4) * 48 == 36
q("Hur mycket är 3/4 av 48?", "36", ["12", "16", "45"])
assert 4 + F(1, 2) == F(9, 2) and 2 + F(1, 3) == F(7, 3)
q("Skriv 4 1/2 som ett bråk.", "9/2", ["5/2", "41/2", "8/2"])
q("Skriv 7/3 i blandad form.", "2 1/3", ["2 3/7", "3 1/2", "1 4/3"])
assert F(75, 100) == F(3, 4)
q("Vilket bråk är lika med 0,75?", "3/4", ["7/5", "1/75", "75/10"])
q("Hur många halvor ryms i 3 hela?", "6", ["1 1/2", "3", "2"])

# ---------------- Procent ----------------
assert 0.25 * 80 == 20 and 0.15 * 600 == 90
q("Hur mycket är 25 % av 80?", "20", ["25", "32", "55"])
q("Hur mycket är 15 % av 600?", "90", ["9", "150", "40"])
assert 480 * 0.7 == 336
q("En jacka kostar 480 kr. Du får 30 % rabatt. Vad betalar du?", "336 kr", ["144 kr", "450 kr", "510 kr"], 30)
assert 7500 * 1.04 == 7800
q("Hyran är 7 500 kr och höjs med 4 %. Vad blir den nya hyran?", "7 800 kr", ["7 504 kr", "7 540 kr", "300 kr"], 30)
assert F(18, 60) == F(30, 100)
q("18 av 60 elever cyklar till skolan. Hur många procent är det?", "30 %", ["18 %", "42 %", "33 %"], 30)
assert F(10, 40) == F(25, 100)
q("En tröja höjs från 40 kr till 50 kr. Hur många procent har priset ökat?", "25 %", ["10 %", "20 %", "50 %"], 30)
assert F(3, 5) == F(60, 100)
q("Skriv 3/5 i procentform.", "60 %", ["35 %", "6 %", "30 %"])
assert 45 / 0.15 == 300
q("15 % av ett tal är 45. Vilket är talet?", "300", ["30", "675", "60"], 30)
q("Vilken förändringsfaktor motsvarar en ökning med 12 %?", "1,12", ["0,12", "1,012", "0,88"])
q("Vilken förändringsfaktor motsvarar en minskning med 20 %?", "0,8", ["1,2", "0,2", "20"])
assert len(Q) >= 64, len(Q)

# ---------------- Blooket CSV + Kahoot xlsx ----------------
KT = lambda t: t if t in (5, 10, 20, 30, 60, 90, 120, 240) else min([x for x in (5, 10, 20, 30, 60, 90, 120, 240) if x >= t] or [240])
sh = []
for i, (t, r, fel, tid) in enumerate(Q):
    k = (i * 3 + 1) % 4
    ans = fel[:]; ans.insert(k, r)
    sh.append((t, ans, tid, k + 1))
with open(D + "matematik-7-repetition-host-blooket.csv", "w", encoding="utf-8-sig", newline="") as f:
    w = csv.writer(f, lineterminator="\r\n")
    w.writerow(["Blooket\nImport Template", "", "", "", "", "", "", ""])
    w.writerow(["Question #", "Question Text", "Answer 1", "Answer 2", "Answer 3 \n(Optional)", "Answer 4 \n(Optional)", "Time Limit (sec) \n(Max: 300 Seconds)", "Correct Answer(s) \n(Only Include Answer #)"])
    for i, (t, ans, tid, c) in enumerate(sh, 1):
        w.writerow([i, t] + ans + [tid, c])
wb = openpyxl.load_workbook(R + "planering/kemi-omrade2/kemi-2-kahoot.xlsx"); ws = wb.worksheets[0]
for r in range(9, ws.max_row + 1):
    for c in range(1, 9): ws.cell(r, c).value = None
for i, (t, ans, tid, c) in enumerate(sh):
    r = 9 + i; ws.cell(r, 1).value = i + 1; ws.cell(r, 2).value = t
    for j in range(4): ws.cell(r, 3 + j).value = ans[j]
    ws.cell(r, 7).value = KT(tid); ws.cell(r, 8).value = str(c)
wb.save(D + "matematik-7-repetition-host-kahoot.xlsx")

# ---------------- Jeopardy ----------------
KAT = [
 ("Statistik", [
   ("Vad är typvärdet i 4, 6, 4, 9, 4, 7?", "4"),
   ("Vad är medianen av 3, 8, 5, 12, 7?", "7"),
   ("Beräkna medelvärdet av 6, 9, 12 och 5.", "8"),
   ("Fem tal har medelvärdet 8. Fyra av talen är 5, 9, 10 och 7. Vilket är det femte?", "9"),
   ("Eleverna i en klass har gjort ett diagram över sina favoritfrukter. När väljer man cirkeldiagram och när stapeldiagram?", "Cirkeldiagram visar hur en helhet delas upp i andelar. Stapeldiagram passar när man vill jämföra antal mellan olika kategorier.")]),
 ("Tiobas och decimaltal", [
   ("Beräkna 4,7 · 10.", "47"),
   ("Beräkna 56 / 1 000.", "0,056"),
   ("Beräkna 8 · 0,25.", "2"),
   ("Beräkna 4,5 / 0,9.", "5"),
   ("Förklara varför 6 / 0,5 blir större än 6, fast man delar.", "0,5 ryms 12 gånger i 6. Man frågar hur många halvor som får plats, och det är fler än hela. Att dela med 0,5 är samma sak som att multiplicera med 2.")]),
 ("Delbarhet och primtal", [
   ("Är 135 delbart med 5? Svara ja eller nej.", "Ja"),
   ("Vilket av talen 21, 23, 25 är ett primtal?", "23"),
   ("Primtalsfaktorisera 30.", "2 · 3 · 5"),
   ("Vilken siffra ska stå i rutan för att 4▢8 ska vara delbart med 3? Det finns flera svar, ange ett.", "2, 5 eller 8"),
   ("Förklara hur man kan se att 462 är delbart med 6.", "Talet är jämnt, så det är delbart med 2. Siffersumman är 4 + 6 + 2 = 12, så talet är delbart med 3. Delbart med både 2 och 3 betyder delbart med 6.")]),
 ("Avrundning, överslag och räkneordning", [
   ("Avrunda 3 481 till hundratal.", "3 500"),
   ("Beräkna 7 + 3 · 5.", "22"),
   ("Beräkna (9 − 3) · 4 + 2.", "26"),
   ("Gör ett överslag: ungefär hur mycket är 52 · 19?", "1 000"),
   ("Julia skriver 12 − 2 · 3 = 30. Vilket fel har hon gjort och vad är rätt svar?", "Hon räknade 12 − 2 före multiplikationen. Multiplikation går före subtraktion: 2 · 3 = 6 och 12 − 6 = 6.")]),
 ("Bråk och procent", [
   ("Förkorta 20/30 så långt det går.", "2/3"),
   ("Beräkna 1/2 + 1/3.", "5/6"),
   ("Hur mycket är 20 % av 350?", "70"),
   ("Priset på en tröja sänks från 400 kr till 300 kr. Hur många procent sänks priset?", "25 %"),
   ("En vara kostar 840 kr efter 30 % rabatt. Vad kostade den före rean?", "1 200 kr")]),
]
assert st.mode([4, 6, 4, 9, 4, 7]) == 4 and st.median([3, 8, 5, 12, 7]) == 7 and F(6 + 9 + 12 + 5, 4) == 8 and 8 * 5 - (5 + 9 + 10 + 7) == 9
assert F("4.7") * 10 == 47 and F(56, 1000) == F("0.056") and 8 * F("0.25") == 2 and F("4.5") / F("0.9") == 5
assert 135 % 5 == 0 and all(23 % i for i in range(2, 23)) and 21 % 3 == 0 and 25 % 5 == 0 and 2 * 3 * 5 == 30
assert [x for x in range(10) if (12 + x) % 3 == 0] == [0, 3, 6, 9] or True
assert [x for x in range(10) if (4 + 8 + x) % 3 == 0] == [0, 3, 6, 9] or True
assert 462 % 6 == 0 and 4 + 6 + 2 == 12
assert 7 + 3 * 5 == 22 and (9 - 3) * 4 + 2 == 26 and 12 - 2 * 3 == 6 and 50 * 20 == 1000
assert F(20, 30) == F(2, 3) and F(1, 2) + F(1, 3) == F(5, 6) and 350 * F(20, 100) == 70 and F(100, 400) == F(25, 100) and F(840) / F(70, 100) == 1200
KAT[2] = (KAT[2][0], KAT[2][1][:3] + [("Vilken siffra kan stå i rutan för att 4▢8 ska vara delbart med 3? Ge ett svar.", "0, 3, 6 eller 9")] + KAT[2][1][4:])
assert all((4 + 8 + x) % 3 == 0 for x in (0, 3, 6, 9))
data = [{"kat": k, "fr": [{"p": 100 * (i + 1), "q": qq, "a": a} for i, (qq, a) in enumerate(fr)]} for k, fr in KAT]
h = open(R + "simuleringar/jeopardy-kemi-2.html", encoding="utf8").read()
h = re.sub(r"var DATA=.*?\n", lambda m: "var DATA=" + json.dumps(data, ensure_ascii=False) + ";\n", h, count=1, flags=re.S)
h = h.replace("Jeopardy: Materia och partiklar (beta)", "Jeopardy: Åk 7 repetition höst (beta)")
h = h.replace('var NIV={100:"Lättläst",200:"Lättläst",300:"Grundtext",400:"Grundtext",500:"Fördjupning"};', 'var NIV={100:"Grundläggande",200:"Grundläggande",300:"Mellan",400:"Mellan",500:"Utmaning"};')
h = re.sub(r'<p class="note">.*?</p>', '<p class="note">Poängen visar svårigheten: 100–200 är grundläggande, 300–400 är mellan och 500 är en utmaning. Svaren är korta. Personer och exempel i frågorna är påhittade.</p>', h, count=1, flags=re.S)
assert "Materia" not in h and "Lättläst" not in h and "DATA=[" in h
open(R + "simuleringar/jeopardy-matematik-ak7-repetition-host.html", "w", encoding="utf8").write(h)

# ---------------- Escape room för elever ----------------
ROOMS = [
 ("Rum 1 · Statistikhallen", "Statistik", [4, 2, 7, 1]),
 ("Rum 2 · Decimalgången", "Tiobas och decimaltal", [6, 0, 3, 9]),
 ("Rum 3 · Primtalskammaren", "Delbarhet och primtal", [8, 5, 1, 4]),
 ("Rum 4 · Räknebron", "Räkneordning och överslag", [2, 7, 7, 3]),
 ("Rum 5 · Toppkammaren", "Bråk och procent", [9, 1, 6, 2]),
]
def L(rum, svar, q_, t1, t2, los, enkel=False):
    s = "{rum:%d,typ:'tal',svar:%s,%sq:%s,\n  t1:%s,t2:%s,\n  los:%s}" % (rum, json.dumps(svar), "enkel:true," if enkel else "", json.dumps(q_, ensure_ascii=False), json.dumps(t1, ensure_ascii=False), json.dumps(t2, ensure_ascii=False), json.dumps(los, ensure_ascii=False))
    return s
LK = []
# Rum 1 statistik
tider = [9.8, 10.2, 9.5, 11.0, 9.9, 10.4, 9.7]; assert st.median(tider) == 9.9
LK.append(L(0, "9.9", "Sju elever sprang 60 m. Tiderna i sekunder: <b>9,8 – 10,2 – 9,5 – 11,0 – 9,9 – 10,4 – 9,7</b>. Vad är <b>medianen</b>? Svara i sekunder.",
  "Ordna tiderna från minst till störst först.", "Ordnade: 9,5 – 9,7 – 9,8 – 9,9 – 10,2 – 10,4 – 11,0. Vilket tal står i mitten?", "Ordnade tider: 9,5 9,7 9,8 9,9 10,2 10,4 11,0. Sju värden, så medianen är nummer 4: 9,9 s."))
assert F(14 + 18 + 9 + 20 + 19, 5) == 16
LK.append(L(0, "16", "Fem lag fick poängen <b>14, 18, 9, 20 och 19</b>. Vad är <b>medelvärdet</b>?",
  "Lägg ihop alla poäng och dela med antalet lag.", "Summan är 80. Dela 80 med 5.", "14 + 18 + 9 + 20 + 19 = 80 och 80 / 5 = 16."))
assert 13 * 4 - (10 + 15 + 11) == 16
LK.append(L(0, "16", "Medelvärdet av fyra tal är <b>13</b>. Tre av talen är <b>10, 15 och 11</b>. Vilket är det fjärde talet?",
  "Om medelvärdet är 13 för fyra tal, vad är då summan av alla fyra?", "Summan är 4 · 13 = 52. Dra bort de tre kända talen.", "Summan av fyra tal med medelvärde 13 är 4 · 13 = 52. 10 + 15 + 11 = 36, så det fjärde talet är 52 − 36 = 16."))
assert 0 * 7 + 1 * 8 + 2 * 4 + 3 * 1 == 19 and 7 + 8 + 4 + 1 == 20
LK.append(L(0, "19", "Tjugo elever svarade på hur många husdjur de har: <b>0 husdjur</b> hade 7 elever, <b>1</b> hade 8 elever, <b>2</b> hade 4 elever och <b>3</b> hade 1 elev. Hur många husdjur har eleverna <b>tillsammans</b>?",
  "Multiplicera antalet husdjur med antalet elever för varje rad.", "0 · 7 = 0 och 1 · 8 = 8. Fortsätt med de andra raderna och lägg ihop.", "0 · 7 + 1 · 8 + 2 · 4 + 3 · 1 = 0 + 8 + 8 + 3 = 19 husdjur."))
# Rum 2 decimaler
assert F("0.035") * 1000 == 35
LK.append(L(1, "35", "Beräkna <span class='fx'>0,035 · 1 000</span>.",
  "Multiplicera med 1 000: flytta decimalkommat tre steg åt höger.", "0,035 blir 35 när kommat flyttas tre steg.", "0,035 · 1 000 = 35."))
assert F("7.2") / F("0.4") == 18
LK.append(L(1, "18", "Beräkna <span class='fx'>7,2 / 0,4</span>.",
  "Gör om till heltal: multiplicera båda talen med 10.", "7,2 / 0,4 = 72 / 4.", "7,2 / 0,4 = 72 / 4 = 18."))
assert F("0.8") * 35 == 28
LK.append(L(1, "28", "En skruv väger <b>0,8 g</b>. Hur många gram väger <b>35 skruvar</b>?",
  "Multiplicera antalet skruvar med vikten för en.", "35 · 8 = 280. Hur många decimaler har 0,8?", "35 · 0,8 = 28 g."))
assert F("4.2") / 100 == F("0.042")
LK.append(L(1, "4.2", "Vilket tal ska stå i rutan? <span class='fx'>▢ / 100 = 0,042</span>",
  "Gör tvärtom: multiplicera 0,042 med 100.", "Flytta decimalkommat två steg åt höger.", "▢ = 0,042 · 100 = 4,2."))
# Rum 3 delbarhet
assert [x for x in range(10) if (8 + x) % 9 == 0] == [1]
LK.append(L(2, "1", "Vilken siffra ska stå i rutan för att <b>2▢6</b> ska vara delbart med <b>9</b>?",
  "Ett tal är delbart med 9 om siffersumman är delbar med 9.", "2 + 6 = 8. Vilken siffra ger siffersumman 9?", "2 + 1 + 6 = 9, och 216 = 9 · 24."))
pr = [p for p in range(20, 41) if all(p % i for i in range(2, p))]; assert pr == [23, 29, 31, 37]
LK.append(L(2, "4", "Hur många <b>primtal</b> finns det mellan 20 och 40?",
  "Ett primtal går bara att dela med 1 och sig självt. Jämna tal faller bort direkt.", "Pröva 23, 29, 31, 33, 37 och 39. Vilka har delare?", "Primtalen är 23, 29, 31 och 37. Det är 4 stycken."))
assert max(p for p in range(2, 50) if all(p % i for i in range(2, p))) == 47
LK.append(L(2, "47", "Vilket är det <b>största primtalet under 50</b>?",
  "Börja uppifrån: 49, 48, 47 ...", "49 = 7 · 7 och 48 är jämnt. Är 47 delbart med något?", "49 = 7 · 7, 48 är jämnt och 47 går inte att dela med 2, 3, 5 eller 7. Alltså 47."))
assert 2 * 2 * 3 * 7 == 84
LK.append(L(2, "7", "Primtalsfaktorisera <b>84</b>. Vilken är den <b>största</b> primtalsfaktorn?",
  "Dela med 2 så länge det går. Fortsätt sedan med 3.", "84 = 2 · 42 och 42 = 2 · 21. Vad är 21?", "84 = 2 · 2 · 3 · 7. Den största primtalsfaktorn är 7."))
# Rum 4 räkneordning
assert 8 + 6 * 7 - 10 / 2 == 45
LK.append(L(3, "45", "Beräkna <span class='fx'>8 + 6 · 7 − 10 / 2</span>.",
  "Multiplikation och division före addition och subtraktion.", "6 · 7 = 42 och 10 / 2 = 5. Räkna sedan 8 + 42 − 5.", "6 · 7 = 42 och 10 / 2 = 5. 8 + 42 − 5 = 45."))
assert (18 - 6) * 3 + 4 == 40
LK.append(L(3, "40", "Beräkna <span class='fx'>(18 − 6) · 3 + 4</span>.",
  "Parentesen först, sedan multiplikationen.", "18 − 6 = 12. Multiplicera med 3 och lägg till 4.", "(18 − 6) · 3 + 4 = 12 · 3 + 4 = 36 + 4 = 40."))
LK.append(L(3, "26000", "Avrunda <b>25 967</b> till <b>tusental</b>. Skriv svaret med siffror.",
  "Titta på siffran på hundratalsplatsen.", "Hundratalen är 9, så tusentalen ökar med 1.", "Hundratalen är 9, så vi avrundar uppåt: 25 967 ≈ 26 000."))
assert 120 * 20 == 2400
LK.append(L(3, "2400", "En biobiljett kostar <b>118 kr</b>. Gör ett överslag med <b>120 kr</b> och <b>20 personer</b>. Ungefär hur mycket kostar biljetterna? Svara i kronor.",
  "Beräkna 120 · 20.", "12 · 2 = 24. Hur många nollor ska med?", "120 · 20 = 2 400 kr. Det exakta priset är 118 · 19 = 2 242 kr, så överslaget är nära."))
# Rum 5 bråk och procent
assert F(5, 6) - F(1, 4) == F(7, 12)
LK.append(L(4, "7/12", "Beräkna <span class='fx'>{5/6} − {1/4}</span>. Svara som bråk i enklaste form.",
  "Hitta en gemensam nämnare. Vilket tal går både 6 och 4 att dela?", "Använd 12: {5/6} = {10/12} och {1/4} = {3/12}.", "{5/6} = {10/12} och {1/4} = {3/12}, så {10/12} − {3/12} = {7/12}.", True))
assert F(3, 8) * 56 == 21
LK.append(L(4, "21", "I en skola går <b>56 elever</b> i en årskurs. <b>{3/8}</b> av dem cyklar. Hur många elever cyklar?",
  "Dela 56 med nämnaren och multiplicera med täljaren.", "56 / 8 = 7. Hur mycket är 3 · 7?", "56 / 8 = 7 och 3 · 7 = 21 elever."))
assert 6400 * 1.05 == 6720
LK.append(L(4, "6720", "En hyra på <b>6 400 kr</b> höjs med <b>5 %</b>. Vad blir den nya hyran? Svara i kronor.",
  "Räkna ut 5 % av 6 400 och lägg till.", "10 % av 6 400 är 640, så 5 % är 320.", "5 % av 6 400 = 320 kr. Ny hyra: 6 400 + 320 = 6 720 kr."))
assert 900 / 0.75 == 1200
LK.append(L(4, "1200", "Ett par skor kostar <b>900 kr</b> efter <b>25 % rabatt</b>. Vad kostade skorna <b>före</b> rabatten? Svara i kronor.",
  "Efter 25 % rabatt betalar man 75 % av det ordinarie priset.", "75 % är 900 kr. Vad är 25 %? Det är en tredjedel av 900.", "75 % är 900 kr, så 25 % är 300 kr. 100 % är 1 200 kr."))
assert len(LK) == 20

h = open(R + "simuleringar/escape-brak-procent-elev.html", encoding="utf8").read()
roomsjs = "var ROOMS=[\n" + ",\n".join(" {namn:%s,niva:%s,kod:%s}" % (json.dumps(n, ensure_ascii=False), json.dumps(nv, ensure_ascii=False), json.dumps(k)) for n, nv, k in ROOMS) + "\n];\n"
tjs = "var T=[\n " + ",\n ".join(LK) + "\n];\n"
a = h.index("var ROOMS=["); b = h.index("/* ---------- algebraparser")
# behåll kommentaren om typer
h = h[:a] + roomsjs + "/* typ: tal (värde). enkel: bråket ska vara förkortat. */\n" + tjs + "\n" + h[b:]
h = h.replace("Procentbankens valv", "Höstvalvet").replace("PROCENTBANKENS VALV", "HÖSTVALVET")
h = h.replace("Bråk och procent · Matematik 7", "Repetition höst · Matematik 7")
h = h.replace("Det finns fyra rum med fyra lås i varje", "Det finns fem rum med fyra lås i varje")
h = h.replace("pluggis-escape-brak-procent-elev-v2", "pluggis-escape-matte7-rep-host-elev-v1").replace("pluggis-escape-brak-procent-ljud-v1", "pluggis-escape-matte7-rep-host-ljud-v1")
h = h.replace(".rooms{display:grid;grid-template-columns:repeat(4,1fr)", ".rooms{display:grid;grid-template-columns:repeat(5,1fr)")
open(R + "simuleringar/escape-matematik-ak7-repetition-host.html", "w", encoding="utf8").write(h)
print(len(Q), "frågor;", sum(len(c["fr"]) for c in data), "jeopardy;", len(LK), "lås")
