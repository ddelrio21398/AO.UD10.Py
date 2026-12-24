n = int(input("Número (1-20): "))
if 1 <= n <= 20:
    for i in range(1, 11):
        print(f"{n} x {i} = {n * i}")
else:
    print("Fora de rang")