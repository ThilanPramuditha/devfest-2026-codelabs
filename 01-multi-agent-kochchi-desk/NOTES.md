# Session notes: Discover the true harness of multi-agent systems

My notes from Isuru Alagiyawanna's session at DevFest Sri Lanka 2026 Codelabs (19 Dec 2026).

## Model, agent and harness

- A model is not an agent, and several agents are not a system.
- The harness is everything around the model that makes the system reliable: memory, guardrails, context, tools and observability, held together by an orchestrator.
- Don't benchmark on only one model. If the model is later swapped for a cheaper one to cut cost, an untested system can break.

## Multi-agent design

- A supervisor reads the request and hands it to a specialist (Bookings or Timetable in Kochchi Desk).
- Each specialist only gets its own tools, so no single agent holds too much power.
- The model only asks for a tool. The harness code decides what actually runs.

## Memory

- Working memory is the conversation in the graph state.
- Long-term memory has three kinds: episodic (past conversations), semantic (facts) and procedural (how the desk does things).
- Don't pull memory for every message. A simple "hi" doesn't need it, and every lookup costs tokens.

## Guardrails and human in the loop

- An agent should only answer within its job, for example a booking agent only talks about bookings.
- Role-based access: users only see the data their role allows.
- Anything that moves money or affects people, like a refund or a cancellation, waits for a human to approve it (`interrupt()` in LangGraph).

## Observability and evaluation

- Trace every model call and tool call, so you can see prompts, tokens, cost and latency.
- Run evaluations on the traces before changing models or prompts.
- Keep prompts in a prompt manager (Langfuse in this codelab) instead of hard-coding them.
