import csv
from packaging import version

def load_driver_database(path="drivers_db.csv"):
    db = []
    with open(path, newline='', encoding="utf-8") as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            db.append({
                "fragment": row["device_id_fragment"].lower(),
                "latest_version": row["latest_version"],
                "latest_date": row["latest_date"],
                "source": row["source"]
            })
    return db

def compare_versions(device, db):
    local_version = device.get("version", "")
    local_id = device.get("device_id", "").lower()

    for entry in db:
        if entry["fragment"] in local_id:
            try:
                if version.parse(local_version) < version.parse(entry["latest_version"]):
                    return "⚠️ Outdated", entry["latest_version"], entry["source"]
                else:
                    return "✅ Up-to-date", entry["latest_version"], entry["source"]
            except Exception:
                return "❓ Error", entry["latest_version"], entry["source"]
    return "❓ Unknown", "", ""
