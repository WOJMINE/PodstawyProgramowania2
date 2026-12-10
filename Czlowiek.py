class Czlowiek:
    def __init__(self, imie, nazwisko, wiek):
        self.imie = imie
        self.nazwisko = nazwisko
        self.wiek = wiek
        self.wyksztalcenie = []

    def przedstaw_sie(self):
        print("Nazywam się {} {} i mam {} lat.".format(self.imie, self.nazwisko, self.wiek))

    def starzej_sie(self, ile_lat):
        self.wiek += ile_lat

    def dodaj_wyksztalcenie(self, wyksztalcenie):
        self.wyksztalcenie.append(wyksztalcenie)