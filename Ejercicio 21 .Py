def es_palindrom(a):
    if a == a[::-1]:
        return True
    else:
        return False

#Programa principal
a = input("Introdueix una paraula: ")
print(es_palindrom(a))