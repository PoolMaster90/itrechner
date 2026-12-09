# IT-Rechner

Kommandozeilenprogramm für typische Berechnungen aus dem IT-Alltag: Speicherbedarf von Bildern und Scans, Dauer einer Übertragung, Kapazität eines RAID-Verbunds und Stromkosten eines Geräts.

## Aufruf

```
python main.py
```

Das Programm startet erst, wenn alle fünf Module vorhanden sind. Die Tests laufen in VS Code in der Ansicht Testing oder mit `python -m pytest`.

## Dateien

| Modul | Funktion | Tests |
| --- | --- | --- |
| `bild.py` | `bildgroesse_byte` | `test_bild.py` |
| `scan.py` | `scangroesse_byte` | `test_scan.py` |
| `uebertragung.py` | `uebertragungsdauer_s` | `test_uebertragung.py` |
| `raid.py` | `raid_nutzkapazitaet_gb` | `test_raid.py` |
| `strom.py` | `stromkosten_cent` | `test_strom.py` |
