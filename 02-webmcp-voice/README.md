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

## My run

I ran the demo on my laptop (Node, `npm run dev`) in Chrome with WebMCP testing turned on, in offline Practice mode. All 60 tests passed ([npm-test-output.txt](npm-test-output.txt)). Screenshots are in [screenshots](screenshots):

| Screenshot | What it shows |
|---|---|
| [02-legacy](screenshots/02-legacy.jpg) | Legacy mode: Chrome reports 0 tools, so an agent has to guess from pixels |
| [03-declarative](screenshots/03-declarative.jpg) | Declarative mode: the HTML form becomes one tool, `book_table` |
| [04-full](screenshots/04-full.jpg) | Full mode: 4 tools (`find_seats`, `hold_seat`, `confirm_booking`, `book_table`) |
| [05-injection-attack](screenshots/05-injection-attack.jpg) | A seat note tells the agent to book a VIP table for 10. The confirm step stops it and warns that the request didn't come from me |
| [06-injection-blocked](screenshots/06-injection-blocked.jpg) | With `untrustedContentHint` on, the note is treated as untrusted and the agent only holds the two seats I asked for |

## My notes

See [NOTES.md](NOTES.md) for what I took from the session.
