# OpenDriverScanner

A command-line tool that lists Windows devices and their drivers, and checks whether each one can be found in the Microsoft Update Catalog.

> **Status:** early prototype. It reports; it does not download or install drivers.

*Narzędzie wiersza poleceń, które wypisuje urządzenia i sterowniki w systemie Windows oraz sprawdza je w katalogu Microsoft Update. Wczesny prototyp.*

## What works

- Lists installed devices with driver version and date, read through WMI
- Looks up each device in the Microsoft Update Catalog and adds a link
- Compares versions with a small local database, `drivers_db.csv` (three sample entries)
- Saves the result to `drivers_full_report.csv`

## Planned

- Downloading and installing drivers
- Creating a restore point before changes
- A graphical interface

## Usage

Requires Windows and Python 3.

```powershell
pip install -r requirements.txt
python main.py
```

The report contains hardware identifiers of your computer, so check it before you share it.
