from Czlowiek import Czlowiek

class S(Czlowiek):
    def __init__(self, imie, nazwisko, wiek, stopien_awansu, staz_pracy, egzaminator_cke, przedmioty):
        super().__init__(imie, nazwisko, wiek)
        self.stopien_awansu = stopien_awansu
        self.staz_pracy = staz_pracy
        self.egzaminator_cke = egzaminator_cke
        self.przedmioty = []
    def przedstaw_sie(self):
        super().przedstaw_sie()
        print(f'awans: {self.stopien_awansu}, staz: {self.staz_pracy}, cke: {self.egzaminator_cke}, przedmioty: {self.przedmioty}, imie: {self.imie}, nazwisko: {self.nazwisko}')
    def __eq__(self, other):
        if vars(self) == vars(other):
            return True
        else:
            return False

n1 = S('Werhner', 'von Braun', 47, 'Dyrektor', 15, False, ['Historia', 'Mechatronika', 'Geografia'])
n1.przedstaw_sie()
n1.starzej_sie(2)
n1.przedstaw_sie()
print(type(n1))

n2 = S('Werhner', 'von Braun', 47, 'Dyrektor', 15, False, ['Historia', 'Mechatronika', 'Geografia'])
n3 = S('Werhner', 'von Braun', 47, 'Dyrektor', 15, False, ['Historia', 'Mechatronika', 'Geografia'])

#Czy są identyczne:
print(n2 is n3)

#Czy są różne:
print(n2 == n3)


