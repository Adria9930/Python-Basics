nom = input("Quin es el teu nom ?") #demana el nom a l'usuari.
print("hola", nom)
print(nom[0]) #mostra la primera lletra del nom.
print(nom[0:3]) #mostra les tres primeres lletres del nom.
print(len(nom))#mostra la longitud del nom en numer de lletres.
print(nom.lower()) #mostra el nom en minuscules.
print(nom.upper()) #mostra el nom en majuscules.
print(nom.replace("a", "@")) #canvia les "a" per "@"


texto = "hola mundo 123"

print(texto.capitalize())      # Primera letra mayúscula
print(texto.casefold())        # Todo minúscula
print(texto.center(20, "-"))   # Centrado con relleno
print(texto.count("o"))        # Cuenta ocurrencias
print(texto.encode())          # Codifica a bytes
print(texto.endswith("123"))   # Verifica final
print("hola\tmundo".expandtabs(4))  # Tab a espacios
print(texto.find("mundo"))     # Posición primera aparición
print("Me llamo {} y tengo {} años".format("Juan", 30))  # Formato con {}
print("Me llamo {nombre} y tengo {edad} años".format_map({"nombre":"Ana","edad":25}))  # Formato diccionario
print(texto.index("mundo"))    # Posición primera aparición (error si no existe)
print("abc123".isalnum())      # Alfanumérico
print("abc".isalpha())         # Solo letras
print(texto.isascii())         # Solo ASCII
print("123".isdecimal())       # Solo decimales
print("123".isdigit())         # Solo dígitos
print("variable_1".isidentifier()) # Es identificador válido
print(texto.islower())         # Todo minúscula
print("123".isnumeric())       # Solo números
print(texto.isprintable())     # Todo imprimible
print("   ".isspace())         # Solo espacios
print("Hola Mundo".istitle())  # Formato título
print("HOLA".isupper())        # Todo mayúscula
print("-".join(["a","b","c"])) # Une lista con separador
print(texto.ljust(20,"."))     # Justifica izquierda
print(texto.lower())           # Minúsculas
print("   hola".lstrip())      # Elimina espacios izquierda
print(texto.translate(str.maketrans("a","A"))) # Traduce caracteres
print(texto.partition("mundo")) # Parte en 3 partes
print(texto.replace("mundo","Python")) # Reemplaza texto
print(texto.rfind("o"))        # Posición última aparición
print(texto.rindex("o"))       # Posición última aparición (error si no existe)
print(texto.rjust(20,"."))     # Justifica derecha
print(texto.rpartition(" "))   # Parte en 3 partes desde derecha
print(texto.rsplit(" "))       # Divide en lista desde derecha
print("hola   ".rstrip())      # Elimina espacios derecha
print(texto.split(" "))        # Divide en lista
print("Hola\nMundo".splitlines()) # Divide por líneas
print(texto.startswith("hola")) # Verifica inicio
print("  hola  ".strip())      # Elimina espacios inicio y fin
print(texto.swapcase())        # Invierte mayúsculas/minúsculas
print(texto.title())           # Mayúscula en cada palabra
print(texto.translate(str.maketrans("hola","HOLa"))) # Traduce caracteres
print(texto.upper())           # Todo mayúscula
print("123".zfill(5))          # Rellena con ceros a la izquierda

contraseña = input("Introdueix la contrasenya: ")

print(len(contraseña))
print(contraseña.upper())
print(contraseña.lower())
print(contraseña.strip())
print(contraseña.replace(" ", "*"))
print(contraseña[0])
print(contraseña[-1])
print(contraseña[::-1])
print(contraseña.count("a"))
print(contraseña.startswith("Hola"))
print(contraseña.endswith("fi"))
print(contraseña.isdigit())
print(contraseña.isalpha())
print(contraseña.isalnum())
print(contraseña.capitalize())
print(contraseña.title())
print(contraseña.find("e"))
print(contraseña.split())
print(len(contraseña.split()))
print(contraseña * 3)
print(contraseña.swapcase())
print(contraseña.replace("a", "o"))
