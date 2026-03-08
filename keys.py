import win32gui
import win32api
import win32con
import time
MINECRAFT_TITLE = "Minecraft* 1.21.11 - Multiplayer (3rd-party Server)"

VK_CODES = {
    'a': 0x41,
    's': 0x53,
    'd': 0x44,
    't': 0x54,
    'enter': 0x0D,
    '`': 0xC0,
    'escape': 0x1B
}

WM_KEYDOWN = 0x0100
WM_KEYUP = 0x0101

def get_minecraft_hwnd():
    hwnd = win32gui.FindWindow(None, MINECRAFT_TITLE)
    if not hwnd:
        print("Minecraft window not found!")
        return None
    return hwnd

def hold_key(key):
    hwnd = get_minecraft_hwnd()
    if hwnd:
        win32api.PostMessage(hwnd, WM_KEYDOWN, VK_CODES[key], 0)

def release_all():
    hwnd = get_minecraft_hwnd()
    if hwnd:
        for key in VK_CODES:
            win32gui.SendMessage(hwnd, WM_KEYUP, VK_CODES[key], 0)

def release_key(key):
    hwnd = get_minecraft_hwnd()
    if hwnd:
        win32gui.SendMessage(hwnd, WM_KEYUP, VK_CODES[key], 0)

def press_key(key):
    hwnd = get_minecraft_hwnd()
    if hwnd:
        win32api.PostMessage(hwnd, WM_KEYDOWN, VK_CODES[key], 0)
        time.sleep(0.05)
        win32gui.SendMessage(hwnd, WM_KEYUP, VK_CODES[key], 0)

def press_escape():
    hwnd = get_minecraft_hwnd()
    if hwnd:
        win32gui.SendMessage(hwnd, WM_KEYDOWN, VK_CODES['escape'], 0)
        time.sleep(0.1)
        win32gui.SendMessage(hwnd, WM_KEYUP, VK_CODES['escape'], 0)