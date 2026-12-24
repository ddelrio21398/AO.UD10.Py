import random
import time


def intro():
    print("""En una època on els gegants governen Menorca. Nosaltres
necessitem menjar,
Estem seguint el rastre de l'olor del menjar, però ens trobem en una cruïa.
Al final de cada camí hi ha un talaiot, en un viuen els gegants bons que ens
convidaran
i en l'altre són uns caníbals afamats, i ens menjaran just ens vegin.
""")

    
def canviTalaiot():
    talaiot = ""
    while talaiot != "1" and talaiot != "2":
        talaiot = input("A quin Talaiot vols anar? Introdueixi 1 o 2: ")
    return talaiot


def trobada(talaiot):
    print("T'estas apropant al talaiot...")
    time.sleep(2)
    print("Està fosc i és tenebrós...")
    time.sleep(2)
    print("Un gran gegant salta davant teu, t'agafa i ...\n")
    time.sleep(2)
    if talaiot == str(random.randint(1, 2)):
        print("Et convida a menjar...")
        return True
    print("Se't menja d'un mos...ÑAMÑAMÑAM")
    return False


punts = 0
jugar = "si"
while jugar in ("s", "si"):
    intro()
    if trobada(canviTalaiot()):
        punts += 1
        print("Punts:", punts)
        jugar = input("Vols tornar a mejar (jugar)? Introdueixi si o no: ").lower()
    else:
        jugar = "no"


print("Has aconseguit", punts, "punts")