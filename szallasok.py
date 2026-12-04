from abc import ABC, abstractmethod


class Szallashely(ABC):
    def __init__(self, azonosito, fajta, iranyitoszam, varos, utca, hazszam):
        self.azonosito = azonosito
        self.fajta = fajta
        self.iranyitoszam = iranyitoszam
        self.varos = varos
        self.utca = utca
        self.hazszam = hazszam

    @property
    def azonosito(self):
        return self._azonosito

    @azonosito.setter
    def azonosito(self, ertek):
        if type(ertek) != str or len(ertek) != 8:
            raise ValueError("Az azonosító pontosan 8 karakterből álljon! ٩(ˋᗣˊ*)")
        self._azonosito = ertek

    @property
    def fajta(self):
        return self._fajta

    @fajta.setter
    def fajta(self, ertek):
        if ertek not in ["üzleti", "sport", "gyógy", "egyéb"]:
            raise ValueError("Érvénytelen szálláshelyfajta! ٩(ˋᗣˊ*)")
        self._fajta = ertek

    @property
    def iranyitoszam(self):
        return self._iranyitoszam

    @iranyitoszam.setter
    def iranyitoszam(self, ertek):
        if type(ertek) != int or ertek < 1000 or ertek > 9999:
            raise ValueError("Érvénytelen irányítószám, 1000 és 9999 közötti számot adj meg! ٩(ˋᗣˊ*)")
        self._iranyitoszam = ertek

    @property
    def varos(self):
        return self._varos

    @varos.setter
    def varos(self, ertek):
        if not ertek or not ertek.strip():
            raise ValueError("A város neve nem lehet üres! ٩(ˋᗣˊ*)")
        self._varos = ertek

    @property
    def utca(self):
        return self._utca

    @utca.setter
    def utca(self, ertek):
        if not ertek or not ertek.strip():
            raise ValueError("Az utca neve nem lehet üres! ٩(ˋᗣˊ*)")
        self._utca = ertek

    @abstractmethod
    def aktualis_ar(self):
        pass