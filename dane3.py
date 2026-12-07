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
    def __str__(self):
        return f'{self.data} {self.godzina} {self.temperatura} {self.opad}'
plik = open('dane3.txt')
dane = plik.readlines()
dane_pogodowe = []

for i in range(len(dane)):
    w = dane[i].split()
    dane_pogodowe.append(DanePogodowe(w[0], w[1], float(w[2]), float(w[3])))


def szereguj_daty(d):
  rok = int(d.split('.')[0])
  miesiac = int(d.split('.')[1])
  dzien = int(d.split('.')[2])

  return(rok, miesiac, dzien)

def szereguj_godziny(g):
  godzina = int(g.split(':')[0])
  minuta = int(g.split(':')[1])

  return(godzina, minuta)

dane_pogodowe_sort = list(sorted(dane_pogodowe, key = lambda x: (szereguj_daty(x.data), szereguj_godziny(x.godzina))))

for e in dane_pogodowe_sort:
    print(e)

