from driverscanner import device_scanner
from driverscanner.driver_checker import load_driver_database, compare_versions
from tabulate import tabulate
import csv


def shorten(text, max_len=40):
    return text if not text else text[:max_len] + "..." if len(text) > max_len else text


def main():
    print("OpenDriverScaner - Starting driver scan...\n")
    devices = device_scanner.scan_devices()
    db = load_driver_database("drivers_db.csv")

    headers = [
        "Device Name", "Device ID", "Your Version", "Latest Version",
        "Comparison", "Driver Date", "Source"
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

        table_data.append([
            name,
            shorten(device_id, 40),
            your_version,
            latest_version or "-",
            comparison,
            driver_date,
            source or "-"
        ])

    print(tabulate(table_data, headers=headers, tablefmt="fancy_grid", stralign="left"))

    # Export to CSV
    with open("drivers_full_report.csv", "w", newline='', encoding="utf-8") as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(headers)
        for row in table_data:
            writer.writerow(row)

    print("\n\U0001F4C5 Report exported to: drivers_full_report.csv")


if __name__ == "__main__":
    main()
