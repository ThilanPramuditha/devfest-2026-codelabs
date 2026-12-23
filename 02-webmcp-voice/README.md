# Codelab 2: Agent-ready websites with WebMCP and Voice

Following the codelab *Machan, Book Me a Seat* by Suresh Michael Peiris. Original code: [webmcp-demo-codelab](https://github.com/tsuresh/webmcp-demo-codelab). Related demo: [ucp-demo-codelab](https://github.com/tsuresh/ucp-demo-codelab).

A small seat and dinner booking site that AI agents can use, through WebMCP tools in the browser and a Gemini Live voice assistant that calls the same tools.

## What it covers

- **Declarative WebMCP:** an HTML form becomes an agent tool through a few attributes
- **Imperative WebMCP:** JavaScript tools registered with `document.modelContext.registerTool()`
- **One tool layer:** the same functions serve a browser agent, a voice agent and a person
- **Voice:** Gemini Live with streaming audio, function calling and barge-in, with the API key kept on the server
- **Safety:** prompt-injection defences, a confirm step that can't be skipped and server-side checks

## Run it

Needs Node 20+ and Chrome with WebMCP turned on (`chrome://flags/#enable-webmcp-testing`).

```bash
npm install
npm run dev
```

Without a key it runs in offline Practice mode. For real voice, copy `.env.example` to `.env` and set `GEMINI_API_KEY`.

## My notes

See [NOTES.md](NOTES.md) for what I took from the session.
