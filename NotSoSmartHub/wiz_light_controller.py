import os
import sys
import asyncio
from dotenv import load_dotenv
from pywizlight import wizlight, PilotBuilder

load_dotenv()
WIZ_LIGHT_IP = os.getenv("WIZ_LIGHT_IP")

# fixes issues with python 3.13
if sys.platform.startswith("win"):
    asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())


async def main():
    bulb = wizlight(WIZ_LIGHT_IP)
    await bulb.turn_on(PilotBuilder(
        state=True,
        brightness=255,
        colortemp=4200,
        scene=12
    ))
    # await bulb.turn_off()

asyncio.run(main())

# day light mode
# state = True,
# brightness = 255,
# colortemp = 4200,
# scene = 12

