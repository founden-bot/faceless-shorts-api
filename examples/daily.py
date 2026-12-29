# One new short a day from a list of ideas (ideas.txt, one a line).
# Needs GENMAGIC_API_KEY in the environment and `pip install requests`.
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
