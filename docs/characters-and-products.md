# The same character or product in every video

Send up to 4 pictures in `images`: a character, a person, a product or a place that has to be recognised. Every scene it appears in is filmed from them, so a series keeps one face and a product keeps its shape.

```python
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
```

Take `estimate_only` out to make it. A picture is an https link, a `data:image/...` address, or the `url` that `POST /api/v1/files` returns for a file you upload. Use pictures you have the rights to, and only people who agreed.
