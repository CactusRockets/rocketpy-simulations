import json, os

path = os.path.join(os.path.dirname(__file__), "C\u00f3pia_de_galateia.ipynb")
with open(path, "r", encoding="utf-8") as f:
    nb = json.load(f)

cells = nb["cells"]
print("Total de celulas:", len(cells))
for i, c in enumerate(cells):
    first = c["source"][0][:70].replace("\n","") if c["source"] else "(vazia)"
    print(f"  [{i:02d}] {first}")
