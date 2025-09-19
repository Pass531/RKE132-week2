#Alusta programmi
#Küsi kasutajalt kui palju klaase vett ta juba joonud on?
#Programm arvutab, mitu protesnti päevanormist täidetud on
#Programm annab tagasisidet
#Lõpeta programm

goal = 8 
glasses = int(input("Mitu klaasi vett oled joonud täna?"))
percent = (glasses / goal) * 100
if percent < 50 :
    print("Joo rohkem vett, keha vajab seda!")
elif percent < 100 :
    print("Tubli, jätka samas vaimus!")
elif percent >= 100 :
    print("Suurepärane, oled oma päevase eesmärgi täitnud!")
