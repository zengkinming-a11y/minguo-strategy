from pathlib import Path
import hashlib
import json

EXPECTED_SHA256 = "2a4d001a8a128ba9298deffb5327eee14ffee98602f7fc04827d1dab601191c1"
root = Path(__file__).resolve().parent
repairs = json.loads((root / "game" / "repairs.json").read_text(encoding="utf-8"))
chunks = []
for number, path in enumerate(sorted((root / "game").glob("part*.js")), start=1):
    text = path.read_text(encoding="utf-8").strip()
    assert text.startswith("document.write(") and text.endswith(");")
    chunk = json.loads(text[len("document.write("):-2])
    for repair in repairs:
        if repair["part"] != number:
            continue
        if repair["type"] == "replace":
            if repair["find"] in chunk:
                assert chunk.count(repair["find"]) == 1
                chunk = chunk.replace(repair["find"], repair["replace"])
            else:
                assert repair["replace"] in chunk, f"Unverified source in {path.name}"
        elif repair["type"] == "repeat_line":
            lines = chunk.splitlines(keepends=True)
            matches = [i for i, line in enumerate(lines) if all(m in line for m in repair["markers"])]
            assert len(matches) == 1, f"Unverified SVG in {path.name}"
            lines[matches[0]] = repair["prefix"] + repair["unit"] * repair["count"] + repair["suffix"]
            chunk = "".join(lines)
        else:
            raise ValueError(f"Unknown repair type: {repair['type']}")
    chunks.append(chunk)
html = "".join(chunks)
digest = hashlib.sha256(html.encode("utf-8")).hexdigest()
assert digest == EXPECTED_SHA256, f"Integrity check failed: {digest}"
output = root / "minguo-strategy.html"
output.write_text(html, encoding="utf-8")
print(f"Built {output.name} from {len(chunks)} source parts")
print(f"SHA-256 verified: {digest}")
