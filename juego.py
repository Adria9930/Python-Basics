import random

def seleccionaDificultat():
    print("Benvingut al joc d'encertar el número. Pots jugar en nivell fàcil (de l'1 al 50). En mode normal (1 al 100) o difícil (1 al 200)")
    print("Introdueix (1) per fàcil (1-50), (2) per mitjà (1-100) i (3) per difícil (1-200).")
    dificultat = int(input("Introdueix la dificultat del joc:"))
    if dificultat == 1:
        tope = 50
    elif dificultat == 2:
        tope = 100
    elif dificultat == 3:
        tope = 200
       
    return tope

tope = seleccionaDificultat()
numSecret = random.randint(1, tope)
numUsuari = -1
intents = 0
puntuacio = 100-intents


while numUsuari != numSecret:
    numUsuari = int(input("Escriu un número: "))
    intents = intents+1
    if numUsuari == numSecret:
        print("¡Correcte!🏆🏆🏆🏆🏆🏆🏆🏆🏆")
        print("Has fet servir: ",intents," intents i la teva puntuació és: ",puntuacio)
    elif numUsuari < numSecret:
        print("El número secret és més alt")
    else:
        print("El número secret és més baix")
    