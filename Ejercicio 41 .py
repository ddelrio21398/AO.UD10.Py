n = int(input("Número menor de 100: "))
if n < 100:
    print("Suma:", sum(x ** 2 for x in range(n - 4, 0, -4)))
else:
    print("Ha de ser menor de 100")