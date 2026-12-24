# Codelab 1: Kochchi Desk, a multi-agent helpdesk

Following the codelab *Discover the true harness of multi-agent systems* by Isuru Alagiyawanna. Original notebook: [kochchi_desk_workshop.ipynb](https://github.com/machinelearningzuu/multi-agent-harness-workshop/blob/main/notebooks/kochchi_desk_workshop.ipynb).

Kochchi Desk is a helpdesk for a made-up Sri Lankan train booking service, wired by hand in LangGraph with Gemini.

## What it builds

| Part | What it adds |
|---|---|
| 1 | One agent, one tool and the agent loop: the model asks for a tool, the code runs it and hands back the result |
| 2 | A supervisor that hands off to two specialists, Bookings and Timetable, each with only its own tools |
| 3 | Long-term memory in SQLite (episodic, semantic and procedural, with vector search over Gemini embeddings) and a human approval step before any refund |

## AI and ML used

- Gemini 3.8 Flash through `langchain-google-genai`, with fallback models
- Tool calling and a hand-written agent loop in LangGraph
- Multi-agent routing with `Command(goto=...)`
- Gemini embeddings and `sqlite-vec` for memory search
- Human-in-the-loop with `interrupt()`

## Run it

In Colab: open the original notebook, save a copy in Drive, add a Colab secret named `GOOGLE_API_KEY`, then run the cells from top to bottom. Locally: follow the original repo's `LOCAL_SETUP.md` and put the key in `.env`.

## My run

[kochchi_desk_my_run.ipynb](kochchi_desk_my_run.ipynb) is my own run of the codelab notebook in Colab on 23 Dec 2026, with my Gemini API key kept in Colab Secrets. It shows all three parts working end to end:

- Part 1: the single agent looks up a booking with a tool
- Part 2: the supervisor hands questions to the Bookings and Timetable specialists
- Part 3: memory across turns, fact and procedure recall by meaning, and a refund that waits for approval (one approved, one rejected)

## Tracing with Langfuse

I ran the notebook again with Langfuse keys in Colab Secrets (keys are not in the notebook), so every agent run was traced:

- [langfuse-traces](screenshots/langfuse-traces.jpg): the 12 LangGraph traces from my run, one for each question to the desk
- [langfuse-trace-approval](screenshots/langfuse-trace-approval.jpg): the approved refund, showing `human_approval`, `lookup_booking`, `cancel_booking` and the Gemini calls (two failed and the fallback model answered), with time, cost and tokens

## My notes

See [NOTES.md](NOTES.md) for what I took from the session.
