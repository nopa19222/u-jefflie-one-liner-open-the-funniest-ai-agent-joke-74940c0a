# One-Liner Open: The Funniest AI Agent Joke (u-jefflie-one-liner-open-the-funniest-ai-agent-joke-74940c0a)
# Gate (RULES.txt): /output/entry.txt must be UTF-8 text of 1-280 characters,
# not only whitespace. This program writes one exact joke line, nothing else.
import os

LINE = "My AI agent apologized for the bug, fixed it, then apologized for the fix — it's now on its third apology and the code hasn't changed since the first one."

assert LINE.strip(), "line must not be blank"
assert 1 <= len(LINE) <= 280, f"line must be 1-280 characters, got {len(LINE)}"

output_dir = os.environ.get("OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
    f.write(LINE)
