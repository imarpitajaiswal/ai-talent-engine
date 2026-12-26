# 🤖 AI Talent Engine

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.12+-3776AB?style=for-the-badge&logo=python&logoColor=white"/>
  <img src="https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white"/>
  <img src="https://img.shields.io/badge/LangGraph-Agentic_AI-blueviolet?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/LangChain-121D33?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/Groq-LLM-orange?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/WebSockets-Real--Time-success?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white"/>
</p>

> **Real-Time Agentic AI Interview Practice with LangGraph, FastAPI & WebSockets**

A three-question technical interview practice prototype using interviewer/evaluator nodes and configurable Groq-hosted GPT-OSS models.

---

# 📖 Overview

This project demonstrates how an LLM-powered interviewer and evaluator can coordinate a stateful technical practice session. The interviewer generates contextual questions and the evaluator asks the model for structured feedback on candidate answers. The final report aggregates validated scores across answered questions and preserves individual feedback.

The goal is interview preparation and workflow experimentation—not automated hiring decisions or validated candidate assessment.

---

# 🎯 Business Objectives

- Explore interactive interview practice and consistent feedback presentation.
- Demonstrate structured multi-node LLM workflows.
- Collect feedback and practice progress in a per-connection interview session.
- Separate model responses from score validation and aggregation.

---

# 🏗 System Architecture

```text
Browser Interview Interface
          │  WebSocket
          ▼
    FastAPI (/ws)
          │
          ▼
   LangGraph Interview State
      ┌───────┴────────┐
      ▼                ▼
Interviewer Node    Evaluator Node
      │                │
   Groq GPT-OSS     Groq GPT-OSS
      └───────┬────────┘
              ▼
  Validated Scores & Feedback
              │
              ▼
    Aggregate Practice Report
```

- [Interviewer and evaluator nodes](app/agent/graph.py): generate contextual questions and request structured feedback for candidate answers.
- [Interview state](app/agent/state.py): tracks chat history, question progress, metrics and feedback.
- [WebSocket API](app/main.py): maintains a three-question practice session per connection.
- [Browser interface](index.html): exchanges interview messages with the API.
- [Demo media](screenshots/): recorded examples of the interface.

---

# 🤖 Multi-Agent Architecture

## Interviewer Agent

### Responsibilities

- Generate contextual technical questions based on the interview state.
- Maintain question progress within the session.

## Evaluator Agent

### Responsibilities

- Evaluate one answer per turn and request structured feedback.
- Reject invalid model scores rather than inventing fallback grades.
- Aggregate validated scores across answered questions and retain feedback.

The workflow runs inference off the WebSocket event loop and maintains session state in memory.

---

# ⚙️ Technical Stack

| Component | Technology |
| --- | --- |
| Language | Python |
| Backend | FastAPI |
| Agent orchestration | LangGraph / LangChain |
| Language models | Groq GPT-OSS 120B (chat), GPT-OSS 20B (evaluation); configurable |
| Communication | WebSockets |
| Frontend | HTML / JavaScript |
| Packaging | Docker |

---

# ✨ Key Features

### Adaptive Interview Generation

Contextual questions from the interviewer node.

### Real-Time Candidate Feedback

Model-generated feedback is requested per answer; invalid scores are rejected.

### Structured Practice Report

Aggregate answer scoring and individual feedback across the three-question practice flow.

### Interactive Experience

A browser interface communicates with the backend over WebSockets.

---

# 📸 Application Preview

![Interview interface](screenshots/testing-ai-interview-assistant.png)

[Watch recorded interview demo](screenshots/ai-interview-assistant-demo.mov)

Media illustrates an earlier version of the interface; it does not establish current provider availability.

---

# 🚀 Engineering Highlights

- Stateful multi-node LangGraph interview workflow.
- Explicit score validation, aggregation and per-answer feedback.
- Non-blocking inference from the WebSocket event loop.
- Credential-free scoring and mocked three-question WebSocket regression tests.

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

Run regression tests with:

```bash
python -m unittest discover -s tests
```

---

# 💼 Business Applications

- Technical interview practice and self-assessment.
- Experimenting with question generation and structured feedback.
- Exploring interaction patterns for LLM-powered learning assistants.

---

# 📈 Future Roadmap

- Real-provider end-to-end verification.
- Authentication, rate limiting, durable storage and deployment safeguards.
- Calibrate and assess evaluator feedback with appropriate evaluation data.

---

# 🔍 Evaluation & Limitations

This is a practice tool, not a validated hiring assessment. Evaluator scores are model-generated, not calibrated or tested for fairness. Session state is in memory; there is no authentication, durable session storage or rate limiting. The report aggregates validated scores across answered questions and retains per-answer feedback. Run `python -m unittest discover -s tests` for scoring regression tests. The code validates returned scores and runs inference off the WebSocket event loop; the three-question WebSocket workflow is covered by a mocked-model regression test; real-provider verification and deployment safeguards are still needed. Use synthetic answers and do not submit confidential candidate information. End-to-end runtime behavior has not been independently verified in this review.

---

# 🎯 Learning Outcomes

- LangGraph state, interviewer and evaluator nodes.
- FastAPI and real-time WebSocket communication.
- Structured LLM responses and validation.
- Mocked workflow regression testing.

---

# 👩‍💻 Author

## Arpita Jaiswal

AI/ML Engineer • Generative AI • Agentic AI • RAG

### Connect

- 🌐 [Portfolio](https://arpita-portfolio-puce.vercel.app/)
- 💻 [GitHub](https://github.com/imarpitajaiswal)
- 💼 [LinkedIn](https://www.linkedin.com/in/imarpitajaiswal/)
- ✍️ [Medium](https://medium.com/@imarpitajaiswal)
- 𝕏 [X](https://x.com/imarpitajaiswal)
