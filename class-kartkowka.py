#Zadanie 1

class Produkt:
    def __init__(self, napis, producent, kod, dostawy, opinie):
        self.napis = napis
        self.producent = producent
        self.kod = kod
        self.dostawy = []
        self.opinie = []
    def dodaj_dostawe(self, ilosc, cena, data):
        self.dostawy.append((ilosc, cena, data))
    def dodaj_opinie(self, tresc, ocena):
        self.opinie.append((tresc, ocena))
    def pokaz_info(self):
        print(self.napis)
        print(self.producent)
        print(self.kod)

#Zadanie 2

p1 = Produkt("Monitor", "Samsung", "001235", [], [], )
p1.pokaz_info()

#Zadanie 3

p2 = Produkt("Klawiatura", "Logitech", "002783", [], [])

p3 = Produkt("Drukarka", "Brother", "003491", [], [])

magazyn = [p1, p2, p3]

#Zadanie 4

magazyn[0].dodaj_dostawe("15", "450,50", "12.11.2026")
magazyn[-1].dodaj_opinie("Bardzo dobra jakość wydruku", "5")
magazyn[1].dodaj_dostawe("30", "89.99", "17.11.2026")