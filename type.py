# Zad 1.1
liczba = 127
print(type(liczba))
print(dir(liczba))

# Zad 1.2.
napis = "informatyka"
print(type(napis))
print(dir(napis))

# Zad 1.3.
def suma_cyfr(liczba):
    liczba2 = str(liczba)
    suma = 0
    for i in liczba2:
        i = int(i)
        suma += i
    return suma
print(type(suma_cyfr))
print(dir(suma_cyfr))
print(suma_cyfr(40003))

#Zad 2.1
lista = [3, 7, 8, 1, 9]
krotka = (3, 7, 8, 1, 9)
napis = ('matematyka')

'''lista2 = [[1, 2], (4, 5), (1, 2)]
print(set(lista2))'''

lista[3] = 9 #jest mutowalna
#krotka[3] = 9 #nie jest mutowalna
#napis[3] = 'm'

# Zad 2.2.
liczba = 5
print(id(liczba))

# Zad 2.3.
krotka2 = (3, 11, 9, [6, 7, 1])
krotka2[3].append(27)
print(id(krotka2))

# Zad 3.1.
liczba3 = 5
liczba4 = 5

print(liczba3 == liczba4)
print(liczba3 is liczba4)

krotka3 = (3, 4, 5)
krotka4 = (3, 4, 5)
print(krotka3 is krotka4)

#Obiekty niemutowalne o takiej samej zawartości są identyczne (is) oraz równe (==)

# Zad 3.4.
lista2 = [3, 9, 4, 6]
lista3 = [3, 9, 4, 6]

krotka5 = (4, 9, 1, 8)
krotka6 = (4, 9, 1, 8)

zbior1 = {4, 1, 2, 0, 11}
zbior2 = {4, 1, 2, 0, 11}
print(zbior1 == zbior2)
print(zbior1 is zbior2)

# Zad 3.5.
lista4 = [5, 9, 11, 4, 9]
lista5 = lista4

'''lista4[3] = 10
print(lista4)
print(lista5)

print(lista4 == lista5)
print(lista4 is lista5)'''

lista5 = lista4.copy()
print(lista4 == lista5)
print(lista4 is lista5)

lista6 = [[1, 2, 3], [4, 5, 6]]
lista7 = lista6.copy()
lista7.append([7, 8, 9])
print(lista6)
print(lista7)

lista7[0][1] = 5
print(lista6)
print(lista7)

# Zad 4.1.
def pole_prostokata(a, b):
    return a * b
funkcja = pole_prostokata
print(pole_prostokata(2, 3))
print(funkcja(2, 3))

#Zadanie 4.2.
def dodaj_wektory(u, v):
    return[u[0] + v[0], u[1] + v[1] + u[1]]

def odejmij_wektory(u, v):
    return[[u[0] - v[0], u[1] - v[1]]]
def pomnoz_wektory(u, v):
    return[u[0] * v[0], u[1] * v[1]]

def operacja(dzialanie, u, v):
    return dzialanie(u, v)

print(operacja(dodaj_wektory, [1, 5], [8, 9]))