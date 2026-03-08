from parser import parser
import time
import threading
coords= {'x' : 0, 'y' : 0, 'z' : 0}
lock= threading.Lock()

def poll_coords():
    global coords
    while True:
        x, y, z = parser()
        if x is not None:
            with lock:
                coords = {'x': x, 'y': y, 'z': z}
        time.sleep(0.1)
    

thread = threading.Thread(target=poll_coords)
thread.daemon = True
thread.start()

def get_coords():
    with lock:
        return coords['x'], coords['y'], coords['z']
    

