from driverscanner import device_scanner
from driverscanner.driver_checker import load_driver_database, compare_versions
from tabulate import tabulate
import csv
import urllib.parse
import re
import requests


def shorten(text, max_len=40):
    return text if not text else text[:max_len] + "..." if len(text) > max_len else text


def clean_device_id_for_search(device_id):
    patterns = [
        r"VEN_[0-9A-F]{4}&DEV_[0-9A-F]{4}",
        r"VID_[0-9A-F]{4}&PID_[0-9A-F]{4}",
        r"BTHENUM\\DEV_[0-9A-F]+",
        r"DEV_[0-9A-F]+",
        r"VID_[0-9A-F]+",
        r"PID_[0-9A-F]+",
        r"USB\\VID_[0-9A-F]{4}&PID_[0-9A-F]{4}"
    ]
    for pat in patterns:
        match = re.search(pat, device_id, re.IGNORECASE)
        if match:
            return match.group(0)

    clean_id = re.sub(r"[{}\\]", " ", device_id)
    clean_id = re.sub(r"[^\w\s.-]", "", clean_id)
    clean_id = re.sub(r"\s+", " ", clean_id).strip()
    return clean_id[:100]


def check_catalog_has_results(search_term):
    url = f"https://www.catalog.update.microsoft.com/Search.aspx?q={urllib.parse.quote_plus(search_term)}"
    try:
        response = requests.get(url, timeout=10)
        content = response.text.lower()

        no_results_indicators = [
            "nie odnaleziono żadnych wyników",
            "did not return any results",
            "no driver updates were found",
            "no results found"
        ]

        if any(phrase in content for phrase in no_results_indicators):
            return False, url

        if "noresulttext" in content or "search.aspx" in url and "searchresultsgridcontainer" not in content:
            return False, url

        return True, url
    except Exception:
        return False, url


def main():
    print("OpenDriverScaner - Starting driver scan...\n")
    devices = device_scanner.scan_devices()
    db = load_driver_database("drivers_db.csv")

    headers = [
        "Device Name", "Device ID", "Your Version", "Latest Version",
        "Comparison", "Driver Date", "Source", "Catalog Link", "In Catalog", "Search Term"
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
        if not search_term or any(
            search_term.lower().startswith(prefix) for prefix in ["storage", "volume", "root", "swd computer", "swd msrras"]
        ):
            catalog_status = "⚠️ N/D"
            catalog_link = "-"
        else:
            found, catalog_link = check_catalog_has_results(search_term)
            catalog_status = "✅ Tak" if found else "❌ Nie"

        table_data.append([
            name,
            shorten(device_id, 40),
            your_version,
            latest_version or "-",
            comparison,
            driver_date,
            source or "-",
            catalog_link,
            catalog_status,
            search_term
        ])

    print(tabulate(table_data, headers=headers, tablefmt="fancy_grid", stralign="left"))

    with open("drivers_full_report.csv", "w", newline='', encoding="utf-8") as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(headers)
        for row in table_data:
            writer.writerow(row)

    print("\n📁 Report exported to: drivers_full_report.csv")


if __name__ == "__main__":
    main()