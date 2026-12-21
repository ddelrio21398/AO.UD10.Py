def gran_de_tres(x,y,z):
    if x>y and x>z:
        return x
    elif y>x and y>z:
        return y
    else:
        return z

#Programa principal
a = int(input("Intro el primer número: "))
b = int(input("Intro el segon número: "))
c = int(input("Intro el tercer número: "))
print("El major de {}, {} i {} és {}".format(a, b, c, gran_de_tres(a,b,c)))