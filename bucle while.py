import random

numsecret = random.randint(1, 100)
numusuari = -1

while numusuari != numsecret:
    numusuari = int(input("Adivina el número entre 1 y 100: "))
    if numusuari == numsecret:
        print("¡Correcto!🏆🏆🏆🏆🏆🏆🏆🏆🏆")
    elif numusuari < numsecret:
        print("Demasiado bajo")
    else:
        print("Demasiado alto")
