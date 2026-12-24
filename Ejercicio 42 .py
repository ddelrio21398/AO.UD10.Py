n = int(input("Número (1-900000): "))
if 1 <= n <= 900000:
    print("Té", len(str(n)), "dígits")
else:
    print("Fora de rang")