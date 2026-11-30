'''lista = [-2, 0, 4, 12, -5]

lista_kwadratow = list(map(lambda x: x**2, lista))

print(lista_kwadratow)'''

lista = [4, 10, 12, 9, 5]
#Zadanie 1.1.
potegi = [(x ** 1, x ** 2, x ** 3, x ** 4, x ** 5) for x in lista]

'''potegi2 = [tuple([x ** 1 for i in range(1, 5)]) for x in lista]
print(potegi2)'''

#Zadanie 1.2.
potegi3 = list(map(lambda x: (x ** 1, x ** 2, x ** 3, x ** 4), lista))
print(potegi3)

#Zadanie 1.3.
lista_dat = ['20241101', '20231223', '20220711', '20230503']
lista_dat_slowniki =list(map(lambda x: {'rok': int(x[:4]), 'miesiąc': int(x[4:6]), 'dzień': int(x[6:])}, lista_dat))
print(lista_dat_slowniki)

