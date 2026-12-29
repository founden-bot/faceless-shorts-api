# Finished shorts without code: n8n, Make and AI assistants

## n8n

Add the GenMagic node (`n8n-nodes-genmagic`, version 0.5.0 or newer) and choose **Video > Make a Finished Short**. Put the idea or the script in, leave **Wait for Completion** on, and the next node gets the address of the finished MP4. A Schedule Trigger in front of it and a YouTube node behind it make a daily channel. Ready workflows to import: https://genmagic.co/n8n?utm_source=github&utm_medium=docs&utm_campaign=faceless-shorts-api

## Make

The GenMagic app for Make: https://genmagic.co/make?utm_source=github&utm_medium=docs&utm_campaign=faceless-shorts-api. Any scenario can also call the API with Make's HTTP module: POST to `https://genmagic.co/api/v1/shorts` with the header `Authorization: Bearer <key>`, then read `status_url` until it says `completed`.

## Claude, Cursor and other assistants (MCP)

Connect the MCP server at `https://genmagic.co/api/mcp` and ask in plain words: "Make a 30 second short about why octopuses have three hearts, in Spanish." The `create_short` tool gives the price first (`estimate_only`), so the assistant can tell you before it starts.

For Claude Code:

```bash
claude mcp add --transport http genmagic https://genmagic.co/api/mcp --header "Authorization: Bearer $GENMAGIC_API_KEY"
```
