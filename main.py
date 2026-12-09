from bild import bildgroesse_byte
from raid import raid_nutzkapazitaet_gb
from scan import scangroesse_byte
from strom import stromkosten_cent
from uebertragung import uebertragungsdauer_s


def zahl(text):
    while True:
        eingabe = input(text)
        if eingabe.isdigit():
            return int(eingabe)
        print("Bitte eine ganze Zahl ab 0 eingeben.")


def ausgeben(ergebnis, einheit):
    if ergebnis == -1:
        print("Ungültige Eingabe.")
    else:
        print(f"Ergebnis: {ergebnis} {einheit}")


def bild():
    breite = zahl("Breite in Pixel: ")
    hoehe = zahl("Höhe in Pixel: ")
    farbtiefe = zahl("Farbtiefe in Bit: ")
    ausgeben(bildgroesse_byte(breite, hoehe, farbtiefe), "Byte")


def scan():
    breite = zahl("Breite in mm: ")
    hoehe = zahl("Höhe in mm: ")
    dpi = zahl("Auflösung in dpi: ")
    farbtiefe = zahl("Farbtiefe in Bit: ")
    ausgeben(scangroesse_byte(breite, hoehe, dpi, farbtiefe), "Byte")


def uebertragung():
    groesse = zahl("Dateigröße in MB: ")
    bandbreite = zahl("Bandbreite in Mbit/s: ")
    overhead = zahl("Overhead in Prozent: ")
    ausgeben(uebertragungsdauer_s(groesse, bandbreite, overhead), "Sekunden")


def raid():
    level = zahl("RAID-Level (0, 1, 5, 6, 10): ")
    anzahl = zahl("Anzahl der Platten: ")
    groesse = zahl("Größe einer Platte in GB: ")
    ausgeben(raid_nutzkapazitaet_gb(level, anzahl, groesse), "GB")


def strom():
    leistung = zahl("Leistung in Watt: ")
    stunden = zahl("Betriebsstunden pro Tag: ")
    tage = zahl("Anzahl der Tage: ")
    preis = zahl("Preis in Cent pro kWh: ")
    ausgeben(stromkosten_cent(leistung, stunden, tage, preis), "Cent")


def main():
    while True:
        print()
        print("IT-RECHNER")
        print("1  Speicherbedarf eines Bildes")
        print("2  Speicherbedarf eines Scans")
        print("3  Dauer einer Übertragung")
        print("4  Nutzbare Kapazität eines RAID-Verbunds")
        print("5  Stromkosten eines Geräts")
        print("0  Beenden")
        auswahl = zahl("Auswahl: ")
        if auswahl == 1:
            bild()
        elif auswahl == 2:
            scan()
        elif auswahl == 3:
            uebertragung()
        elif auswahl == 4:
            raid()
        elif auswahl == 5:
            strom()
        elif auswahl == 0:
            break
        else:
            print("Diesen Menüpunkt gibt es nicht.")


main()
