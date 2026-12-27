import random
import time
import string
import pyautogui

# Moving the mouse to the top-left corner of the screen aborts the script
pyautogui.FAILSAFE = True

SINGLE_KEYS = list(string.ascii_lowercase + string.digits)+["shift", "ctrl", "alt", "up", "down", "left", "right"]

KEY_COMBOS = [
    # ["ctrl", "shift"],
    # ["alt", "shift"],
    # ["ctrl", "alt"],
    # ["shift", "up"],
    # ["shift", "down"],
    ["alt", "tab"]
]

def press_random_input():
    if random.random() < 0.7:
        key = random.choice(SINGLE_KEYS)
        pyautogui.press(key)
        print(f"Pressed single key: {key}")
    else:
        combo = random.choice(KEY_COMBOS)
        pyautogui.hotkey(*combo)
        print(f"Pressed combo: {' + '.join(combo)}")

def main():
    print("Starting in 5 seconds... Move mouse to top-left corner or press Ctrl+C to stop.")
    time.sleep(5)

    try:
        while True:
            press_random_input()
            delay = random.uniform(1, 7)
            print(f"Waiting {delay:.2f} seconds...")
            time.sleep(delay)
    except KeyboardInterrupt:
        print("\nStopped by user.")

if __name__ == "__main__":
    main()