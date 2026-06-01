"""
concat_outputs.py
=================
Concatena os 10 arquivos galateia_v1_partX.outputs.txt em um único arquivo
galateia_v1_full.outputs.txt, re-indexando os registros sequencialmente.

Uso:
    python concat_outputs.py
"""

import json
import os

# ── Configuração ─────────────────────────────────────────────────────────────
OUTPUT_DIR   = "monte_carlo_outputs"
BASE_NAME    = "galateia_v1"
N_PARTS      = 10
OUTPUT_FILE  = os.path.join(OUTPUT_DIR, f"{BASE_NAME}_full.outputs.txt")
# ─────────────────────────────────────────────────────────────────────────────


def concat_outputs():
    global_index = 0
    total_written = 0
    skipped = 0

    print(f"Destino: {OUTPUT_FILE}\n")

    with open(OUTPUT_FILE, "w", encoding="utf-8") as out_f:
        for part in range(1, N_PARTS + 1):
            part_file = os.path.join(OUTPUT_DIR, f"{BASE_NAME}_part{part}.outputs.txt")

            if not os.path.exists(part_file):
                print(f"  [AVISO] Arquivo não encontrado, pulando: {part_file}")
                continue

            part_count = 0
            with open(part_file, "r", encoding="utf-8") as in_f:
                for line in in_f:
                    line = line.strip()
                    if not line:
                        continue

                    try:
                        record = json.loads(line)
                    except json.JSONDecodeError:
                        skipped += 1
                        continue

                    # Re-indexa sequencialmente
                    record["index"] = global_index
                    out_f.write(json.dumps(record) + "\n")

                    global_index += 1
                    part_count += 1
                    total_written += 1

            print(f"  Part {part:>2}: {part_count:>6} registros  ->  indices {global_index - part_count}-{global_index - 1}")

    print(f"\nTotal escrito : {total_written} simulacoes")
    print(f"  Linhas puladas: {skipped}")
    print(f"  Arquivo final : {os.path.abspath(OUTPUT_FILE)}")


if __name__ == "__main__":
    concat_outputs()
