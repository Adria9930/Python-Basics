
usuario = "49509348"
pin = "3681"
saldo = 1678

print("Seleccion de una opcion del menu.")
print("1. Fer login")
print("2. ingresar o retirar dinero")
print("3. Consultar saldo")
print("4.transferencias")
print("5. Salir")
opcion = input("Ingrese una opcion: ")
if opcion == "1":
    usuario2 = input("escriba su usuario: " )
    pin2 = input("escriba su pin: " )
    if usuario == usuario2 and pin == pin2:
        print("---Ha iniciado sesion correctamente.---")
    else:
        print("---Usuario o pin incorrecto.---")
elif opcion == "2":
    dinero = int(input("escriba el dinero que quiere retirar o ingresar:" ))
    if dinero < 0:
        print("Ha retirado dinero.")
    elif dinero > 0:
        print("Ha ingresado dinero.")
    else:
        print("No ha realizado ninguna operacion valida.")
elif opcion == "3":
    print("Su saldo es:", saldo ," euros.")
elif opcion == "4":
    print("---Ha salido del cajero automatico.---")
else:
    print("Opcion no valida.")