import time
from keys import hold_key, release_key, press_key, release_all
from coords import get_coords
from config import WARP_KEY

def wait_for_start():
    print("Waiting for starting position X~67, Z~237...")
    while True:
        x, y, z = get_coords()
        if x is None:
            time.sleep(0.1)
            continue
        if x >= 67 and z >= 236:
            print(f"Starting position confirmed! x={x} z={z}")
            break
        print(f"Not at start yet... x={x} z={z}")
        time.sleep(0.1)

def hold_until_z(key, target_z, direction):
    """Hold key until z reaches target. direction: 'neg' for decreasing, 'pos' for increasing"""
    print(f"Holding {key} until z {direction} {target_z}")
    hold_key(key)
    time.sleep(0.2)  # small delay to let movement start
    while True:
        x, y, z = get_coords()
        if x is None:
            release_key(key)
            return
        if direction == 'neg' and z <= target_z:
            break
        if direction == 'pos' and z >= target_z:
            break
        time.sleep(0.05)
    release_key(key)
    time.sleep(0.15)
    print(f"Released {key} at z={z}")

def hold_until_x(target_x):
    """Hold S until x reaches target"""
    print(f"Holding S until x <= {target_x}")
    hold_key('s')
    time.sleep(0.2)  # small delay to let movement start
    while True:
        x, y, z = get_coords()
        if x is None:
            release_key('s')
            return
        if x <= target_x:
            break
        time.sleep(0.05)
    release_key('s')
    time.sleep(0.15)
    print(f"Released S at x={x}")

def farm_loop():
    release_all()
    wait_for_start()

    while True:
        print("--- Layer 1 ---")
        hold_until_z('a', -237, 'neg')
        hold_until_x(61.5)
        hold_until_z('d', 238, 'pos')

        # Wait for fall to layer 2
        print("Waiting for fall to layer 2...")
        time.sleep(1.5)

        print("--- Layer 2 ---")
        hold_until_z('a', -237, 'neg')
        hold_until_x(55.5)
        hold_until_z('d', 238, 'pos')

        # Wait for fall to layer 3
        print("Waiting for fall to layer 3...")
        time.sleep(1.5)

        print("--- Layer 3 ---")
        hold_until_z('a', -237, 'neg')
        hold_until_x(49.5)
        hold_until_z('d', 238, 'pos')

        # Warp back
        print("Warping back...")
        press_key(WARP_KEY)
        time.sleep(3)

        # Wait for start position
        wait_for_start()