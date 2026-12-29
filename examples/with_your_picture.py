# A short with your own product or character in it.
# Needs GENMAGIC_API_KEY in the environment and `pip install requests`.
import os, requests

BASE = "https://genmagic.co/api/v1"
HEADERS = {"Authorization": f"Bearer {os.environ['GENMAGIC_API_KEY']}"}

r = requests.post(f"{BASE}/shorts", headers=HEADERS, json={
    "idea": "A morning with this mug: coffee, rain on the window, five quiet minutes",
    "images": ["https://genmagic.co/examples/product-video/mug-photo.jpg"],
    "duration": 15,
    "estimate_only": True,
}, timeout=60)
r.raise_for_status()
print(r.json())
