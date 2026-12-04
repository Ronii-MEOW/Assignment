from abc import ABC, abstractmethod


class Szallashely(ABC):
    def __init__(self, azonosito, fajta, iranyitoszam, varos, utca, hazszam):
        self.azonosito = azonosito
        self.fajta = fajta
        self.iranyitoszam = iranyitoszam
        self.varos = varos
        self.utca = utca
        self.hazszam = hazszam