import requests

def parser():
    try:
        s = requests.get("http://localhost:25565/api/coords", timeout=1)
        temp_dict = s.json()
        return float(temp_dict['x']), float(temp_dict['y']), float(temp_dict['z'])
    except requests.exceptions.RequestException:
        return None, None, None