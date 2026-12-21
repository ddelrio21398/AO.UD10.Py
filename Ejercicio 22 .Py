def superposicio(l1, l2):
    for e in l1:
        if e in l2:
            return True
    return False

#Programa principal
l1 = [1, 2, 3]
l2 = [4, 3, 5]
print(superposicio(l1, l2))
