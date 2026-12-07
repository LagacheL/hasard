from random import random

N = 100000
C = 0

for i in range(N):
    x = random()
    y = random()
    if x**2 + y**2 <= 1:
        C = C + 1

print(C / N)
print(4 * C / N)
