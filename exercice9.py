from random import randint

def affichage():
    return [randint(1, 9), randint(0, 9), randint(0, 9)]

def gain(partie):
    a, b, c = partie
    if a == b and b == c:
        return 50
    elif b == a + 1 and c == b + 1:
        return 20
    else:
        return 0

def gain_moyen(n):
    total = 0
    for i in range(n):
        total = total + gain(affichage())
    return total / n

print(gain_moyen(100000))
