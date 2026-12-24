def demanar(text, minim, maxim, tipus=float):
    while True:
        valor = tipus(input(f"{text} ({minim}-{maxim}): "))
        if minim <= valor <= maxim:
            return valor
        print("Fora de rang")

        
capital = demanar("Capital", 50000, 800000)
interes = demanar("Interès %", 0.5, 13)
anys = demanar("Anys", 3, 40, int)
final = capital * (1 + interes / 100) ** anys
print(f"Capital final: {final:.2f} €")