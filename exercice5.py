from random import randint

def de_pipe():
    n = randint(1, 100)
    if n <= 10:
        return 1
    elif n <= 25:
        return 2
    elif n <= 40:
        return 3
    elif n <= 55:
        return 4
    elif n <= 70:
        return 5
    else:
        return 6

for i in range(100):
    print(de_pipe())
