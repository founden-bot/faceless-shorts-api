# Faceless shorts API

Send an idea, a script or the link of a blog post. Get back one finished vertical video of 10 to 90 seconds: script, narrator, filmed scenes, captions and music, cut together in one MP4 for YouTube Shorts, TikTok and Reels. It runs on [GenMagic's Shorts API](https://genmagic.co/shorts-api?utm_source=github&utm_medium=docs&utm_campaign=faceless-shorts-api): you pay per video from a prepaid balance, without a subscription, and a scene that fails costs nothing.

## Idea to a finished short in Python

Set `GENMAGIC_API_KEY` first ([get a key](https://genmagic.co/get-api-key?utm_source=github&utm_medium=docs&utm_campaign=faceless-shorts-api), a new account starts with a little free credit). A short takes one to three minutes as a rule, so you start it and ask for it until it is ready.

```python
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
```

## The same in JavaScript

```js
const BASE = "https://genmagic.co/api/v1";
const headers = { Authorization: `Bearer ${process.env.GENMAGIC_API_KEY}`, "Content-Type": "application/json" };

let short = await (await fetch(`${BASE}/shorts`, {
  method: "POST",
  headers,
  body: JSON.stringify({ idea: "Why octopuses have three hearts", duration: 30 }),
})).json();
if (short.error) throw new Error(short.error.message);

while (!["completed", "failed", "waiting_for_credit"].includes(short.status)) {
  await new Promise((done) => setTimeout(done, 15_000));
  short = await (await fetch(`${BASE}/shorts/${short.id}`, { headers })).json();
}
console.log(short.status, short.title, short.url);
```

## Run from Claude, Grok, Cursor, LM Studio, TypingMind, or Make

Prefer to generate shorts straight from an AI assistant or automation builder instead of writing a polling loop?

- **Focused Shorts MCP server (Official MCP Registry `co.genmagic/shorts`):** `https://genmagic.co/api/mcp/shorts` (OAuth 2.1 or `Authorization: Bearer gm_live_...`, same pay-per-video balance).
- **1-click Claude Web & Desktop:** [Add GenMagic Shorts to Claude](https://claude.ai/customize/connectors?modal=add-custom-connector&connectorName=GenMagic%20Shorts&connectorUrl=https%3A%2F%2Fgenmagic.co%2Fapi%2Fmcp%2Fshorts).
- **LM Studio, Cursor / Grok Build, VS Code & TypingMind:** 1-click install links and direct HTTP plugins at [genmagic.co/mcp](https://genmagic.co/mcp?utm_source=github&utm_medium=docs&utm_campaign=faceless-shorts-api) and [genmagic.co/typingmind](https://genmagic.co/typingmind?utm_source=github&utm_medium=docs&utm_campaign=faceless-shorts-api).
- **Make commercial blueprints & n8n:** ready-to-import scenarios at [genmagic.co/make](https://genmagic.co/make?utm_source=github&utm_medium=docs&utm_campaign=faceless-shorts-api).

## Guides

| You want | Read |
| --- | --- |
| Your own words read aloud, word for word | [Script to video](docs/script-to-video.md) |
| A video of every new blog post | [Blog post and RSS feed to video](docs/blog-and-rss-to-video.md) |
| Another language, another narrator, other music | [Languages, voices and music](docs/languages-voices-music.md) |
| The same character or product in every video | [Your own pictures](docs/characters-and-products.md) |
| One new short every day | [A short every day](docs/daily-shorts.md) |
| The price first, a ceiling, and a message when it is ready | [Prices, limits and webhooks](docs/prices-limits-webhooks.md) |
| No code | [n8n, Make and AI assistants](docs/no-code-and-agents.md) |

The programs are also in [examples](examples), each on its own. All of them were run against the live API before they were published. Single clips instead of whole videos: [ai-video-generation-api](https://github.com/founden-bot/ai-video-generation-api).

## New in MCP v1.2.4 (Claude, Cursor, Gemini CLI & Google ADK)

Run commercial shorts, ad variations, video series, and HeyGen avatar batches directly from your AI assistant with zero local server:

- **Claude Desktop / Claude Code / Cursor (1-click OAuth 2.1 MCP):** `https://genmagic.co/api/mcp/connect` ([Connect in Claude](https://genmagic.co/claude?utm_source=github&utm_medium=readme&utm_campaign=faceless-shorts-v124)) with `create_ad_variations`, `create_product_pack`, `create_video_series`, and `create_avatar_batch`.
- **Focused Shorts & Avatars MCP Servers:** `/api/mcp/shorts` (13 tools) and `/api/mcp/avatars` (17 tools, [docs](https://genmagic.co/ai-avatar-mcp?utm_source=github&utm_medium=readme&utm_campaign=faceless-shorts-v124)).
- **Google Gemini CLI & Google ADK:** `pip install google-adk-genmagic` ([Gemini setup](https://genmagic.co/gemini?utm_source=github&utm_medium=readme&utm_campaign=faceless-shorts-v124)).

## Q1 Production Video API, Volume Credits & Non-ChatGPT IDE MCP (Dec 31, 2026)

- **Production Video API (Omni, Extend & Spend-Capped Batches):** Live per-second pricing and copy-ready TypeScript/curl for audio-guided video (`POST /api/v1/videos/omni`), native Prepend/Continue clip extension (`POST /api/v1/videos/extend`), `estimate_only`, `max_total_cents`, `Idempotency-Key`, and signed webhooks: [Production Video API](https://genmagic.co/production-video-api?utm_source=github&utm_medium=readme&utm_campaign=q1-production-2027).
- **Volume AI Credits ($50 to $1,000) & Q1 Budgets:** Pre-fund $50 to $1,000 in one Stripe checkout (valid 12 months, automatic rate-limit tier unlocks up to 1,000 req/min, up to 25 free team seats, instant VAT/tax-ID invoices, optional Auto Top-Up): [Volume AI Credits & Q1 Calculator](https://genmagic.co/volume-credits?utm_source=github&utm_medium=readme&utm_campaign=q1-production-2027).
- **Non-ChatGPT Coding Agents (Streamable HTTP MCP):** Drop-in configs for [Cline & Roo Code](https://genmagic.co/cline?utm_source=github&utm_medium=readme&utm_campaign=q1-production-2027), [Windsurf Cascade](https://genmagic.co/windsurf?utm_source=github&utm_medium=readme&utm_campaign=q1-production-2027), and [Claude Code](https://genmagic.co/claude-code?utm_source=github&utm_medium=readme&utm_campaign=q1-production-2027).

### Drop-In API Migration & Official SDK Guides

- **Migrating from fal.ai, Replicate, Runway, OpenAI, Kie.ai, or HeyGen:** [Interactive Before/After API Migration Hub](https://genmagic.co/migrate?utm_source=github&utm_medium=readme&utm_campaign=api_migration_2027) and runnable starter repo [founden-bot/genmagic-api-migration-kit](https://github.com/founden-bot/genmagic-api-migration-kit).
- **TypeScript / Next.js & Python SDKs:** [Vercel AI SDK Provider (genmagic-ai-provider@0.3.1)](https://genmagic.co/vercel-ai-sdk?utm_source=github&utm_medium=readme&utm_campaign=api_migration_2027) and [Python SDK (genmagic==0.9.1) + 8 PyPI Agent Frameworks](https://genmagic.co/python-sdk?utm_source=github&utm_medium=readme&utm_campaign=api_migration_2027).
