def crear_repetits(repeticions, caracter):
    # Prec: Passar dos valors, número de repeticions i el caràcter
    # Post: Retorna el caràcter repetit el número de repeticions
    return caracter * repeticions

# Programa principal
a = int(input("Intro un número: "))
c = input("Intro un caràcter: ")
print(crear_repetits(a, c))
