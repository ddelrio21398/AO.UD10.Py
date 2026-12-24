import random


secret = "".join(random.choice("0123456789") for _ in range(4))
intent = ""
while intent != secret:
    intent = input("Codi de 4 xifres: ")
    if len(intent) != 4 or not intent.isdigit():
        print("Han de ser 4 xifres")
        continue
    encerts = sum(s == i for s, i in zip(secret, intent))
    comuns = sum(min(secret.count(d), intent.count(d)) for d in set(intent))
    print(f"Encertats: {encerts} Coincideixen: {comuns - encerts}")
print("Has endevinat el codi!")