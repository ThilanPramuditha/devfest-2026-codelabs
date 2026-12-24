# Codelab 2 extra: Kade, a shop AI agents can buy from (UCP)

Following the UCP demo from Suresh Michael Peiris's session. Original code: [ucp-demo-codelab](https://github.com/tsuresh/ucp-demo-codelab).

Two small apps talk only over HTTP using the Universal Commerce Protocol: **Kade**, a shop with a UCP API, and **Machan**, a shopping agent that shows every UCP message.

## What it covers

- A checkout that moves from `incomplete` to `ready_for_complete`, with `messages` telling the agent what is missing
- Discount codes and a failed payment that the same checkout recovers from
- An error that points at the exact field, so the agent can fix the order itself
- Orders above LKR 50,000 return `requires_escalation`, so a person finishes them on the store site
- The agent has no tool for paying or sharing personal details

## Run it

Needs Node 22+.

```bash
npm install
npm run dev
```

Open http://localhost:4000. A Gemini key is optional (Fixed rules mode works offline).

## My run

I ran the demo on my laptop with Fixed rules (no Gemini calls), using the demo's made-up buyer and test cards. Screenshots are in [screenshots](screenshots):

| Screenshot | What it shows |
|---|---|
| [01-ready-for-complete](screenshots/01-ready-for-complete.jpg) | Buying a bowl: the checkout goes from `incomplete` to `ready_for_complete` once the details and delivery are set |
| [02-payment-failed](screenshots/02-payment-failed.jpg) | `DEVFEST10` takes 10% off, then the always-declined test card returns `payment_failed` and the same checkout stays open for another card |
| [03-cashews-stock](screenshots/03-cashews-stock.jpg) | Asking for 5 jars of cashews: the store says only 3 are left, and the agent offers to change the quantity |
| [04-escalation](screenshots/04-escalation.jpg) | A LKR 58,450 lamp order returns `requires_escalation`, so the last step has to be done by a person on the store site |
