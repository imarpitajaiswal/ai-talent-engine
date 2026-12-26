# AI Talent Engine

A real-time **technical interview practice prototype** using FastAPI, WebSockets, LangGraph and configurable Groq-hosted GPT-OSS models.

## Implemented workflow

- [Interviewer and evaluator nodes](app/agent/graph.py): generate contextual questions and request structured feedback for candidate answers.
- [Interview state](app/agent/state.py): tracks chat history, question progress, metrics and feedback.
- [WebSocket API](app/main.py): maintains a three-question practice session per connection.
- [Browser interface](index.html): exchanges interview messages with the API.
- [Demo media](screenshots/): recorded examples of the interface.

## Local setup

Create and activate a Python virtual environment, then install dependencies.

```bash
pip install -r requirements.txt
cp .env.example .env
```

Set your own GROQ_API_KEY in .env (never commit it). Optional overrides: GROQ_CHAT_MODEL (default openai/gpt-oss-120b) and GROQ_EVAL_MODEL (default openai/gpt-oss-20b). Run:

```bash
uvicorn app.main:app --host 127.0.0.1 --port 8000
```

Open http://127.0.0.1:8000/ in a browser. A Dockerfile is available for local packaging.

## Limitations

This is a practice tool, not a validated hiring assessment. Evaluator scores are model-generated, not calibrated or tested for fairness. Session state is in memory; there is no authentication, durable session storage or rate limiting. The report aggregates validated scores across answered questions and retains per-answer feedback. Run `python -m unittest discover -s tests` for scoring regression tests. The code validates returned scores and runs inference off the WebSocket event loop; the three-question WebSocket workflow is covered by a mocked-model regression test; real-provider verification and deployment safeguards are still needed. Use synthetic answers and do not submit confidential candidate information. End-to-end runtime behavior has not been independently verified in this review.

[GitHub profile](https://github.com/imarpitajaiswal) · [LinkedIn](https://www.linkedin.com/in/imarpitajaiswal/)
