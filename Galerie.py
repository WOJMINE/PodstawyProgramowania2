
class Galeria:
    def __init__(self, kraj, miasto, lokale):
        self.kraj = kraj
        self.miasto = miasto
        self.lokale = lokale

'''galeria1 = Galeria('PL', 'Gdańsk', [(10, 8), (2, 10), (8, 6)])
galeria2 = Galeria('PL', 'Warszawa', [(10, 8), (2, 10), (8, 6)])
galeria3 = Galeria('PL', 'Kraków', [(10, 8), (2, 10), (8, 6)])

galerie = [galeria1, galeria2, galeria3]

print(galeria1.miasto)
print(galeria1.lokale)
print(galeria1.lokale[1][0])'''

plik = open('galerie.txt')
dane = plik.readlines()

galerie = []

for x in dane:
    w = x.split()
    kraj = w[0]
    miasto = w[1]
    lokale = []
    for i in range(2, len(w), 2):
        dlugosc = int(w[i])
        szerokosc = int(w[i + 1])
        lokale.append((dlugosc, szerokosc))
    galeria = Galeria(kraj, miasto, lokale)
    galerie.append(galeria)
# Zadanie 2.3.
galerie_sort_miasta = list(sorted(galerie, key = lambda x: x.miasto))
'''for g in galerie_sort_miasta:
    print(g.kraj, g.miasto, g.lokale)'''

#Zadanie 2.4.
galerie_sort_powierzchnie = list(sorted(galerie, key = lambda x: sum([l[0] * l[1] for l in  x.lokale]), reverse = True))
'''for g in galerie_sort_powierzchnie:
    print(g.kraj, g.miasto, g.lokale)'''

#Zadanie 2.5. posortuj galerie po długości nazwy miasta i potem alfabetcznie
galerie_sort_dl_miasta = list(sorted(galerie, key = lambda x: (len(x.miasto), x.miasto)))
for g in galerie_sort_dl_miasta:
    print(g.kraj, g.miasto, g.lokale)