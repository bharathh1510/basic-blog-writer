# Basic Blog Writer

A minimal multi-agent system that writes a blog post from a single topic. No
agent framework — just plain Python functions calling the OpenAI API one
after another, so the whole workflow fits in two small files.

## How it works

Four agents run in sequence, each one's output feeding the next:

```
topic -> Researcher -> Outliner -> Writer -> Editor -> final blog post
```

- **Researcher** — turns the topic into bullet-point research notes.
- **Outliner** — turns the notes into a title + section outline.
- **Writer** — turns the outline into a full Markdown draft.
- **Editor** — polishes the draft for grammar, clarity, and flow.

Each agent (`agents.py`) is just a name, a system prompt, and one call to
`client.responses.create(...)`. `main.py` calls them in order and saves the
result — that sequential handoff *is* the multi-agent system, there's no
orchestration library involved.

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
export OPENAI_API_KEY="your-api-key"    # Windows: set OPENAI_API_KEY=your-api-key
```

## Usage

```bash
python main.py "why houseplants are good for you"
```

Prints progress for each agent, then the final post, and saves it to
`blog_post.md` in the project directory.

## Files

| File               | Purpose                                             |
| ------------------ | ---------------------------------------------------- |
| `agents.py`         | The `Agent` class and the four agent instances       |
| `main.py`           | Runs the agents in order, saves the output           |
| `requirements.txt`  | Just `openai`                                         |

## Customizing

- **Model**: change `MODEL` in `agents.py` (currently `gpt-5.4-mini`; swap to
  `gpt-5.5` for higher quality at higher cost).
- **Tone or structure**: edit any agent's `system_prompt` in `agents.py`.
- **Add a stage**: define a new `Agent(...)` in `agents.py` and call
  `.run(...)` on it in `write_blog_post()` in `main.py`.
