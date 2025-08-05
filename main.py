from driverscanner import device_scanner

def main():
    print("OpenDriverScaner - Starting device scan...")
    devices = device_scanner.scan_devices()
    for d in devices:
        print(d)

if __name__ == "__main__":
    main()
