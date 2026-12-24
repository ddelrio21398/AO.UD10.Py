def mostrar_majors_que(tupla, limit):
    for n in tupla:
        if n > limit:
            print(n)

            
text = input("Edats separades per espais: ")
edats = tuple(int(x) for x in text.split())
print("Majors de 18:")
mostrar_majors_que(edats, 18)