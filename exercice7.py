from random import shuffle

eleves = ["Alice", "Bob", "Chloé", "David", "Emma", "Farid"]
shuffle(eleves)

for i in range(0, len(eleves) - 1, 2):
    print(eleves[i], "et", eleves[i + 1])

if len(eleves) % 2 == 1:
    print(eleves[-1], "est seul(e)")
