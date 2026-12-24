def nums_que_comencen_per(noms):
    total = 0
    for nom in noms:
        if nom.lower().startswith(("a", "à")):
            total += 1
    return total
noms = input("Noms separats per espais: ").split()
print("Comencen per a:", nums_que_comencen_per(noms))