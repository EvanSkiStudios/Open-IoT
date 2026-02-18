import os
import socket
import json

from dotenv import load_dotenv

load_dotenv()
BULB_IP = os.getenv("WIZ_LIGHT_IP")
PORT = 38899


def get_wiz_state(timeout=2):
    """
    Query the current state and full info of a WiZ bulb.

    Returns:
        dict: Full pilot info from the bulb, or None if no response
    """
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.settimeout(timeout)

    message = {"method": "getPilot"}
    sock.sendto(json.dumps(message).encode(), (BULB_IP, PORT))

    try:
        data, _ = sock.recvfrom(2048)  # bigger buffer to get full JSON
        result = json.loads(data.decode()).get("result", {})
        return result
    except socket.timeout:
        return None
    finally:
        sock.close()


def get_bulb_status():
    """
    Prints a full breakdown of the bulb's current state and settings.
    """
    pilot = get_wiz_state()

    if not pilot:
        print("No response from bulb")
        return

    # Basic power info
    state = pilot.get("state")
    brightness = pilot.get("dimming")
    print(f"Power: {'ON' if state else 'OFF'}")
    print(f"Brightness: {brightness} / 255")

    # Color info
    r = pilot.get("r")
    g = pilot.get("g")
    b = pilot.get("b")
    print(f"Color (RGB): {r}, {g}, {b}")

    # Additional info WiZ provides
    print(f"Color Temperature: {pilot.get('temp')}")      # in Kelvin
    print(f"Scene: {pilot.get('scene')}")                # e.g., reading, night
    print(f"Effect: {pilot.get('effect')}")             # e.g., fade, none
    print(f"Speed: {pilot.get('speed')}")               # effect speed
    print(f"Fade: {pilot.get('fade')}")                 # fade enabled
    print(f"Program: {pilot.get('program')}")           # program mode if any
    print(f"State Last Change: {pilot.get('stateLastChange')}")  # timestamp
    print(f"Firmware version: {pilot.get('fw')}")       # firmware
    print(f"MAC address: {pilot.get('mac')}")           # MAC

    # Any additional fields
    extra_fields = set(pilot.keys()) - {"state", "dimming", "r", "g", "b",
                                        "temp", "scene", "effect", "speed",
                                        "fade", "program", "stateLastChange",
                                        "fw", "mac"}
    if extra_fields:
        print("Other parameters:")
        for key in extra_fields:
            print(f"  {key}: {pilot.get(key)}")


def send_command(params):
    message = {
        "method": "setPilot",
        "params": params
    }
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.settimeout(2)
    sock.sendto(json.dumps(message).encode(), (BULB_IP, PORT))
    sock.close()


get_bulb_status()

# Turn on full brightness
# send_command({"state": True, "dimming": 255})

# Turn off
# send_command({"state": False})

# Set color (red)
# send_command({"state": True, "r": 255, "g": 255, "b": 255, "dimming": 255})

# day light mode
send_command({
    "state": True,
    'temp': 4200,
    "scene": 12
})
