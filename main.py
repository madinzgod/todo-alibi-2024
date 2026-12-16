import os

# The 2024 TODO alibi: it is not unfinished, it is load-bearing.
text = (
    "2024 TODO, status update: Later read the code, entered "
    "witness protection, and left me as next of kin. The comment "
    "is load-bearing; so is my silence."
)

assert 1 <= len(text) <= 200, len(text)
assert "\n" not in text

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(text)
