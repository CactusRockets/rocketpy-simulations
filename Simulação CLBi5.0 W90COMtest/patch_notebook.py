import json, os

path = os.path.join(os.path.dirname(__file__), "C\u00f3pia_de_galateia.ipynb")
with open(path, "r", encoding="utf-8") as f:
    nb = json.load(f)

cells = nb["cells"]

# Localiza a celula da funcao (indice 10)
func_cell = cells[10]
src = func_cell["source"]

# Substitui as duas linhas de remaining_sims pelo padrao original
new_src = []
for line in src:
    if line.strip().startswith("remaining_sims = batch_target - current"):
        continue  # remove essa linha
    if "remaining_sims" in line and "print" in line:
        # substitui o print para mostrar o que falta (usa batch_target - current inline)
        new_src.append('            print(f"Rodando mais {batch_target - current} simulacoes...")\n')
        continue
    if "number_of_simulations=remaining_sims," in line:
        new_src.append("                    number_of_simulations=batch_target,\n")
        continue
    new_src.append(line)

func_cell["source"] = new_src

with open(path, "w", encoding="utf-8") as f:
    json.dump(nb, f, ensure_ascii=False, indent=2)

# Confirma as linhas alteradas
print("Funcao apos ajuste:")
for line in new_src:
    if any(k in line for k in ["remaining", "number_of_simulations", "Rodando"]):
        print(" >>", line.rstrip())

print("\nNotebook salvo.")
