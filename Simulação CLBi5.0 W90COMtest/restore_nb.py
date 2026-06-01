import json, os

path = os.path.join(os.path.dirname(__file__), "C\u00f3pia_de_galateia.ipynb")
with open(path, "r", encoding="utf-8") as f:
    nb = json.load(f)

cells = nb["cells"]

# ── Remove as celulas inseridas pela execucao anterior (indices 10 e 11)
# Celula 10 comeca com "def run_monte_carlo_batches"
# Celula 11 comeca com "os.makedirs" (a chamada da funcao)
# As identificamos e removemos antes de reaplicar

to_remove = []
for i, c in enumerate(cells):
    if not c["source"]:
        continue
    first = c["source"][0]
    if first.startswith("def run_monte_carlo_batches"):
        to_remove.append(i)
    elif first.startswith("os.makedirs") and i > 9 and i < 13:
        # so remove a celula de chamada da funcao (nao a de test_dispersion)
        # verifica se a proxima linha eh run_monte_carlo_batches
        if len(c["source"]) > 1 and "run_monte_carlo_batches" in "".join(c["source"]):
            to_remove.append(i)

print("Removendo celulas nos indices:", to_remove)
for i in sorted(to_remove, reverse=True):
    del cells[i]

print("Celulas apos remocao:", len(cells))
for i, c in enumerate(cells):
    first = c["source"][0][:60].replace("\n","") if c["source"] else "(vazia)"
    print(f"  [{i:02d}] {first}")

with open(path, "w", encoding="utf-8") as f:
    json.dump(nb, f, ensure_ascii=False, indent=2)

print("Restauracao concluida.")
