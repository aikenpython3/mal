#!/usr/bin/env python3
import evdev
import time

def find_ads7846_device():
    devices = [evdev.InputDevice(path) for path in evdev.list_devices()]
    for device in devices:
        if "ads7846" in device.name.lower():
            return device.path
    return None

def test_touch():
    device_path = find_ads7846_device()
    if device_path:
        print(f"Found ADS7846 device at {device_path}")
        device = evdev.InputDevice(device_path)
        print(f"Device: {device}")
        
        try:
            print("Testing touch input. Touch the screen and see if events are detected...")
            for event in device.read_loop():
                if event.type == evdev.ecodes.EV_ABS:
                    if event.code == evdev.ecodes.ABS_X:
                        print(f"X: {event.value}")
                    elif event.code == evdev.ecodes.ABS_Y:
                        print(f"Y: {event.value}")
                elif event.type == evdev.ecodes.EV_KEY:
                    if event.code == evdev.ecodes.BTN_TOUCH:
                        print(f"Touch: {event.value}")
        except Exception as e:
            print(f"Error: {e}")
    else:
        print("ADS7846 device not found")

if __name__ == "__main__":
    test_touch()