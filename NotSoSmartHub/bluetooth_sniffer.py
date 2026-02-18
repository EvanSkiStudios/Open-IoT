import asyncio
from bleak import BleakScanner, BleakClient


async def scan():
    devices = await BleakScanner.discover()
    for d in devices:
        print(d)


async def inspect(address):
    async with BleakClient(address) as client:
        services = client.services
        for service in services:
            print(service)


if __name__ == '__main__':
    while True:
        asyncio.run(scan())
