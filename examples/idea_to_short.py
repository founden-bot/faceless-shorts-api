# An idea in, a finished short out.
# Needs GENMAGIC_API_KEY in the environment and `pip install requests`.
import os, time, requests

BASE = "https://genmagic.co/api/v1"
HEADERS = {"Authorization": f"Bearer {os.environ['GENMAGIC_API_KEY']}"}

started = requests.post(f"{BASE}/shorts", headers=HEADERS, json={
    "idea": "Why octopuses have three hearts",
    "duration": 30,
}, timeout=60)
started.raise_for_status()
short = started.json()

while short["status"] not in ("completed", "failed", "waiting_for_credit"):
    time.sleep(15)
    short = requests.get(f"{BASE}/shorts/{short['id']}", headers=HEADERS, timeout=60).json()

print(short["status"], short.get("title"), short.get("url"))
