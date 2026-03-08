import time
import requests
import keyboard

log_lines = []

def log_coords():
    print("Logging coords and keypresses... press Ctrl+C to stop")
    
    # Log keypresses
    for key in ['a', 's', 'd']:
        keyboard.on_press_key(key, lambda e: log_lines.append(f"PRESSED: {e.name}"))
        keyboard.on_release_key(key, lambda e: log_lines.append(f"RELEASED: {e.name}"))

    with open("farm_log.txt", "w") as f:
        while True:
            try:
                s = requests.get("http://localhost:25565/api/coords", timeout=1)
                data = s.json()
                x = round(data['x'], 2)
                y = round(data['y'], 2)
                z = round(data['z'], 2)
                
                # Write any pending keypresses first
                while log_lines:
                    line = log_lines.pop(0)
                    print(line)
                    f.write(line + "\n")
                
                # Write coords
                log = f"x={x} y={y} z={z}"
                print(log)
                f.write(log + "\n")
                f.flush()
            except:
                print("API error, retrying...")
            time.sleep(0.1)

log_coords()