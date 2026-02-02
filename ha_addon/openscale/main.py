import time
import random
import sys

def main():
    print("openScale HA Add-on started (MOCK MODE)")
    print("Scanning for Bluetooth scales (MOCK)...", flush=True)
    time.sleep(2)
    print("Found Beurer BF710 (MOCK)", flush=True)

    try:
        while True:
            weight = random.uniform(70.0, 80.0)
            print(f"Mock Scale Reading: {weight:.2f} kg", flush=True)
            time.sleep(10)
    except KeyboardInterrupt:
        print("Stopping openScale HA Add-on...")

if __name__ == "__main__":
    main()
