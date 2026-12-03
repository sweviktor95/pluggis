# -*- coding: utf-8 -*-
"""Blooket för kemi 2.1 (Ämnen, blandningar och partikelmodellen), enbart utifrån grundtexten i 2.1."""
import csv
Q = []
def q(t, r, fel, tid=20):
    assert len(fel) == 3 and r not in fel and len(set(fel)) == 3, t
    assert len(t) <= 130 and all(len(x) <= 75 for x in [r] + fel), (t, [x for x in [r] + fel if len(x) > 75])
    Q.append((t, r, fel, tid))
# --- Materia och ämnen ---
q("Vad är materia?", "Allt som har massa och tar plats", ["Allt som går att se", "Bara fasta ämnen", "Allt som är varmt"])
q("Varför räknas luft som materia?", "Den har massa och tar plats", ["Den går att se", "Den är kall", "Den väger ingenting"])
q("Vilka tre tillstånd kan materia ha?", "Fast, flytande och gas", ["Fast, varm och kall", "Is, snö och hagel", "Ämne, material och blandning"])
q("Vilket av dessa är ett material?", "Trä", ["Vatten", "Järn", "Socker"])
q("Vad kallas partikelmodellen?", "En förenklad bild som förklarar hur ämnen beter sig", ["Ett experiment", "En mätning", "En lag som alltid stämmer"], 30)
q("Är is och vattenånga samma ämne som flytande vatten?", "Ja, bara i olika tillstånd", ["Nej, tre olika ämnen", "Nej, bara flytande är vatten", "Bara is och vatten är samma"], 30)
q("En liten och en stor bit aluminium jämförs. Vad gäller för densiteten?", "Den är lika stor", ["Den stora biten har högre", "Den lilla biten har högre", "Det går inte att veta"], 30)
# --- Stegen från stort till litet ---
q("Vilket av begreppen är det bredaste?", "Materia", ["Material", "Ämne", "Molekyl"])
q("Vad är ett material?", "Materia som vi har valt ut eller bearbetat för att använda", ["Allt som har massa och tar plats", "En av de minsta kemiska byggstenarna", "Två atomer som sitter ihop"], 30)
q("Vilket är oftast en blandning av flera ämnen?", "Ett material, till exempel trä", ["En atom", "Guld", "En vattenmolekyl"])
q("Vilket av dessa är ett rent ämne?", "Guld", ["Luft", "Trä", "Havsvatten"])
q("Vad är en molekyl?", "Två eller flera atomer som sitter ihop", ["En blandning av två ämnen", "Den minsta delen av en atom", "Ett ämne i gasform"], 30)
q("Vad är en atom?", "En av de minsta kemiska byggstenarna", ["Två molekyler som sitter ihop", "En blandning av metaller", "Ett tillstånd hos materia"], 30)
q("Hur många atomer finns i en vattenmolekyl, H2O?", "3", ["2", "1", "4"])
q("Vilket av ämnena består inte av molekyler?", "Guld", ["Vatten", "Syrgas", "Vattenånga"])
q("Vad består metaller som järn och guld av?", "Atomer som sitter ihop i ett gitter", ["Molekyler med två atomer", "Flera blandade gaser", "Bara vatten"], 30)
q("Ungefär hur många sorters atomer (grundämnen) finns det?", "Drygt 100", ["Ungefär 10", "Över 10 000", "Bara tre"])
q("Vilken ordning går från stort till litet?", "Materia, material, rena ämnen, molekyler, atomer", ["Atomer, molekyler, rena ämnen, material, materia", "Material, materia, atomer, molekyler, rena ämnen", "Materia, atomer, molekyler, material, rena ämnen"], 40)
q("Vilket påstående är sant?", "Ett rent ämne kan bestå av molekyler eller av atomer", ["Alla ämnen består av molekyler", "Alla material är rena ämnen", "Atomer är större än molekyler"], 40)
# --- Densitet ---
q("Hur räknar du ut densitet?", "Massa delat med volym", ["Volym delat med massa", "Massa gånger volym", "Massa minus volym"])
q("Vilken enhet används ofta för densitet?", "g/cm³", ["cm³/g", "g/s", "°C"])
q("Ett metallstycke har massan 54 g och volymen 20 cm³. Vilken densitet har det?", "2,7 g/cm³", ["34 g/cm³", "0,37 g/cm³", "1 080 g/cm³"], 40)
assert 54 / 20 == 2.7
q("Ett föremål har massan 120 g och volymen 40 cm³. Vilken densitet har det?", "3 g/cm³", ["80 g/cm³", "0,33 g/cm³", "4 800 g/cm³"], 40)
assert 120 / 40 == 3
q("Hur många cm³ är 1 ml?", "1 cm³", ["10 cm³", "100 cm³", "0,1 cm³"])
q("Hur mäter du volymen av en sten med oregelbunden form?", "Lägger den i vatten och läser av hur nivån stiger", ["Mäter den med linjal", "Väger den", "Värmer den"], 30)
q("Vattennivån stiger från 50 ml till 70 ml när en sten läggs i. Vilken volym har stenen?", "20 cm³", ["120 cm³", "70 cm³", "50 cm³"], 40)
assert 70 - 50 == 20
q("Vilket av ämnena har högst densitet?", "Guld", ["Bly", "Järn", "Aluminium"])
q("Vilket av ämnena har lägst densitet?", "Luft", ["Etanol", "Olivolja", "Is"])
q("Is (0,92 g/cm³) läggs i vatten (ca 1,0 g/cm³). Vad händer?", "Isen flyter", ["Isen sjunker", "Isen löser sig direkt", "Isen blir tyngre"])
assert 0.92 < 1.0
q("En järnbult (7,8 g/cm³) läggs i vatten. Vad händer?", "Den sjunker eftersom densiteten är högre", ["Den flyter eftersom järn är hårt", "Den flyter eftersom den är liten", "Den sjunker bara om den är stor"], 30)
assert 7.8 > 1.0
q("När flyter ett föremål i en vätska?", "När dess densitet är lägre än vätskans", ["När det är litet", "När det väger lite", "När dess densitet är högre än vätskans"], 30)
q("Vad avgör om ett föremål flyter eller sjunker?", "Densiteten", ["Vikten", "Storleken", "Färgen"])
q("Varför är det lättare att flyta i havet än i en insjö?", "Havsvatten har högre densitet än sötvatten", ["Havet är djupare", "Havet är kallare", "Havsvatten har lägre densitet"], 30)
assert 1.03 > 1.00
# --- Smältpunkt, kokpunkt, löslighet ---
q("Vad är smältpunkt?", "Temperaturen då ett fast ämne blir flytande", ["Temperaturen då en vätska blir gas", "Temperaturen då en gas blir vätska", "Temperaturen då en vätska blir fast"], 30)
q("Vad är kokpunkt?", "Temperaturen då en vätska kokar och blir gas", ["Temperaturen då ett fast ämne smälter", "Temperaturen då en gas blir vätska", "Temperaturen då en vätska fryser"], 30)
q("Vid vilken temperatur kokar vatten?", "100 °C", ["0 °C", "78 °C", "1 000 °C"])
q("Vilken kokpunkt har etanol?", "78 °C", ["100 °C", "−114 °C", "0 °C"])
q("Vilket av ämnena har lägst smältpunkt?", "Etanol (−114 °C)", ["Is (0 °C)", "Paraffin (ca 52 °C)", "Tenn (232 °C)"])
assert -114 < 0 < 52 < 232
q("Vilket ämne är fortfarande fast vid 500 °C?", "Aluminium", ["Bly", "Zink", "Tenn"], 30)
assert 658 > 500 > 419 > 327 > 232
q("Vad gäller för smältpunkt och kokpunkt hos rena ämnen?", "De har bestämda värden", ["De varierar med mängden", "De saknas", "De är alltid 0 °C och 100 °C"])
q("Vad mäter löslighet?", "Hur mycket som går att lösa i en viss mängd lösningsmedel", ["Hur snabbt ett ämne smälter", "Hur tungt ett ämne är", "Hur varmt ett ämne blir"], 30)
q("Vilket av ämnena löser sig bäst i vatten?", "Socker", ["Salt", "Sand", "De löser sig lika bra"])
assert 190 > 36
q("Vilket ämne är olösligt i vatten?", "Sand", ["Salt", "Socker", "Inget, alla ämnen löser sig"])
q("Vad kallas en lösning som inte kan ta emot mer löst ämne?", "Mättad", ["Utspädd", "Homogen", "Rent ämne"])
q("Hur löser sig de flesta fasta ämnen?", "Oftast bättre i varmt vatten än i kallt", ["Bättre i kallt vatten", "Lika bra vid alla temperaturer", "Bara i kallt vatten"], 30)
q("Hur löser sig gaser i vatten när temperaturen höjs?", "De löser sig sämre", ["De löser sig bättre", "De löser sig lika bra", "De bildar alltid fast ämne"])
# --- Partikelmodellen ---
q("Vilken av dessa är en idé i partikelmodellen?", "Partiklarna är hela tiden i rörelse", ["Partiklarna rör sig bara i gaser", "Mellan partiklarna finns luft", "Allt består av en enda sorts partikel"], 30)
q("Vad finns mellan partiklarna enligt partikelmodellen?", "Tomrum", ["Luft", "Vatten", "Fler partiklar"])
q("Vad händer med partiklarnas rörelse när temperaturen höjs?", "De rör sig snabbare", ["De rör sig långsammare", "Ingenting", "De slutar röra sig"])
q("Hur ligger partiklarna i ett fast ämne?", "Tätt i ett mönster och vibrerar på sin plats", ["De glider förbi varandra", "Långt ifrån varandra", "De rör sig fritt åt alla håll"], 30)
q("I vilket tillstånd glider partiklarna förbi varandra?", "Vätska", ["Fast", "Gas", "Alla tillstånd"])
q("Varför fyller en gas hela kärlet?", "Partiklarna rör sig snabbt åt alla håll", ["Partiklarna är tyngre än i en vätska", "Partiklarna står tätt i ett mönster", "Gasen har en bestämd form"], 30)
q("Varför kan man trycka ihop en gas men knappt en vätska?", "Gas har mycket tomrum mellan partiklarna", ["Gas har tyngre partiklar", "Vätska har inga partiklar", "Gaspartiklar står stilla"], 30)
q("Vad kallas det när ett fast ämne blir flytande?", "Smältning", ["Stelning", "Förångning", "Kondensation"])
q("Vad kallas det när en gas blir vätska?", "Kondensation", ["Förångning", "Sublimering", "Smältning"])
q("Vad kallas det när ett fast ämne blir gas direkt?", "Sublimering", ["Förångning", "Smältning", "Kondensation"])
q("Vad är skillnaden mellan avdunstning och kokning?", "Avdunstning sker vid ytan, kokning i hela vätskan", ["Avdunstning kräver 100 °C", "Kokning sker bara vid ytan", "Det är samma sak"], 30)
q("Vad händer med temperaturen medan ett ämne smälter?", "Den ligger still", ["Den fortsätter stiga", "Den sjunker", "Den dubbleras"])
q("Varför ligger temperaturen still medan ett ämne smälter?", "Värmen går åt till att bryta loss partiklarna", ["Partiklarna slutar röra sig", "Värmen försvinner ut i luften", "Ämnet blir kallare"], 30)
q("Vad kallas det när partiklar sprids bland andra partiklar?", "Diffusion", ["Tryck", "Kondensation", "Densitet"])
q("I vilket tillstånd är diffusion snabbast?", "Gas", ["Vätska", "Fast ämne", "Lika snabb i alla"])
q("Vad orsakar en gass tryck?", "Partiklar som slår mot kärlets väggar", ["Att gasen väger mycket", "Att gasen kyls", "Att partiklarna står stilla"], 30)
q("Vad händer med trycket om du värmer en gas i en sluten burk?", "Trycket ökar", ["Trycket minskar", "Ingenting", "Gasen blir vätska"])
q("Vad förklarar partikelmodellen inte enkelt?", "Ämnets färg, lukt och smak", ["Varför is är hård", "Varför en gas kan tryckas ihop", "Varför vatten rinner"], 30)
q("Stämmer det att partiklarna i ett fast ämne står helt stilla?", "Nej, de vibrerar på sin plats", ["Ja, de står helt stilla", "Nej, de rör sig fritt", "Ja, men bara i metaller"])
# --- Rena ämnen och blandningar ---
q("Vad är ett rent ämne?", "Ett ämne med bara en sorts partiklar", ["En blandning av två ämnen", "Ett ämne som är kallt", "Ett ämne utan smak"])
q("Vilket av dessa är en blandning?", "Mjölk", ["Destillerat vatten", "Järn", "Socker"])
q("Vad är en homogen blandning?", "Den ser likadan ut överallt", ["Delarna syns tydligt", "Den innehåller bara ett ämne", "Den innehåller alltid en gas"])
q("Vilket är en heterogen blandning?", "Sand i vatten", ["Saltvatten", "Luft", "Mässing"])
q("I saltvatten, vad kallas saltet?", "Löst ämne", ["Lösningsmedel", "Legering", "Lösning"])
q("I saltvatten, vad kallas vattnet?", "Lösningsmedel", ["Löst ämne", "Legering", "Rent ämne"])
q("Vad är mässing?", "En legering av koppar och zink", ["En legering av koppar och tenn", "Ett rent grundämne", "En lösning av salt i vatten"], 30)
q("Du löser 5 g salt i 100 g vatten. Hur mycket väger saltvattnet?", "105 g", ["95 g", "100 g", "500 g"], 30)
assert 5 + 100 == 105
q("Är det en kemisk reaktion att blanda ämnen?", "Nej, ämnena finns kvar", ["Ja, nya ämnen bildas", "Ja, ämnena försvinner", "Bara om det blir varmt"])
q("Sockret har löst sig i vattnet. Vad har hänt med det?", "Sockerpartiklarna finns kvar bland vattenpartiklarna", ["Sockret har försvunnit", "Sockret har blivit till vatten", "Sockret har blivit lättare"], 30)
q("Vad är luft?", "En homogen blandning av flera gaser", ["Ett rent ämne", "En heterogen blandning", "Ett fast ämne"])
q("Hur kan du se om ett prov är rent?", "Se om smältpunkten och kokpunkten är bestämda", ["Titta på färgen", "Väga det", "Lukta på det"], 30)
assert len(Q) >= 70, len(Q)
# rätt svar på olika platser
rows = []
for i, (t, r, fel, tid) in enumerate(Q):
    k = (i * 3 + 1) % 4
    a = fel[:]; a.insert(k, r); rows.append((t, a, tid, k + 1))
out = "/home/claude/pluggis/planering/kemi-omrade2/kemi-2-1-blooket.csv"
with open(out, "w", encoding="utf-8-sig", newline="") as f:
    w = csv.writer(f, lineterminator="\r\n")
    w.writerow(["Blooket\nImport Template", "", "", "", "", "", "", ""])
    w.writerow(["Question #", "Question Text", "Answer 1", "Answer 2", "Answer 3 \n(Optional)", "Answer 4 \n(Optional)", "Time Limit (sec) \n(Max: 300 Seconds)", "Correct Answer(s) \n(Only Include Answer #)"])
    for i, (t, a, tid, c) in enumerate(rows, 1):
        w.writerow([i, t] + a + [tid, c])
print(len(Q), "frågor")
