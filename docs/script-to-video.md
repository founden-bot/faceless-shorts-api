# Script to video: your own words, read word for word

Send `script` when the text is finished. The narrator reads it exactly as written, the scenes are filmed to match, and the captions follow the voice. The video lasts as long as the text takes to read, up to 100 seconds (about 250 words), so `duration` is not needed.

## Turn a script into a narrated video

```python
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
```

## `script`, `idea` or `prompt`

Send exactly one of the three.

| Field | Use it for | Length |
| --- | --- | --- |
| `script` | Finished text, read as it stands | As long as it takes to read |
| `idea` | A subject, notes or the link of an article: a new script is written | `duration` seconds, 10 to 90 |
| `prompt` | Text from people whose input you do not know: the API decides whether it is an idea or a script | Follows from what it is |

With `script` and a `language`, your text is translated first and then read.
