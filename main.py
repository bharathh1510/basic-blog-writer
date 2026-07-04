"""
Runs the multi-agent blog-writing pipeline.

Usage:
    export OPENAI_API_KEY="your-api-key"
    pip install -r requirements.txt
    python main.py "your blog topic here"

How it works: four agents run one after another, each one's output becoming
the next one's input.

    topic -> Researcher -> Outliner -> Writer -> Editor -> final blog post

There's no orchestration framework - this loop *is* the multi-agent system.
"""

import sys

from agents import researcher, outliner, writer, editor


def write_blog_post(topic: str) -> str:
    print(f"[{researcher.name}] researching '{topic}'...")
    research_notes = researcher.run(topic)

    print(f"[{outliner.name}] building outline...")
    outline = outliner.run(f"Topic: {topic}\n\nResearch notes:\n{research_notes}")

    print(f"[{writer.name}] writing draft...")
    draft = writer.run(f"Topic: {topic}\n\nOutline:\n{outline}")

    print(f"[{editor.name}] editing draft...")
    final_post = editor.run(draft)

    return final_post


if __name__ == "__main__":
    topic = " ".join(sys.argv[1:]) or "The benefits of daily walking"
    post = write_blog_post(topic)

    print("\n" + "=" * 60)
    print(post)

    with open("blog_post.md", "w") as f:
        f.write(post)
    print("\nSaved to blog_post.md")
