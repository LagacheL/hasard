from random import random

def de_pipe():
    x = random()
    if x < 0.1252:
        return 1
    elif x < 0.2561:
        return 2
    elif x < 0.4718:
        return 3
    elif x < 0.6705:
        return 4
    elif x < 0.7828:
        return 5
    else:
        return 6

print(de_pipe())
