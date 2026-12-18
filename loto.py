import random 

n=int(input("Unesite broj kombinacija: "))

#Funkcija koja generira i sortira 7 slučajnih brojeva

def loto_7():
    return sorted(random.sample(range(1,36), 7))  

#Funkcija koja generira kombinacije

def generiraj_kombinacije(broj):
    kombinacije=set()

    while len(kombinacije)< broj:
        kombinacije.add(tuple(loto_7()))  

    return kombinacije 


#Selekcija odabrane kombinacije

if n==5:
    print("Odabrali ste 5 kombinacija!")  
elif n==10:
    print("Odabrali ste 10 kombinacija!")  
elif n==15:
    print("Odabrali ste 15 kombinacija!")  
elif n==20:
    print("Odabrali ste 5 kombinacija!")  
else:
    print("Neispravan unos kombinacije!")
    exit()

#Spremanje mogućih kombinacija

rezultat=generiraj_kombinacije(n)  

#Petlja koja ispisuje listu kombinacija

for i, kombinacija in enumerate(rezultat, 1):
    print(f"{i}. kombinacija: {list(kombinacija)}")
    