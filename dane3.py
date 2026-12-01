plik = open('dane3.txt')
temperatury = plik.readlines()
for i in range(len(temperatury)):
    temperatury[i] = float(temperatury[i].split()[2])

temperatury_sort = list(sorted(temperatury, reverse = True))

print(temperatury_sort)

class DanePogodowe:
    def __init__(self, data, godzina, temperatura, opad):
        self.data = data
        self.godzina = godzina
        self.temperatura = temperatura
        self.opad = opad
plik = open('dane3.txt')
dane = plik.readlines()
dane_pogodowe = []

for i in range(len(dane)):
    w = dane[i].split()
    dane_pogodowe.append(DanePogodowe(w[0], w[1], float(w[2]), float(w[3])))
