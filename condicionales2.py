pwd = input("Ingrese su contraseña: ")
if len(pwd) >= 8 and pwd.islower() == False:
    print("la teva contraseña es segura")

else:
    print("la teva contraseña es massa curta")