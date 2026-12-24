actual = int(input("Any actual: "))
dades = []
for i in range(4):
    nom = input("Nom: ")
    naix = int(input("Any de naixement: "))
    dades.append((nom, naix))

print(f"Any actual {actual}")
print(f"{'Nom':<20}{'Data naixement':<20}Anys que farà aquest any")
for nom, naix in dades:
    print(f"{nom:<20}{naix:<20}{actual - naix}")