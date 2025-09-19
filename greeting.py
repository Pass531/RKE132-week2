#Alusta programmi
#Küsi kasutajalt perekonnanime
#Küsi kasutajalt sugu ("m"/"n")
#Tervita kasutajat vastavalt soole
#Lõpeta programm

perekonnanimi = input ("Sisesta oma perekonnanimi:")
sugu = input ("Sisesta oma sugu (m/n):")

if sugu == "m":
    print(f"Tere, härra {perekonnanimi}!")
elif sugu == "n":
    print(f"Tere, proua {perekonnanimi}!")
else :
    print(f"Tere tulemast, {perekonnanimi}! (sugu ei olegi tähtis)")