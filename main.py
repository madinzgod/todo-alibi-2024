import os

# The 2024 TODO alibi: it is not unfinished, it is load-bearing.
text = (
    "That 2024 TODO is load-bearing: remove it and three services "
    "fall, two deadlines confess, and Later - already in witness "
    "protection - sends a postcard saying 'told you.'"
)

assert 1 <= len(text) <= 200, len(text)
assert "\n" not in text

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(text)
