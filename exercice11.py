import matplotlib.pyplot as plt

def compte(lettre, texte):
    texte = texte.lower()
    n = 0
    for c in texte:
        if c == lettre:
            n = n + 1
    return n

def frequences(texte):
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    total = 0
    for l in alphabet:
        total = total + compte(l, texte)
    liste = []
    for l in alphabet:
        liste.append(compte(l, texte) / total)
    return liste

texte = "Bonjour tout le monde ceci est un texte sans accent"
plt.bar(list("abcdefghijklmnopqrstuvwxyz"), frequences(texte))
plt.show()
