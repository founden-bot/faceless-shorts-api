# A new short every day

One program, one line in your scheduler. It takes the next idea from a text file, makes the short, saves the MP4 and only then takes the idea off the list. The day's `Idempotency-Key` means a second run on the same day returns the same short instead of paying for another.

```python
import datetime, os, pathlib, time, requests

BASE = "https://genmagic.co/api/v1"
HEADERS = {"Authorization": f"Bearer {os.environ['GENMAGIC_API_KEY']}"}
ideas = pathlib.Path("ideas.txt")  # one idea a line

lines = [line for line in ideas.read_text(encoding="utf-8").splitlines() if line.strip()]
if not lines:
    raise SystemExit("ideas.txt is empty")

today = datetime.date.today().isoformat()
started = requests.post(f"{BASE}/shorts", headers={**HEADERS, "Idempotency-Key": f"daily-{today}"}, json={
    "idea": lines[0],
    "duration": 30,
    "max_cost_cents": 200,
}, timeout=60)
started.raise_for_status()
short = started.json()

while short["status"] not in ("completed", "failed", "waiting_for_credit"):
    time.sleep(15)
    short = requests.get(f"{BASE}/shorts/{short['id']}", headers=HEADERS, timeout=60).json()

if short["status"] != "completed":
    raise SystemExit(short.get("error") or short["status"])

video = requests.get(short["url"], timeout=300)
video.raise_for_status()
pathlib.Path(f"{today}.mp4").write_bytes(video.content)
ideas.write_text("\n".join(lines[1:]) + "\n", encoding="utf-8")
print(today, short["title"], short["cost_cents"], "cents")
```

Every morning at eight, with cron:

```
0 8 * * * cd /home/me/shorts && GENMAGIC_API_KEY=... python3 daily.py >> daily.log 2>&1
```

The API makes the video. Posting it to YouTube, TikTok or Instagram goes through their own APIs or a scheduler such as the ones n8n and Make have nodes for. Watch a video before you publish it, and mark it as made with AI where the platform asks for that.
