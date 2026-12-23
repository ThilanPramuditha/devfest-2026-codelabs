# Session notes: Agent-ready websites with WebMCP and Voice

My notes from Suresh Michael Peiris's session at DevFest Sri Lanka 2026 Codelabs (19 Dec 2026).

## Tool calling and MCP

- Tool calling is how an agent acts: the model picks a function and its inputs, and the app runs it.
- MCP is a standard way for apps to offer tools to agents, with an MCP client inside the agent's app.

## WebMCP

- WebMCP lets a website offer its own tools to browser agents, so the agent doesn't have to guess by clicking around the page.
- **Declarative:** add tool attributes (tool name, description, parameters) to an existing HTML form, for example a `book_table` form.
- **Imperative:** register JavaScript tools with `document.modelContext.registerTool()`, for example `find_seats`, `hold_seat` and `confirm_booking`.
- A hold step between finding and confirming seats keeps a booking safe.
- WebMCP is still in a Chrome origin trial, so code should be pinned to a Chrome version.
- It works as a client-side layer, so even an old site can be made agent-ready without changing its backend.

## Safety

- Prompt injection: text on a page (like a seat note) can try to trick an agent. Mark such content as untrusted.
- Important actions like confirming a booking always need a confirm step that can't be skipped.
- Check every input again on the server.
- Evaluate which tools agents pick, and how many tokens they use, before deploying.

## Voice

- The same tools can serve a voice agent, using the Gemini Live API (streaming audio, function calling, barge-in).
- Other options mentioned: Pipecat, LiveKit and the browser's Web Speech API.

## Agent checkout (UCP)

- The Universal Commerce Protocol lets a shopping agent and a shop talk without custom code for each pair.
- Payment is handled by the store itself, not by the chatbot.

## Agent-ready checklist from the talk

1. Fix buttons, labels and headings.
2. Add schema.org JSON-LD.
3. Publish llms.txt and Markdown pages.
4. Add a tool name to the main form.
5. Register one JavaScript tool.
