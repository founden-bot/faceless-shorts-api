# One idea in three languages, priced first.
# Needs GENMAGIC_API_KEY in the environment and `pip install requests`.
import os, requests

BASE = "https://genmagic.co/api/v1"
HEADERS = {"Authorization": f"Bearer {os.environ['GENMAGIC_API_KEY']}"}

for language in ("Spanish", "German", "Japanese"):
    r = requests.post(f"{BASE}/shorts", headers=HEADERS, json={
        "idea": "Why octopuses have three hearts",
        "language": language,
        "duration": 20,
        "estimate_only": True,
    }, timeout=60)
    r.raise_for_status()
    print(language, r.json()["estimated_cost_cents"], "cents")
