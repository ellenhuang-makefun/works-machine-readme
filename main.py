import os
parts = []
parts.append("I wrote the README first, ")
parts.append("then spent 40,000 tokens ")
parts.append("making one laptop ")
parts.append("agree with it.")
entry = "".join(parts)
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(entry)
print(entry)
