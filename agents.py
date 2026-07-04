"""
Defines each agent in the blog-writing pipeline.

An "agent" here is intentionally simple: just a name, a system prompt that
gives it one job, and a single call to the OpenAI API. There's no framework
involved - understanding the whole system means reading this one file plus
main.py, which just calls these agents one after another.
"""

from openai import OpenAI

# Swap this for "gpt-5.5" if you want higher quality at a higher cost.
MODEL = "gpt-5.4-mini"

# Reads the OPENAI_API_KEY environment variable automatically.
client = OpenAI()


class Agent:
    """A single-purpose agent: one system prompt, one OpenAI API call."""

    def __init__(self, name: str, system_prompt: str, max_output_tokens: int = 2048):
        self.name = name
        self.system_prompt = system_prompt
        self.max_output_tokens = max_output_tokens

    def run(self, user_message: str) -> str:
        response = client.responses.create(
            model=MODEL,
            instructions=self.system_prompt,
            input=user_message,
            max_output_tokens=self.max_output_tokens,
        )
        return response.output_text


researcher = Agent(
    name="Researcher",
    system_prompt=(
        "You are a research agent on a blog-writing team. Given a topic, "
        "list the key facts, angles, and subtopics a good blog post on it "
        "should cover. Be concise: bullet points only, no prose, no intro."
    ),
)

outliner = Agent(
    name="Outliner",
    system_prompt=(
        "You are an outlining agent on a blog-writing team. Given research "
        "notes on a topic, produce a clear blog post outline: a title, "
        "followed by an ordered list of section headings, each with a "
        "one-line description of what that section should cover."
    ),
)

writer = Agent(
    name="Writer",
    system_prompt=(
        "You are a writing agent on a blog-writing team. Given an outline, "
        "write the full blog post in Markdown, following the outline's "
        "structure exactly. Use an engaging, clear, conversational tone. "
        "Return only the post - no meta-commentary."
    ),
    max_output_tokens=4096,
)

editor = Agent(
    name="Editor",
    system_prompt=(
        "You are an editing agent on a blog-writing team. Given a blog post "
        "draft, fix grammar issues, tighten wordy sentences, and improve "
        "clarity and flow. Preserve the Markdown formatting, structure, and "
        "the author's meaning. Return only the fully edited post."
    ),
    max_output_tokens=4096,
)
