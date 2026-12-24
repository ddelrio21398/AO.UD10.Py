def num_majuscules(c):
    # Prec: Donada una cadena de caràcters
    # Post: Retorna el nombre de lletres majúscules
    n = 0
    for e in c:
        if e.isupper():
            n = n + 1
    return n

# Programa principal
c = input()
print(num_majuscules(c))
