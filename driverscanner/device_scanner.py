import wmi

def scan_devices():
    c = wmi.WMI()
    devices = []
    for item in c.Win32_PnPEntity():
        devices.append({
            "name": item.Name,
            "device_id": item.DeviceID,
            "status": item.Status
        })
    return devices
