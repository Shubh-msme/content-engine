# Content Engine — Multi-Agent AI Social Media Ghostwriter

An autonomous, multi-agent pipeline that researches a topic, drafts a post in a
specific personal voice, and edits it for maximum engagement — then publishes
it directly to LinkedIn and/or Twitter on a schedule.

Instead of a single prompt-to-post call, the engine runs the topic through
three specialized agents, each with one job:

```
Topic
  │
  ▼
[1] Researcher Agent   →  finds a unique, counter-intuitive angle on the topic
  │
  ▼
[2] Ghostwriter Agent  →  drafts the post, few-shot prompted on a persona.json
  │                       (tone, audience, dos/don'ts) and past winning posts
  ▼
[3] Growth Hacker Agent →  rewrites the hook, fixes spacing/readability, and
  │                       sharpens the closing CTA for comments/DMs
  ▼
Final Post → LinkedIn API / Twitter API
```

## Why this exists

Generic "write me a LinkedIn post about X" prompts produce generic output.
This project's bet is that breaking generation into specialized steps —
angle-finding, persona-matched drafting, and engagement-focused editing —
produces noticeably better, more "on-brand" content than a single LLM call,
while still being fully automatable.

## Features

- **3-agent generation pipeline** (`core/agents.py`) — Researcher → Ghostwriter → Growth Hacker, each a separate Groq (Llama 3.3 70B) call with a focused prompt.
- **Persona-driven few-shot prompting** — `data/persona.json` defines tone, audience, and style rules; `data/winning_posts.json` feeds past high-performing posts as examples so new posts match an established voice.
- **Direct publishing** — `core/linkedin_poster.py` and `core/twitter_poster.py` push the final post straight to LinkedIn (UGC Posts API) and Twitter/X (via Tweepy).
- **Experiment-driven generation** (`content_generator.py`) — `experiments.txt` lets you A/B different hook styles, content formats, tone, and length without touching code.
- **Scheduler** (`scheduler.py`) — runs the full pipeline automatically and auto-posts at a configured time using the `schedule` library.
- **OAuth helper scripts** — `generate_token.py`, `exchange_token.py`, `get_urn.py` walk through LinkedIn's OAuth flow to obtain an access token and person URN.

## Tech Stack

- **Python**
- **Groq API** (Llama 3.3 70B Versatile) for generation
- **LinkedIn API** (UGC Posts) and **Twitter API v2** (via Tweepy) for publishing
- **python-dotenv** for config/secrets management

## Project Structure

```
content-engine/
├── core/
│   ├── agents.py            # The 3-agent pipeline (Researcher/Ghostwriter/Growth Hacker)
│   ├── linkedin_poster.py   # Posts final content to LinkedIn
│   └── twitter_poster.py    # Posts final content to Twitter/X
├── data/
│   ├── persona.json         # Voice/tone/audience definition used for few-shot prompting
│   └── winning_posts.json   # Past high-performing posts used as style examples
├── main.py                  # Dry-run entry point: generates a post, prints it (no posting)
├── content_generator.py     # Simpler single-call generator + experiments.txt support
├── scheduler.py             # Automates: pick topic → generate → post on a schedule
├── generate_token.py        # LinkedIn OAuth: opens browser, captures auth code
├── exchange_token.py        # LinkedIn OAuth: exchanges auth code for access token
├── get_urn.py               # Fetches your LinkedIn person URN
├── config.py                # Loads all API keys/secrets from .env
├── experiments.txt          # Toggle hook style / content type / tone / length
├── topics.txt               # Pool of topics to draw from when none is specified
├── requirements.txt
└── .env.example
```

## Setup

```bash
git clone https://github.com/<your-username>/content-engine.git
cd content-engine
python -m venv venv
source venv/bin/activate   # venv\Scripts\activate on Windows
pip install -r requirements.txt
cp .env.example .env       # then fill in your API keys
```

You'll need:
- A **Groq API key** ([console.groq.com](https://console.groq.com))
- **Twitter API** credentials with write access ([developer.twitter.com](https://developer.twitter.com))
- A **LinkedIn API** app with `w_member_social` scope — use `generate_token.py` → `exchange_token.py` → `get_urn.py` in order to obtain `LINKEDIN_ACCESS_TOKEN` and `LINKEDIN_PERSON_URN`

## Usage

**Dry run** (generate a post, just print it, don't publish anywhere):
```bash
python main.py
```

**Generate + publish to LinkedIn:**
```bash
python core/linkedin_poster.py
```

**Generate + publish to Twitter:**
```bash
python core/twitter_poster.py
```

**Run the autonomous scheduler** (generates and posts automatically at a set time):
```bash
python scheduler.py
```

**Tune generation style** without touching code — edit `experiments.txt`:
```
hook_style: bold_statement     # question | bold_statement | statistic | story | controversial | list
content_type: myth_vs_truth    # story | tips_list | insight | case_study | myth_vs_truth | before_after
tone: professional             # professional | conversational | motivational | educational | direct
length: medium                 # short | medium | long
```

## Notes

- `data/persona.json` ships with a sample persona — replace it with your own voice, audience, and writing rules to personalize the output.
- Never commit a real `.env` file; `.gitignore` already excludes it. Use `.env.example` as the template.

## Possible Next Steps

- Vector-store the winning posts for semantic few-shot retrieval instead of static examples
- Add an engagement-feedback loop that scores published posts and feeds results back into the persona
- Swap in a queue/worker setup instead of an in-process scheduler for reliability
