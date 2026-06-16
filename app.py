import asyncio
from bleak import BleakScanner

async def scan():
    print("🔍 Recherche des appareils Bluetooth...")

    devices = await BleakScanner.discover()

    print("\n📱 Appareils trouvés:")
    print("-------------------------")

    for d in devices:
        print(f"{d.name} - {d.address}")

asyncio.run(scan())