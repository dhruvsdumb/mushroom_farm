import win32gui

def find_minecraft():
    def callback(hwnd, titles):
        titles.append(win32gui.GetWindowText(hwnd))
    titles = []
    win32gui.EnumWindows(callback, titles)
    print([t for t in titles if 'Minecraft' in t])

find_minecraft()