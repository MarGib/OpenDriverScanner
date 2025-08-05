from driverscanner import device_scanner
from tabulate import tabulate
import csv

def shorten(text, max_len=40):
    """
    Shortens the input text to a maximum length, appending '...' if truncated.
    Used to display device IDs in a more readable format.
    """
    return text if len(text) <= max_len else text[:max_len] + "..."

def main():
    print("OpenDriverScaner - Starting device scan...\n")
    devices = device_scanner.scan_devices()

    table_data = []
    # Define device function groups with keywords
    function_groups = {
        'Graphics': ['display', 'gpu', 'video', 'graphic', 'radeon', 'nvidia', 'intel(r) graphics'],
        'Audio': ['audio', 'sound', 'realtek', 'speaker', 'microphone'],
        'Network': ['ethernet', 'network', 'wireless', 'wifi', 'lan', 'wan'],
        'Bluetooth': ['bluetooth'],
        'Storage': ['disk', 'storage', 'nvme', 'ssd', 'hard drive', 'controller'],
        'Input Devices': ['keyboard', 'mouse', 'hid'],
        'Motherboard': ['motherboard', 'system board', 'chipset', 'pci bridge', 'host bridge'],
        'USB': ['usb', 'universal serial bus'],
        'Processors': ['processor', 'cpu'],
        'Cameras': ['camera', 'webcam'],
        'Other': []
    }

    # Group devices by function and status
    device_groups = {group: [] for group in function_groups.keys()}
    status_groups = {}

    for dev in devices:
        name = (dev.get("name") or "").strip().lower()
        if not name:
            continue

        # Function grouping
        assigned = False
        for group, keywords in function_groups.items():
            if any(keyword in name for keyword in keywords):
                device_groups[group].append(dev)
                assigned = True
                break
        if not assigned:
            device_groups['Other'].append(dev)

        # Status grouping
        status = dev.get("status", "N/A")
        if status not in status_groups:
            status_groups[status] = []
        status_groups[status].append(dev)

    # Display devices grouped by function
    table_data.append(["\n=== Devices by Function ===", "", ""])
    for group, group_devices in device_groups.items():
        if group_devices:  # Only show groups that have devices
            table_data.append([f"\n{group} ({len(group_devices)} devices)", "", ""])
            for dev in group_devices:
                table_data.append([
                    dev.get("name", "").strip(),
                    shorten(dev.get("device_id", "N/A")),
                    dev.get("status", "N/A")
                ])
            table_data.append(["", "", ""])

    # Display devices grouped by status
    table_data.append(["\n=== Devices by Status ===", "", ""])
    for status, status_devices in status_groups.items():
        table_data.append([f"\n{status} ({len(status_devices)} devices)", "", ""])
        for dev in status_devices:
            table_data.append([
                dev.get("name", "").strip(),
                shorten(dev.get("device_id", "N/A")),
                dev.get("status", "N/A")
            ])
        table_data.append(["", "", ""])

    # Add grand total
    total_devices = sum(len(devs) for devs in device_groups.values())
    table_data.append([f"\nTotal devices: {total_devices}", "", ""])

    # Add header for groups summary
    table_data.append(["\n=== Groups Summary ===", "", ""])
    for group, group_devices in device_groups.items():
        if group_devices:
            table_data.append([f"{group}", f"{len(group_devices)} devices", ""])
    table_data.append(["", "", ""])

    # Define headers and print table
    headers = ["Device Name", "Device ID (short)", "Status"]
    print(tabulate(table_data, headers=headers, tablefmt="fancy_grid", stralign="left"))

    # Export to CSV
    with open("devices_summary.csv", "w", newline='', encoding="utf-8") as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(headers)
        for row in table_data:
            if any(cell.strip() for cell in row):  # Skip empty lines
                writer.writerow(row)

    print("\n📁 Exported summary to devices_summary.csv")

if __name__ == "__main__":
    main()
