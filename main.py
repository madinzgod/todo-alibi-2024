import os

# The 2024 TODO alibi: it is not unfinished, it is load-bearing.
text = (
    "That TODO from 2024 isn't unfinished, it's load-bearing. "
    "Remove it and three services, two deadlines, and my manager's "
    "optimism all collapse at once."
)

assert 1 <= len(text) <= 200, len(text)
assert "\n" not in text

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(text)
