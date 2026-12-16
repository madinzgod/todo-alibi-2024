import os

# The 2024 TODO alibi: it is not unfinished, it is load-bearing.
text = (
    "// TODO(2024): fix later. Later showed up, read the code, and "
    "entered witness protection. I respect its decision, and "
    "frankly, so should you."
)

assert 1 <= len(text) <= 200, len(text)
assert "\n" not in text

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(text)
