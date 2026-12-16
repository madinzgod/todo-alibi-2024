import os

# v8: the TODO survived by becoming infrastructure and evidence.
# One line only, inside the 200-character gate, no trailing newline.
text = (
    "That 2024 TODO is load-bearing now: features cite it, docs link to it, "
    "new hires study it, and deleting it would expose that nobody alive "
    "remembers what it was for."
)

assert 1 <= len(text) <= 200, f"gate: {len(text)} chars"
assert "\n" not in text, "gate: must stay one line"

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(text)
