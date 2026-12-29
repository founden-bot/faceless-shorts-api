# Prices, limits and webhooks

## Ask the price first

`"estimate_only": true` answers with the price in cents, the length and the number of scenes, and starts nothing.

```bash
curl -s https://genmagic.co/api/v1/shorts \
  -H "Authorization: Bearer $GENMAGIC_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"idea": "Why octopuses have three hearts", "duration": 30, "estimate_only": true}'
```

You pay for the filmed scenes at the price of a clip on that model. The script, the narrator, the captions, the music and the cutting are included. A scene that fails is free. Current prices per length and model: https://genmagic.co/shorts-api?utm_source=github&utm_medium=docs&utm_campaign=faceless-shorts-api

- `"max_cost_cents": 200` is a ceiling: a short that would cost more is not filmed, ends as `failed` with `price_above_max`, and costs nothing.
- `"resolution": "480p"` costs less and suits a first try. The finished file has the same size and equally sharp captions.
- `"video_model"` names the model that films. Leave it out for the usual one.

## What `status` says

| `status` | Meaning |
| --- | --- |
| `processing` | On its way. `stage` is `writing`, `filming` or `cutting`; `scenes` counts how many are ready |
| `completed` | `url`, `duration`, `title`, `script` and `cost_cents` are there |
| `waiting_for_credit` | The balance ran out. It goes on by itself after a top-up, for up to a day: do not send it again |
| `failed` | `error.code` and `error.message` say why. Scenes that were filmed stay in your account |

It is made on the server and goes on when nobody asks.

## A message instead of asking

Send `webhook_url` and your server gets one signed POST with the type `video.completed` or `video.failed`. The secret it is signed with comes from `GET /api/v1/webhooks`. How to check the signature: https://github.com/founden-bot/ai-video-generation-api/blob/main/docs/webhooks.md

## For an app with customers of its own

Send your own id for the customer in `customer`, and `GET /api/v1/customers` says what each of them cost. `customer_price_cents` is what you charge them, so the same answer shows what is left over.
