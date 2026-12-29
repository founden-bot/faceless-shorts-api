# Your own script, read word for word.
# Needs GENMAGIC_API_KEY in the environment and `pip install requests`.
import os, time, requests

BASE = "https://genmagic.co/api/v1"
HEADERS = {"Authorization": f"Bearer {os.environ['GENMAGIC_API_KEY']}"}
SCRIPT = """Your phone is not listening to you.
It does not need to.
It already knows where you slept last night."""

started = requests.post(f"{BASE}/shorts", headers=HEADERS, json={
    "script": SCRIPT,
    "voice": "deep",
    "music": "undertow",
    "aspect_ratio": "9:16",
}, timeout=60)
started.raise_for_status()
short = started.json()

while short["status"] not in ("completed", "failed", "waiting_for_credit"):
    time.sleep(15)
    short = requests.get(f"{BASE}/shorts/{short['id']}", headers=HEADERS, timeout=60).json()

print(short["status"], short.get("url"))
