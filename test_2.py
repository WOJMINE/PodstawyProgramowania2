class CzlowiekRozumny:
    def __init__(self, plec, imie, nazwisko, wiek):
        self.imie = imie
        self.nazwisko = nazwisko
        self.wiek = wiek
        self.plec = plec
    def postarz_sie(self, o_ile):
        self.wiek += o_ile
    def zmien_imie(self, nowe_imie):
        self.imie = nowe_imie
    def pokaz_info(self):
        print(self.imie, self.nazwisko, self.wiek, self.plec)

czlowiek1 = CzlowiekRozumny('k', 'Zofia', 'Bajka', 30)
czlowiek2 = CzlowiekRozumny('k', 'Zofia', 'Bajka', 30)
czlowiek3 = CzlowiekRozumny('k', 'Zofia', 'Bajka', 30)
print(czlowiek1.imie, czlowiek1.nazwisko, czlowiek1.wiek)
czlowiek1.pokaz_info()
czlowiek1.postarz_sie(2107)
czlowiek1.pokaz_info()