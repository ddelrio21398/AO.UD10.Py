def es_de_traspas(any_):
    return (any_ % 4 == 0 and any_ % 100 != 0) or any_ % 400 == 0


n = int(input("Any: "))
if es_de_traspas(n):
    print("És de traspàs")
else:
    print("No és de traspàs")