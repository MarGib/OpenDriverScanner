import wmi

def scan_devices():
    import wmi
    c = wmi.WMI()
    devices = []
    for item in c.Win32_PnPSignedDriver():
        devices.append({
            "name": item.DeviceName,
            "device_id": item.DeviceID,
            "status": item.Status,
            "version": item.DriverVersion,
            "driver_date": str(item.DriverDate),
            "manufacturer": item.Manufacturer,
            "inf_name": item.InfName,
        })
    return devices


