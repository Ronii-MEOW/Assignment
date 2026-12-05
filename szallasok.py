from abc import ABC, abstractmethod
from datetime import datetime as dt
import hashlib
import psycopg2
from colorama import Fore, Style, init
init(autoreset=True)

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

class EpitettSzallas(Szallashely, ABC):

        def __init__(self, azonosito, fajta, iranyitoszam, varos, utca, hazszam,
                     alap_szoba_ar, csillagok):
            super().__init__(azonosito, fajta, iranyitoszam, varos, utca, hazszam)
            self.alap_szoba_ar = alap_szoba_ar
            self.csillagok_szama = csillagok

        @property
        def alap_szoba_ar(self):
            return self._alap_szoba_ar

        @alap_szoba_ar.setter
        def alap_szoba_ar(self, ertek):
            if type(ertek) not in (int, float) or ertek <= 0:
                raise ValueError("Az alap szobaár csak pozitív szám lehet! ٩(ˋᗣˊ*)")
            self._alap_szoba_ar = ertek

        @property
        def csillagok_szama(self):
            return self._csillagok_szama

        @csillagok_szama.setter
        def csillagok_szama(self, ertek):
            if type(ertek) != int or ertek < 1 or ertek > 5:
                raise ValueError("A csillagok száma 1 és 5 közötti lehet! ٩(ˋᗣˊ*)")
            self._csillagok_szama = ertek

        def aktualis_ar(self):
            return self.alap_szoba_ar + (self.alap_szoba_ar / 10 * self.csillagok_szama)


class Szalloda(EpitettSzallas):

    def __init__(self, azonosito, fajta, iranyitoszam, varos, utca, hazszam,
                 alap_szoba_ar, csillagok_szama, wellness):
        super().__init__(azonosito, fajta, iranyitoszam, varos, utca, hazszam,
                         alap_szoba_ar, csillagok_szama)
        self.wellness = wellness

    @property
    def wellness(self):
        return self._wellness

    @wellness.setter
    def wellness(self, ertek):
        if type(ertek) != bool:
            raise ValueError("A wellness csak igaz vagy hamis lehet! ٩(ˋᗣˊ*)")
        self._wellness = ertek


class Panzio(EpitettSzallas):

    def __init__(self, azonosito, fajta, iranyitoszam, varos, utca, hazszam,
                 alap_szoba_ar, csillagok_szama, reggeli):
        super().__init__(azonosito, fajta, iranyitoszam, varos, utca, hazszam,
                         alap_szoba_ar, csillagok_szama)
        self.reggeli = reggeli

    @property
    def reggeli(self):
        return self._reggeli

    @reggeli.setter
    def reggeli(self, ertek):
        if type(ertek) != bool:
            raise ValueError("A reggeli csak igaz vagy hamis lehet! ٩(ˋᗣˊ*)")
        self._reggeli = ertek


class Camping(Szallashely):

    def __init__(self, azonosito, fajta, iranyitoszam, varos, utca, hazszam,
                 vizparti):
        super().__init__(azonosito, fajta, iranyitoszam, varos, utca, hazszam)
        self.vizparti = vizparti

    @property
    def vizparti(self):
        return self._vizparti

    @vizparti.setter
    def vizparti(self, ertek):
        if type(ertek) != bool:
            raise ValueError("A vízparti értéke csak igaz vagy hamis lehet! ٩(ˋᗣˊ*)")
        self._vizparti = ertek

    def aktualis_ar(self):
        if self.vizparti:
            return 5000
        return 3500

class Foglalas:
    def __init__(self, szallashely_azonosito, nev, telefon, email, kezdet, veg):
        self.szallashely_azonosito = szallashely_azonosito
        self.nev = nev
        self.telefon = telefon
        self.email = email
        self.kezdet = kezdet
        self.veg = veg

        if type(szallashely_azonosito) != str or len(szallashely_azonosito) != 8:
            raise ValueError("Érvénytelen szálláshely azonosító, 8 karakternyi szöveget adj meg! ٩(ˋᗣˊ*)")

        if not nev.strip():
            raise ValueError("A név nem lehet üres! ٩(ˋᗣˊ*)")

        if not telefon.strip():
            raise ValueError("A telefonszám nem lehet üres! ٩(ˋᗣˊ*)")

        if "@" not in email or (".com" not in email and ".hu" not in email):
            raise ValueError("Érvénytelen e-mail cím! ٩(ˋᗣˊ*)")

        try:
            self.kezdet = dt.strptime(kezdet, "%Y-%m-%d").date()
            self.veg = dt.strptime(veg, "%Y-%m-%d").date()
        except ValueError:
            raise ValueError("A dátum formátuma év-hónap-nap legyen! ٩(ˋᗣˊ*)")

        if self.kezdet >= self.veg:
            raise ValueError("A foglalás vége későbbi legyen a kezdeténél! ٩(ˋᗣˊ*)")


class IdoszakosAjanlat:
    def __init__(self, szallashely_azonosito, kedvezmeny, kezdet, veg):
        self.szallashely_azonosito = szallashely_azonosito
        self.kedvezmeny = kedvezmeny

        if type(szallashely_azonosito) != str or len(szallashely_azonosito) != 8:
            raise ValueError("Érvénytelen szálláshely azonosító, 8 karakternyi szöveget adj meg! ٩(ˋᗣˊ*)")

        if type(kedvezmeny) not in (int, float) or kedvezmeny <= 0 or kedvezmeny > 100:
            raise ValueError("A kedvezmény 0 és 100 százalék közötti legyen! ٩(ˋᗣˊ*)")

        try:
            self.kezdet = dt.strptime(kezdet, "%Y-%m-%d").date()
            self.veg = dt.strptime(veg, "%Y-%m-%d").date()
        except ValueError:
            raise ValueError("A dátum formátuma év-hónap-nap legyen! ٩(ˋᗣˊ*)")

        if self.kezdet >= self.veg:
            raise ValueError("Az ajánlat vége későbbi legyen a kezdeténél! ٩(ˋᗣˊ*)")

    def ervenyes(self, datum):
        return self.kezdet <= datum <= self.veg

    def akcios_ar(self, eredeti_ar):
        return eredeti_ar * (1 - self.kedvezmeny / 100)

class Felhasznalo:
    def __init__(self, felhasznalonev, jelszo, jogosultsag):
        if not felhasznalonev.strip():
            raise ValueError("A felhasználónév nem lehet üres! ٩(ˋᗣˊ*)")

        if not jelszo:
            raise ValueError("A jelszó nem lehet üres! ٩(ˋᗣˊ*)")

        jogosultsag = jogosultsag.lower()
        if jogosultsag not in ("admin", "felhasználó"):
            raise ValueError("Érvénytelen jogosultság! ٩(ˋᗣˊ*)")

        self.felhasznalonev = felhasznalonev
        self.jelszo_hash = hashlib.sha256(
            jelszo.encode("utf-8")
        ).hexdigest()
        self.jogosultsag = jogosultsag

    def jelszo_ellenorzo(self, jelszo):
        megadott_hash = hashlib.sha256(
            jelszo.encode("utf-8")
        ).hexdigest()

        return self.jelszo_hash == megadott_hash

def szallashely_mentes(szallashely):
    kapcsolat = adatbazis_kapcsolat()
    kurzor = kapcsolat.cursor()

    if type(szallashely) == Szalloda:
        tipus = "Szalloda"
        alap_ar = szallashely.alap_szoba_ar
        csillag = szallashely.csillagok_szama
        wellness = szallashely.wellness
        reggeli = None
        vizparti = None

    elif type(szallashely) == Panzio:
        tipus = "Panzio"
        alap_ar = szallashely.alap_szoba_ar
        csillag = szallashely.csillagok_szama
        wellness = None
        reggeli = szallashely.reggeli
        vizparti = None

    else:
        tipus = "Camping"
        alap_ar = None
        csillag = None
        wellness = None
        reggeli = None
        vizparti = szallashely.vizparti

    kurzor.execute("""
        INSERT INTO szallashelyek
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
    """, (
        szallashely.azonosito,
        szallashely.fajta,
        szallashely.iranyitoszam,
        szallashely.varos,
        szallashely.utca,
        szallashely.hazszam,
        tipus,
        alap_ar,
        csillag,
        wellness,
        reggeli,
        vizparti
    ))

    kapcsolat.commit()
    kurzor.close()
    kapcsolat.close()
def szallashely_torlese(azonosito):
    kapcsolat = adatbazis_kapcsolat()
    kurzor = kapcsolat.cursor()
    kurzor.execute(
        "DELETE FROM szallashelyek WHERE azonosito = %s",
        (azonosito,)
    )
    kapcsolat.commit()
    kurzor.close()
    kapcsolat.close()

def szallashelyek_betoltese():
    kapcsolat = adatbazis_kapcsolat()
    kurzor = kapcsolat.cursor()

    kurzor.execute("SELECT * FROM szallashelyek")
    adatok = kurzor.fetchall()

    szallashelyek = SzallashelyekListaja()

    for adat in adatok:
        azonosito, fajta, iranyitoszam, varos, utca, hazszam, tipus, alap_ar, csillag, wellness, reggeli, vizparti = adat

        if tipus == "Szalloda":
            szallashely = Szalloda(
                azonosito, fajta, iranyitoszam, varos, utca, hazszam,
                alap_ar, csillag, wellness
            )

        elif tipus == "Panzio":
            szallashely = Panzio(
                azonosito, fajta, iranyitoszam, varos, utca, hazszam,
                alap_ar, csillag, reggeli
            )

        else:
            szallashely = Camping(
                azonosito, fajta, iranyitoszam, varos, utca, hazszam,
                vizparti
            )

        list.append(szallashelyek, szallashely)

    kurzor.close()
    kapcsolat.close()

    return szallashelyek

def szallashely_modositasa(regi_azonosito, szallashely):
    kapcsolat = adatbazis_kapcsolat()
    kurzor = kapcsolat.cursor()

    if type(szallashely) == Szalloda:
        tipus = "Szalloda"
        alap_ar = szallashely.alap_szoba_ar
        csillag = szallashely.csillagok_szama
        wellness = szallashely.wellness
        reggeli = None
        vizparti = None

    elif type(szallashely) == Panzio:
        tipus = "Panzio"
        alap_ar = szallashely.alap_szoba_ar
        csillag = szallashely.csillagok_szama
        wellness = None
        reggeli = szallashely.reggeli
        vizparti = None

    else:
        tipus = "Camping"
        alap_ar = None
        csillag = None
        wellness = None
        reggeli = None
        vizparti = szallashely.vizparti

    kurzor.execute("""
        UPDATE szallashelyek
        SET azonosito = %s,
            fajta = %s,
            iranyitoszam = %s,
            varos = %s,
            utca = %s,
            hazszam = %s,
            tipus = %s,
            alap_szoba_ar = %s,
            csillagok_szama = %s,
            wellness = %s,
            reggeli = %s,
            vizparti = %s
        WHERE azonosito = %s
    """, (
        szallashely.azonosito,
        szallashely.fajta,
        szallashely.iranyitoszam,
        szallashely.varos,
        szallashely.utca,
        szallashely.hazszam,
        tipus,
        alap_ar,
        csillag,
        wellness,
        reggeli,
        vizparti,
        regi_azonosito
    ))
    kapcsolat.commit()
    kurzor.close()
    kapcsolat.close()

class SzallashelyekListaja(list):

    def append(self, szallashely):
        if type(szallashely) not in (Szalloda, Panzio, Camping):
            raise TypeError("Csak szálloda, panzió vagy camping adható hozzá! ٩(ˋᗣˊ*)")

        for elem in self:
            if elem.azonosito == szallashely.azonosito:
                raise ValueError("Ilyen azonosítóval már létezik szálláshely! ٩(ˋᗣˊ*)")

        szallashely_mentes(szallashely)
        super().append(szallashely)

    def torles(self, azonosito):
        for elem in self:
            if elem.azonosito == azonosito:
                szallashely_torlese(azonosito)
                super().remove(elem)
                return

        raise ValueError("Nem található ilyen azonosítójú szálláshely! ٩(ˋᗣˊ*)")

    def listazas(self):
        if len(self) == 0:
            print("A szálláshelylista üres.")
            return

        for elem in self:
            print("Azonosító:", elem.azonosito)
            print("Fajta:", elem.fajta)
            print("Irányítószám:", elem.iranyitoszam)
            print("Város:", elem.varos)
            print("Utca:", elem.utca)
            print("Házszám:", elem.hazszam)
            print("Aktuális ár:", elem.aktualis_ar())

            if type(elem) == Szalloda:
                print("Wellness:", elem.wellness)

            elif type(elem) == Panzio:
                print("Reggeli:", elem.reggeli)

            elif type(elem) == Camping:
                print("Vízparti:", elem.vizparti)

    def kereses(self, azonosito=None, varos=None, fajta=None):
        talalatok = []

        for elem in self:
            if azonosito is not None and elem.azonosito != azonosito:
                continue

            if varos is not None and elem.varos.lower() != varos.lower():
                continue

            if fajta is not None and elem.fajta.lower() != fajta.lower():
                continue

            talalatok.append(elem)

        return talalatok

    def modositas(self, azonosito, uj_azonosito=None,
                  fajta=None, iranyitoszam=None, varos=None,
                  utca=None, hazszam=None, alap_szoba_ar=None,
                  csillagok_szama=None, wellness=None,
                  reggeli=None, vizparti=None):

        szallashely = None
        for elem in self:
            if elem.azonosito == azonosito:
                szallashely = elem
                break
        if szallashely is None:
            raise ValueError("Nem található ilyen szálláshely! ٩(ˋᗣˊ*)")
        if uj_azonosito is not None:
            for elem in self:
                if elem.azonosito == uj_azonosito and elem != szallashely:
                    raise ValueError("Ez az azonosító már foglalt! ٩(ˋᗣˊ*)")

        regi_adatok = {
            "azonosito": szallashely.azonosito,
            "fajta": szallashely.fajta,
            "iranyitoszam": szallashely.iranyitoszam,
            "varos": szallashely.varos,
            "utca": szallashely.utca,
            "hazszam": szallashely.hazszam
        }
        if uj_azonosito is not None:
            regi_adatok["azonosito"] = szallashely.azonosito

        if type(szallashely) in (Szalloda, Panzio):
            regi_adatok["alap_szoba_ar"] = szallashely.alap_szoba_ar
            regi_adatok["csillagok_szama"] = szallashely.csillagok_szama

        if type(szallashely) == Szalloda:
            regi_adatok["wellness"] = szallashely.wellness

        elif type(szallashely) == Panzio:
            regi_adatok["reggeli"] = szallashely.reggeli

        elif type(szallashely) == Camping:
            regi_adatok["vizparti"] = szallashely.vizparti

        try:
            if uj_azonosito is not None:
                szallashely.azonosito = uj_azonosito

            if fajta is not None:
                szallashely.fajta = fajta

            if iranyitoszam is not None:
                szallashely.iranyitoszam = iranyitoszam

            if varos is not None:
                szallashely.varos = varos

            if utca is not None:
                szallashely.utca = utca

            if hazszam is not None:
                szallashely.hazszam = hazszam

            if type(szallashely) in (Szalloda, Panzio):
                if alap_szoba_ar is not None:
                    szallashely.alap_szoba_ar = alap_szoba_ar

                if csillagok_szama is not None:
                    szallashely.csillagok_szama = csillagok_szama

            if type(szallashely) == Szalloda and wellness is not None:
                szallashely.wellness = wellness

            elif type(szallashely) == Panzio and reggeli is not None:
                szallashely.reggeli = reggeli

            elif type(szallashely) == Camping and vizparti is not None:
                szallashely.vizparti = vizparti
        except (ValueError, TypeError):
            for kulcs in regi_adatok:
                setattr(szallashely, kulcs, regi_adatok[kulcs])

            raise
        szallashely_modositasa(azonosito,szallashely)
        print("A szálláshely adatai sikeresen módosultak! >^^<")


def adatbazis_kapcsolat():
    kapcsolat = psycopg2.connect(
        host="localhost",
        database="postgres",
        user="postgres",
        password="Meow>^^<",
        port="5432"
    )
    return kapcsolat

def naplozas(uzenet):
    with open("naplo.txt", "a", encoding="utf-8") as fajl:
        fajl.write(f"{dt.now()} - {uzenet}\n")

def menu():
    print(Fore.LIGHTMAGENTA_EX + "────𓂃⾕ ོ☼𓂃────")
    print(Fore.LIGHTCYAN_EX + "     SZÁLLÁSHELYKEZELŐ      ")
    print(Fore.LIGHTMAGENTA_EX + "────𓂃⾕ ོ☼𓂃────")

    print(Fore.LIGHTBLACK_EX + "\n  1. Szálláshelyek listázása")
    print("  2. Új szálláshely felvétele")
    print("  3. Szálláshely módosítása")
    print("  4. Szálláshely törlése")
    print("  5. Keresés és szűrés")
    print("  6. Rendezés")
    print("  7. Statisztikák")
    print("  8. Részletes szállásadatok")
    print("  9. Foglalások")
    print(" 10. Kilépés")

    print(Fore.LIGHTMAGENTA_EX + "\n────𓂃⾕ ོ☼𓂃────")



def uj_szallashely(szallashelyek):
    print(Fore.LIGHTMAGENTA_EX + "\n────𓂃⾕ ོ☼𓂃────")
    print("\n      ÚJ SZÁLLÁSHELY      ")
    print("1. Szálloda")
    print("2. Panzió")
    print("3. Camping")

    tipus = input("Válassz típust: ")

    try:
        azonosito = input("Azonosító: ")
        fajta = input("Fajta (üzleti/sport/gyógy/egyéb): ")
        iranyitoszam = int(input("Irányítószám: "))
        varos = input("Város: ")
        utca = input("Utca: ")
        hazszam = input("Házszám: ")

        if tipus == "1":
            alap_ar = float(input("Alap szobaár: "))
            csillagok = int(input("Csillagok száma: "))
            wellness = input("Wellness (igen/nem): ").lower() == "igen"

            szallashely = Szalloda(
                azonosito, fajta, iranyitoszam, varos, utca,
                hazszam, alap_ar, csillagok, wellness
            )

        elif tipus == "2":
            alap_ar = float(input("Alap szobaár: "))
            csillagok = int(input("Csillagok száma: "))
            reggeli = input("Reggeli (igen/nem): ").lower() == "igen"

            szallashely = Panzio(
                azonosito, fajta, iranyitoszam, varos, utca,
                hazszam, alap_ar, csillagok, reggeli
            )

        elif tipus == "3":
            vizparti = input("Vízparti (igen/nem): ").lower() == "igen"

            szallashely = Camping(
                azonosito, fajta, iranyitoszam, varos, utca,
                hazszam, vizparti
            )

        else:
            print("Érvénytelen típus!")
            return

        szallashelyek.append(szallashely)
        print(Fore.GREEN + "Sikeres hozzáadás!")
        naplozas(f"Új szálláshely hozzáadva: {szallashely.azonosito}")


    except (ValueError, TypeError) as hiba:
        print(Fore.RED + f"Hibás adat: {hiba}")
        naplozas(f"Hibás adatbevitel: {hiba}")


def main():
    naplozas("A program elindult")
    szallashelyek = szallashelyek_betoltese()
    print(Fore.LIGHTMAGENTA_EX + "\nBetöltött szálláshelyek:")
    szallashelyek.listazas()
    while True:
        menu()
        valasztas = input(Fore.LIGHTCYAN_EX + "\n➤ Választás: ")

        match valasztas:
            case "1":
                szallashelyek.listazas()

            case "2":
                uj_szallashely(szallashelyek)

            case "3":
                azonosito = input("Módosítandó szálláshely azonosítója: ")

                print("Hagyd üresen azt a mezőt, amit nem szeretnél módosítani!")

                uj_azonosito = input("Új azonosító: ") or None
                fajta = input("Új fajta: ") or None
                varos = input("Új város: ") or None
                utca = input("Új utca: ") or None
                hazszam = input("Új házszám: ") or None
                iranyitoszam = input("Új irányítószám: ")
                try:
                    if iranyitoszam:
                        iranyitoszam = int(iranyitoszam)
                    else:
                        iranyitoszam = None

                    szallashelyek.modositas(
                        azonosito,
                        uj_azonosito=uj_azonosito,
                        fajta=fajta,
                        varos=varos,
                        utca=utca,
                        hazszam=hazszam,
                        iranyitoszam=iranyitoszam
                    )
                    naplozas(f"Szálláshely módosítva: {azonosito}")

                except (ValueError, TypeError) as hiba:
                    print(Fore.RED + str(hiba))
            case "4":
                azonosito = input("Törlendő azonosító: ")
                megerosites = input("Biztosan törlöd? (igen/nem): ")

                if megerosites.lower() == "igen":
                    try:
                        szallashelyek.torles(azonosito)
                        print(Fore.GREEN + "Sikeres törlés!")
                        naplozas(f"Szálláshely törölve: {azonosito}")

                    except ValueError as hiba:
                        print(Fore.RED + str(hiba))
                        naplozas(f"Sikertelen törlés: {hiba}")
                else:
                    print("Törlés megszakítva.")
            case "5":
                azonosito = input("Azonosító (Enter, ha nincs): ")
                fajta = input("Fajta (Enter, ha nincs): ")

                talalatok = szallashelyek.kereses(
                    azonosito=azonosito or None,
                    fajta=fajta or None
                )

                for elem in talalatok:
                    print(elem.azonosito, elem.fajta, elem.varos)

                if not talalatok:
                    print("Nincs találat.")

            case "6":
                print("1. Azonosító szerint")
                print("2. Fajta szerint")
                rendezes = input("Választás: ")

                match rendezes:
                    case "1":
                        rendezett = sorted(szallashelyek, key=lambda x: x.azonosito)
                    case "2":
                        rendezett = sorted(szallashelyek, key=lambda x: x.fajta)
                    case _:
                        print("Érvénytelen választás! ٩(ˋᗣˊ*)")
                        continue

                for elem in rendezett:
                    print(elem.azonosito, elem.fajta, elem.varos)

            case "7":
                tipusok = ["Szalloda", "Panzio", "Camping"]

                for tipus in tipusok:
                    db = sum(1 for elem in szallashelyek
                             if type(elem).__name__ == tipus)
                    print(f"{tipus}: {db} db")

                epitett = [elem for elem in szallashelyek
                           if type(elem).__name__ in ("Szalloda", "Panzio")]

                if epitett:
                    atlag = sum(elem.alap_szoba_ar for elem in epitett) / len(epitett)
                    print(f"Átlagos épített szálláshely ár: {atlag:.2f} Ft")

                if szallashelyek:
                    leggyakoribb = max(
                        tipusok,
                        key=lambda tipus: sum(
                            1 for elem in szallashelyek
                            if type(elem).__name__ == tipus
                        )
                    )
                    print(f"Leggyakoribb típus: {leggyakoribb}")


                varos = input("Add meg a várost: ")

                varos_db = sum(
                    1 for elem in szallashelyek
                    if elem.varos.lower() == varos.lower()
                )

                print(f"{varos} városban {varos_db} szálláshely található.")

            case "8":
                azonosito = input("Szálláshely azonosítója: ")
                talalatok = szallashelyek.kereses(azonosito=azonosito)

                if talalatok:
                    for elem in talalatok:
                        print(f"Azonosító: {elem.azonosito}")
                        print(f"Fajta: {elem.fajta}")
                        print(f"Irányítószám: {elem.iranyitoszam}")
                        print(f"Város: {elem.varos}")
                        print(f"Utca: {elem.utca}")
                        print(f"Házszám: {elem.hazszam}")
                        print(f"Aktuális ár: {elem.aktualis_ar()} Ft")
                else:
                    print("Nincs ilyen szálláshely!")

            case "9":
                print("Foglalások kezelése")

            case "10":
                megerosites = input("Biztosan kilépsz? (igen/nem): ")

                if megerosites.lower() == "igen":
                    naplozas("A program leállt.")
                    print(Fore.LIGHTMAGENTA_EX + "Pápá! ^^")
                    break
            case _:
                print(Fore.RED + "Érvénytelen választás! ٩(ˋᗣˊ*)")
                naplozas(f"Hibás menüválasztás: {valasztas}")

        input(Fore.LIGHTBLACK_EX + "\nNyomj Entert a folytatáshoz...")







if __name__ == '__main__':
    main()
