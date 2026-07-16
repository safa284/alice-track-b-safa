import requests

BACKEND_URL = "http://127.0.0.1:8000"


def check_health():
    try:
        r = requests.get(f"{BACKEND_URL}/health", timeout=3)
        return r.status_code == 200
    except requests.exceptions.RequestException:
        return False


def predict(engine_id: int, cycle: int, features: dict):
    try:
        r = requests.post(f"{BACKEND_URL}/predict",
                           json={"engine_id": engine_id, "cycle": cycle, "features": features},
                           timeout=5)
        if r.status_code == 200:
            return True, r.json()
        return False, r.text
    except requests.exceptions.RequestException as e:
        return False, str(e)
    
def explain(n: int = 10):
    try:
        r = requests.get(f"{BACKEND_URL}/explain", params={"n": n}, timeout=5)
        if r.status_code == 200:
            return True, r.json()
        return False, r.text
    except requests.exceptions.RequestException as e:
        return False, str(e)