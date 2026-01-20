"""Imprimeix els números de l'1 al 20."""

def main():
    for i in range(1, 21):
        print(i)

if __name__ == "__main__":
    main()

    # Part: Imprimeix els números de l'1 fins al que l'usuari hagi introduit
    try:
        n_str = input("\nEntra el número N (enter >= 1, prem Enter per ometre): ").strip()
        if n_str == "":
            # Usuari ha preferit no introduir res; acabar.
            pass
        else:
            n = int(n_str)
            if n >= 1:
                for i in range(1, n + 1):
                    print(i)
            else:
                print('Si us plau, introdueix un enter >= 1.')
    except ValueError:
        print('Input no vàlid: cal un enter.')

    # Part: Comptar quantes vocals hi ha en una frase (frase proporcionada)
    phrase = "Hola Que Tal"
    vowels = set('aeiouAEIOUàÀèÈéÉíÍòÒóÓúÚäÄëËïÏöÖüÜ')
    count = sum(1 for ch in phrase if ch in vowels)
    print(f"\nFrase: '{phrase}'")
    print(f'Hi ha {count} vocals a la frase.')

    # Part: Calcular la suma d'una llista de números
    llista = [2, 6, -2, 1, 52]
    total = sum(llista)
    print('\nLlista:', llista)
    print('Suma total:', total)

