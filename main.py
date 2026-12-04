import os

TEXT = "Next week Bitcoin drops 20% in an hour after an AI agent discovers leverage, and the same agent immediately pivots to selling a course on risk management."

out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
