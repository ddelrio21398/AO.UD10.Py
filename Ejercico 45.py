num = input("Número: ")
suma = sum(int(d) for d in num)
print("Suma:", suma, "-", "parell" if suma % 2 == 0 else "senar")