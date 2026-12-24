import unicodedata


def comptar_vocals(paraula):
    # Separa els accents perquè "à" compti com "a"
    text = unicodedata.normalize("NFD", paraula.lower())
    a, e, i, o, u = (text.count(v) for v in "aeiou")
    print(f"Hi ha {a} a's, {e} e's, {i} i's, {o} o's i {u} u's")

    
comptar_vocals(input("Paraula: "))