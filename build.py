from pathlib import Path
import json

root = Path(__file__).resolve().parent
chunks = []
for path in sorted((root / "game").glob("part*.js")):
    text = path.read_text(encoding="utf-8").strip()
    assert text.startswith("document.write(") and text.endswith(");")
    chunks.append(json.loads(text[len("document.write("):-2]))
output = root / "minguo-strategy.html"
output.write_text("".join(chunks), encoding="utf-8")
print(f"Built {output.name} from {len(chunks)} source parts")
