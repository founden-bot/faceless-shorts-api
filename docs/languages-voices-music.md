# Languages, voices and music

## A short in another language

`language` sets the script, the narrator and the captions, whatever language the idea is written in. Write it in plain words: `Spanish`, `Brazilian Portuguese`, `Japanese`, `Arabic`. Without it, the short is told in the language you wrote in.

```python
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
```

Take `estimate_only` out to make them. Each language is a video of its own, with its own scenes.

## Voices

| `voice` | The narrator |
| --- | --- |
| `deep` | Deep, warm man |
| `announcer` | Classic announcer |
| `storyteller` | British storyteller |
| `neighbour` | Friendly man |
| `lively` | Lively young man |
| `clear` | Bright, warm woman |
| `sure` | Confident woman |
| `playful` | Playful young woman |
| `velvety` | Velvety British woman |

Leave `voice` out and one is chosen that suits the story.

## Music

| `music` | The sound |
| --- | --- |
| `none` | No music |
| `archive` | Piano and strings |
| `bright` | Happy pop |
| `forward` | Modern and sure |
| `horizon` | Big and wide |
| `kitchen` | Warm guitar |
| `lantern` | Gentle night music |
| `street` | Hard beat |
| `undertow` | Quiet tension |
| `velvet` | Slow and elegant |
| `winter` | Christmas |

Leave `music` out and one is chosen. `"captions": false` leaves the words off the picture.
