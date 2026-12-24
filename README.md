# DevFest Sri Lanka 2026 Codelabs

My work from the GDG DevFest Sri Lanka 2026 Codelabs day (19 December 2026, IIT Sri Lanka, AI & Gemini track). Two hands-on codelabs on building AI agents with Gemini.

| Folder | Codelab | What it covers |
|---|---|---|
| [00-setup](00-setup) | Setup | Gemini API key check with the `google-genai` SDK |
| [01-multi-agent-kochchi-desk](01-multi-agent-kochchi-desk) | Discover the true harness of multi-agent systems | A multi-agent train helpdesk with LangGraph and Gemini: tool calling, a supervisor with specialist agents, long-term memory and human approval. Includes my own full run of the notebook, traced in Langfuse |
| [02-webmcp-voice](02-webmcp-voice) | Machan, Book Me a Seat: Agent-ready websites with WebMCP and Voice | Making a website usable by AI agents with WebMCP tools, plus a Gemini Live voice assistant on the same tools. Includes my run with screenshots |
| [03-ucp-shop](03-ucp-shop) | UCP demo from Codelab 2 | A shop and a shopping agent talking over the Universal Commerce Protocol, with discounts, a failed payment and human approval. Includes my run |

## Skills used

- LLM agents with tool calling (Gemini 3.8 Flash)
- Multi-agent orchestration with LangGraph (supervisor and specialists, shared state, streaming)
- Agent memory: SQLite checkpoints and vector search over Gemini embeddings
- Human-in-the-loop approval with `interrupt()`
- WebMCP (declarative form tools and `registerTool()`), Gemini Live voice, prompt-injection defences
- Agent commerce with UCP (checkout states, escalation)
- Tracing agent runs with Langfuse

## Running

Each folder has a README, and folders 01 and 02 also have my session notes (`NOTES.md`). Copy `.env.example` to `.env` and add your own Gemini API key. Keys are never committed.

## Credits

- Codelab 1 by Isuru Alagiyawanna (Zuu Crew AI): [multi-agent-harness-workshop](https://github.com/machinelearningzuu/multi-agent-harness-workshop)
- Codelab 2 by Suresh Michael Peiris (Articom): [webmcp-demo-codelab](https://github.com/tsuresh/webmcp-demo-codelab) and [ucp-demo-codelab](https://github.com/tsuresh/ucp-demo-codelab)
- Event by GDG Sri Lanka

The codelab material belongs to the speakers. This repo holds my setup test, my own runs of the codelabs with screenshots, and my session notes, and links to the original repos for the full code.

## License

My own files are under the [MIT License](LICENSE). The codelab material belongs to the speakers and follows the terms of their repos.
