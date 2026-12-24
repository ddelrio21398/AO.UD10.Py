def nums_que_comencen_per(noms, lletra):
    total = 0
    for nom in noms:
        if nom.lower().startswith(lletra.lower()):
            total += 1
    return total


noms = input("Noms separats per espais: ").split()
lletra = input("Lletra: ")
print("Comencen per", lletra, ":", nums_que_comencen_per(noms, lletra))