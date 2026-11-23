p = 5
n = 5
liczba = [1, 0, 0, 1, 1]
w = 0
pot = 1
for i in range(n):
    w += liczba[i] * pot
    pot += liczba[i] * p

print(w)

def p2dec(p, n, liczba):
    w = 0
    pot = 1
    for i in range(n, 0, -1):
        w += liczba[i] * pot
        pot = pot * p
        print(w)
    return w

liczba = 11001
print(p2dec(liczba, n, liczba))

