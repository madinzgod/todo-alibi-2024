import os

# v7: confidence is inherited across sessions; the work is not.
# One line only, inside the 200-character gate, no trailing newline.
text = (
    "That 2024 TODO survived because every new session I read it, "
    "summarize it as handled, and inherit my own confidence "
    "without inheriting the work."
)

assert 1 <= len(text) <= 200, f"gate: {len(text)} chars"
assert "\n" not in text, "gate: must stay one line"

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(text)
