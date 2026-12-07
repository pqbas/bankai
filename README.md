<h1 align="center">Bankai</h1>

<p align="center">Bank assistant powered by AI for card support. Customers check their cards, block them and report unknown charges from a chat, while every action stays under the bank's control.</p>

<p align="center">
  <img src="demo.gif" alt="Bankai demo" width="100%">
</p>

## Features

- **Card support in Spanish and Portuguese:** Shows the customer's cards and
  transactions, blocks a card and handles unrecognized charges.
- **Policy outside the model:** Each use case is plain code that runs top to
  bottom. The LLM only labels the message and writes the reply from facts.
- **The model never sees bank data:** Cards and transactions go straight to
  the screen, and the model only gets facts such as "the card was blocked".
- **Agent-driven UI:** When the graph pauses, it tells the front which
  component to show, and only the customer's click resumes it. A "yes" typed
  in the chat never blocks a card.
- **Human handoff with context:** The advisor's case keeps the card, the
  transactions and the customer's words, and it is urgent if the card is
  still active.

## Development

The project has two components that run independently.

**Agent** is a LangGraph graph served with FastAPI at `POST /chat` and
`POST /resume`. Memory lives in `InMemorySaver`, so it is lost when the server
restarts.

```bash
ant auth login                                     # or ANTHROPIC_API_KEY in .env
uv run uvicorn server:app --app-dir src --reload   # → :8000
```

**Front** is a React chat built with Vite. It proxies `/chat` and `/resume` to
the agent.

```bash
cd web && npm install && npm run dev               # → :5173
```

To try the full flow, pick *Cargo no reconocido*, choose a card and press the
block button.

## API

The customer travels in the `X-Customer-Id` header, which stands in for the
session. Each conversation has a `thread_id` chosen by the front.

```bash
curl -X POST localhost:8000/chat -H "X-Customer-Id: c-001" -H "Content-Type: application/json" \
  -d '{"thread_id": "t1", "message": "No reconozco un cargo"}'

curl -X POST localhost:8000/resume -H "X-Customer-Id: c-001" -H "Content-Type: application/json" \
  -d '{"thread_id": "t1", "choice": "4821"}'
```

If the graph pauses, the response carries `interrupt` with the component to
show: `select_card` for the card picker and `confirm_block` for the block
button. Otherwise it carries `reply` with the model's text, and `cards` or
`transactions` to show on screen.

## How it works

Each message goes through the same three stages.

1. **Classify.** The model reads the message and labels it with one use case:
   see cards, see transactions, block a card, unrecognized charge, talk to a
   person, or other.
2. **Run the use case.** Code takes over. For an unrecognized charge, for
   example:
   1. The graph pauses and the front shows the customer's cards.
   2. The customer picks one, and the code checks that it is theirs.
   3. The code reads its transactions and sends them to the screen.
   4. If the card is active, the graph pauses again and the front shows the
      block button.
   5. If the customer approves, the code blocks the card and reads it again
      to verify it.
   6. The code opens a case for an advisor, urgent if the card is still
      active.
3. **Reply.** The model writes the answer using only the facts gathered in
   stage 2.

<p align="center">
  <img src="diagrama-flujo.png" alt="Bankai flow, with the file behind each step" width="720">
</p>

## Project structure

```text
.
├── src/                          agent and API
│   ├── nodes/                    the two model steps
│   │   ├── classify.py           labels the message with a use case
│   │   └── respond.py            writes the reply from the facts
│   ├── flows/                    one file per use case, read top to bottom
│   │   ├── card_status.py
│   │   ├── transactions.py
│   │   ├── block_card.py
│   │   ├── unrecognized_charge.py
│   │   ├── human.py
│   │   └── steps.py              shared steps: pick a card, confirm, block, open a case
│   ├── graph.py                  wires the graph (agent)
│   ├── server.py                 FastAPI server, /chat and /resume
│   ├── tools.py                  fake bank functions, filtered by customer
│   ├── state.py                  graph state and session customer
│   ├── model.py                  the LLM
│   └── data.py                   loads data.json
├── web/src/                      React chat
│   ├── App.jsx                   the chat screen
│   ├── components.jsx            UI components and the interrupt registry
│   ├── api.js                    calls to the server
│   └── styles.css
└── data.json                     demo customers, cards and transactions
```

## License

Licensed under the [Apache License 2.0](LICENSE).
