CREATE TABLE szallashelyek (
    azonosito VARCHAR(8) PRIMARY KEY,
    fajta VARCHAR(20),
    iranyitoszam INTEGER,
    varos VARCHAR(100),
    utca VARCHAR(100),
    hazszam VARCHAR(20),
    tipus VARCHAR(20),
    alap_szoba_ar REAL,
    csillagok_szama INTEGER,
    wellness BOOLEAN,
    reggeli BOOLEAN,
    vizparti BOOLEAN
)
