""" 
Kirjutame koos programmi, mis küsib kasutajalt, mis päev on homme (tööpäev või puhkepäev) ning väljastab vastuse põhjal sobiva sõnumi.
Kasutaja sisestab ühe sõna:
"tööpäev"
või "puhkepäev". 
Kui sisestus on "tööpäev", siis kuvatakse ekraanile teks:
Ma lähen magama, head ööd!
Kui sisestus on "puhkepäev", siis kuvatakse ekraanile teks:
Veel üks osa Netflixist!
"""
#Alusta programmi.
# Küsi kasutajalt: "Mis päev on homme? (tööäev/puhkepäev)".
# Salvesta vastus muutujasse day.
# Kui day on võrdne sõnaga "tööpäev", siis väljasta ekraanile: "Ma lähen magama, head ööd!".
# Muidu, kui day on võrdne sõnaga "puhkepäev", siis väljasta ekraanile: "Veel üks osa Netfixist!".
# Muidu (kui sisestus ei olnud õige), siis väljasta ekraanile: "Vale väärtus".
# Lõpeta programm.


""" 
day= input("Mis päev on homme? (tööpäev/puhkepäev):")

if day == "tööpäev":
    print("Ma lähen magama, head ööd!")
elif day == "puhkepäev":
    print("Veel üks osa Netflixist!")
else: 
    print("Vale väärtus") 
"""



#Finantsnõustaja
""" Sa tahad osta endale uues iphone 17 Pro, aga sa oled otsutanud, et krediiti sa ei võta. Selle asemel oled sa palkanud range ja vastutustundliku finantsnõustaja programmi kuju.
See programm:
- küsib, kui palj sul on praegu raha,
- võrdleb seda i phone 17 Pro hinnaga (näiteks 2 500€),
- ja annab sulle täiesti ratsionaalse, emotsioonideta soovituse. """

""" print("Tere tulemast programmi 'Finantsnõustaja'!")
print("Sinu isiklik nõustaja ei tee emotsionaalseid oste.")

money = int(input("Kui palju raha sul praegu on?"))

if money < 2500:
    print("Sul pole veel piisavalt raha. Ole kannatlik ja kogu edasi!")
elif money == 2500:
    print("Palju õnne , saad osta uue iphone17 Pro sularahas!")
else:
    print("Saad osta iphone 17 Pro ja veel jääb raha üle.") """

#Sammulugeja

""" Sul on eesmärk teha iga päev 10 000 sammu. Programm küsib kasutajalt, mitu sammu ta on juba teinud, arvutab täitmise protsendi ja annab tagasisidet.
- Kui protesnt < 50: "Alles poolel teel, liigu edasi!"
- Kui protsent< 75: "Tubli, oled peaaegu kohal!"
- Kui protesent ≥ 100: "Palju õnne, oled eesmärgi täitnud!" 
"""

goal = 10000
steps = int(input("Mitu sammu oled juba teinud?:"))

percent = (steps / goal) * 100

print(f"{percent}%")

if percent < 50:
    print("Alles poolel teel, liigu edasi!")
elif percent < 75:
    print("Tubli, oled peaaegu kohal!") 
elif percent < 100:
    print("Suurepärane, oled peaaegu kohal!")
else: 
    print("Palju õnne, oled eesmärgi täitnud!")