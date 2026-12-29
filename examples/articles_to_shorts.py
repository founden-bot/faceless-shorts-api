# What a short of each article would cost.
# Needs GENMAGIC_API_KEY in the environment and `pip install requests`.
import os, requests

BASE = "https://genmagic.co/api/v1"
HEADERS = {"Authorization": f"Bearer {os.environ['GENMAGIC_API_KEY']}"}
links = ["https://genmagic.co/blog/ai-shorts-api"]

for link in links:
    price = requests.post(f"{BASE}/shorts", headers=HEADERS, json={"idea": link, "duration": 20, "estimate_only": True}, timeout=120)
    price.raise_for_status()
    print(link, price.json()["estimated_cost_cents"], "cents")
