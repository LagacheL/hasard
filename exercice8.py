from random import randint

def de_urne():
    d = randint(1, 6)
    if d == 6:
        u = randint(1, 10)
    else:
        u = randint(1, 20)
    if u == 1:
        print("Le joueur a gagné")
    else:
        print("Le joueur a perdu")

de_urne()
