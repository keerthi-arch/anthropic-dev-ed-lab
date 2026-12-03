# Hands-on lab: Calling Claude on Google Vertex AI with tool use

> A short, teachable lab for developers who already know GCP and want to
> call Claude through Vertex AI — with tool use, in Python.
> Built as a portfolio piece for the Anthropic Developer Education Lead,
> Claude Platform application. Written as teaching content, not just code.

## What you will learn

By the end of this lab you will be able to:

1. Authenticate to Vertex AI from your own GCP project and call Claude.
2. Send a first prompt and read the response, including token usage.
3. Give Claude a tool (function call), run it, and return the result.
4. Explain when to use the first-party Claude API vs. Vertex AI vs.
   Bedrock vs. Foundry — and what changes between them.

## Who this is for

Developers and technical sellers who know Python and GCP basics. No
prior Claude or Vertex AI experience needed. Estimated time: 30–45 minutes.

## What you will build

A small Python demo (`demo.py`) that asks Claude a question, then asks it
again with a tool available — e.g. a `get_weather`-style lookup you define
— and prints both the model's reasoning and the tool result.

## Prerequisites

- Python 3.10+
- A GCP project with the Vertex AI API enabled and billing set up
- Application Default Credentials for that project
  (`gcloud auth application-default login`)
- Your own API access — never commit a real key. Copy
  `.env.example` to `.env` and fill in your own values.

## Setup

```bash
git clone <your-repo-url>
cd <your-repo-name>
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # then fill in your own project + region
python demo.py
```

## Lab steps

### Step 1 — Authenticate

Confirm `gcloud` can see your project, then run the demo once with no
tool call. You should get a plain text answer back.

### Step 2 — Your first Claude call

`demo.py` sends one prompt to Claude on Vertex AI and prints the reply
plus usage. Change the prompt. Notice what changes — and what does not.

### Step 3 — Add a tool

Define one small function (a lookup with a fixed answer is fine for the
lab). Register it as a Claude tool, ask a question that needs it, and watch
the model decide to call it. Run the tool yourself and send the result back.

### Step 4 — Read the transcript

Print the full message history: user message, tool call, tool result,
final answer. This is the part sellers trip over most — show it explicitly.

### Step 5 — Compare providers (discussion)

Same prompt, same tool — what would change on the first-party Claude API,
Bedrock, or Foundry? (Auth, model name, endpoint.) Note the answer in one
paragraph; that is the field-ready takeaway.

## Try it yourself (exercises)

1. Add a second tool and make Claude choose between the two.
2. Make the tool fail once (bad input) and handle the error gracefully.
3. Rewrite the final answer for a non-technical audience in three bullets.

## Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| Auth / permission error | Wrong project or ADC not set | Re-run `gcloud auth application-default login` in the right project |
| Model not found | Model name / region mismatch | Check the model ID for your region in Vertex AI Model Garden |
| Tool never called | Prompt does not need the tool | Ask a question only the tool can answer |
| Empty or cut-off reply | Token limit hit | Raise `max_tokens` and re-run |

## Files in this repo

- `README.md` — this lab
- `demo.py` — the small working demo (fill in your project, region and
  model in `.env`, then test it with your own credentials before sharing;
  it now implements the tool-use round trip, not just the plain call)
- `requirements.txt` — Python dependencies
- `.env.example` — template only, never a real key

## Why this lab exists

The gap this role hires for is a teaching portfolio: demos, hands-on labs,
live training. This repo is one real artifact of that — a capability turned
into field-ready teaching content. It does not claim live-training
experience on its own; the teaching-adjacent evidence beside it is the
runbooks, architecture docs and POC walkthroughs written for 20+ engineers.

---

## demo.py

See `demo.py` in this folder — it is the working demo, not a sketch.
It loads your project/region/model from `.env`, makes a plain Claude
call, then asks a question only the tool can answer, runs the
`get_weather` lookup when Claude calls it, sends the result back, and
prints the final answer and the transcript. Test it with your own
credentials before sharing; never commit a real key.

## requirements.txt

```text
anthropic[vertex]>=0.50
python-dotenv
```

## .env.example

```text
GCP_PROJECT=<your-gcp-project-id>
VERTEX_LOCATION=us-east5
CLAUDE_MODEL=<your-claude-model-id>
```

---

## How to attach this to the Anthropic application

Paste the repo link in **both** places on the Greenhouse form
(https://job-boards.greenhouse.io/anthropic/jobs/5311465008):

- **Website field:** the repo URL.
- **Additional Information (cover-letter box):** one line, e.g.
  "Hands-on lab I built: calling Claude on Vertex AI with tool use,
  written as a step-by-step lab."
- Mention it briefly in the **"Why Anthropic?"** answer too (200–400 words;
  the form says they value it highly).

Make the repo **public** so a recruiter can open it without asking for access.
