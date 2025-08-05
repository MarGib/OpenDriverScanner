from driverscanner import device_scanner
from driverscanner.driver_checker import load_driver_database, compare_versions
from tabulate import tabulate
import csv
import urllib.parse
import re


def shorten(text, max_len=40):
    return text if not text else text[:max_len] + "..." if len(text) > max_len else text


def clean_device_id_for_search(device_id):
    # Usuń GUID-y i śmieciowe końcówki z Volume ID itp.
    clean_id = re.sub(r"[{}\\]", " ", device_id)  # usuń \ i {}
    clean_id = re.sub(r"[^\w\s.-]", "", clean_id)  # tylko znaki bezpieczne
    clean_id = re.sub(r"\s+", " ", clean_id).strip()  # uporządkuj spacje
    return clean_id[:100]  # ogranicz długość


def main():
    print("OpenDriverScaner - Starting driver scan...\n")
    devices = device_scanner.scan_devices()
    db = load_driver_database("drivers_db.csv")

    headers = [
        "Device Name", "Device ID", "Your Version", "Latest Version",
        "Comparison", "Driver Date", "Source", "Catalog Link"
    ]

    table_data = []
    for dev in devices:
        name = (dev.get("name") or "").strip()
        if not name:
            continue

        device_id = dev.get("device_id", "N/A")
        your_version = dev.get("version", "N/A")
        driver_date = dev.get("driver_date", "N/A")

        comparison, latest_version, source = compare_versions(dev, db)

        search_term = clean_device_id_for_search(device_id)
        encoded_id = urllib.parse.quote_plus(search_term)
        catalog_link = f"https://www.catalog.update.microsoft.com/Search.aspx?q={encoded_id}"

        table_data.append([
            name,
            shorten(device_id, 40),
            your_version,
            latest_version or "-",
            comparison,
            driver_date,
            source or "-",
            catalog_link
        ])

    print(tabulate(table_data, headers=headers, tablefmt="fancy_grid", stralign="left"))

    # Export to CSV
    with open("drivers_full_report.csv", "w", newline='', encoding="utf-8") as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(headers)
        for row in table_data:
            writer.writerow(row)

    print("\n📁 Report exported to: drivers_full_report.csv")


if __name__ == "__main__":
    main()
