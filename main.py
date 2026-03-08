import keyboard
import threading
import time
from keys import release_all
from farmer import farm_loop

running = False
farm_thread = None

def start_farming():
    global running, farm_thread
    print("Starting in 3 seconds... click on Minecraft!")
    time.sleep(3)
    running = True
    print("Farm started!")
    farm_thread = threading.Thread(target=farm_loop)
    farm_thread.daemon = True
    farm_thread.start()

def stop_farming():
    global running
    running = False
    release_all()
    print("Farm stopped!")

keyboard.add_hotkey('f5', start_farming)
keyboard.add_hotkey('f6', stop_farming)

print("Press F5 to start farming, F6 to stop!")
keyboard.wait()