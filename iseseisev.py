from datetime import datetime
import random
import re

#Arvude genereerimise aeg
prgust = datetime.now()
kp = prgust.strftime('%d.%m.%Y %H:%M:%S')

#Genereerib arvud
arvud= []
loend = 0
while loend < 20:
    arvud.append(random.randint(1,100))
    loend += 1

"""
faili = ""
for x in range(len(arvud)):
    faili = faili+str(arvud[x]) + " "
"""
#Kirjutab faili kuupäeva ja numbrid ettenäidatud formaadis
with open("andmed.txt", "w") as f:
    f.write("Kuupäev: "+kp + "\n"+ "Arvud: ")
    for a in arvud:
        f.write(str(a)+" ")


#Failist rida 2, listi ja numbriks
with open("andmed.txt", "r") as f:
    read = f.readlines()
    numbrid =[l.split(" ") for l in read[1:]]
    a = numbrid[0]
    a.pop(0)
    a.pop(-1)
    a=list(map(int,a))
      
def mata(arvud):
    arvud.sort(reverse=True)
    suurim=arvud[0]
    summa = 0
    keskmine = 0
    for a in range(len(arvud)):
        summa = summa + arvud[a]
    keskmine = summa/(a+1)
    return("Summa: " + str(summa) + "\n"+
           "Keskmine: " + str(keskmine) +  "\n"+
            "Suurim arv: "+ str(suurim))

mata(a)
print("Failist loetud arvud:")
print(a)
print(mata(a))
#print(arvud)

"""
Funktsioon mata(arvud)
funktsioon arvutab sisendiks antud numbrite loetelu summa, keskmise ja väljastab suurima arvu

Sisend parameetriks on list täisarvudega

"""
