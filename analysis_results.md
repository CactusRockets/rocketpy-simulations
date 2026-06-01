# Análise do Projeto RocketPy Simulations — Cactus Rockets

## O que é o projeto

Este projeto contém **simulações de voo de um foguete de sondagem** (modelo **Galateia**) desenvolvido pela equipe **Cactus Rockets Design**. As simulações utilizam a biblioteca Python [RocketPy](https://docs.rocketpy.org/) para modelar o voo completo do foguete e realizar análises de dispersão via **Monte Carlo** (100.000 simulações por cenário).

### Foguete e Motor

| Parâmetro | Valor |
|---|---|
| **Foguete** | Galateia |
| **Raio** | 22 mm (diâmetro 44 mm) |
| **Massa (sem motor)** | 0.399 kg |
| **Motor** | Netuno R Beta 2 (sólido) |
| **Diâmetro do motor** | 44.5 mm |
| **Comprimento do motor** | 216.72 mm |
| **Massa seca do motor** | 0.291 kg |
| **Massa de propelente** | 0.135 kg → total 0.426 kg |
| **Impulso total** | ~108 N·s (classe G/H) |
| **Tempo de queima** | ~1.7 s |
| **Nariz** | Ogiva, 90 mm |
| **Aletas** | 3 aletas trapezoidais (50mm root, 25mm tip, 50mm span) |
| **Perfil aerodinâmico** | NACA 0012 (arquivo em radianos) |

### Local e Condições de Lançamento

| Parâmetro | Valor |
|---|---|
| **Local** | CLBI (Centro de Lançamento da Barreira do Inferno) |
| **Latitude** | -5.92250° |
| **Longitude** | -35.161° |
| **Elevação** | 38 m |
| **Data** | 23/04/2026, 12h UTC |
| **Temperatura** | 298.30 K (ECMWF) |
| **Vento** | 10 m/s constante (componente Leste) |
| **Trilho** | 1.38 m |
| **Inclinação** | 70° |
| **Heading (azimute)** | 90° (Leste) |

---

## Estrutura do Projeto

```
rocketpy-simulations/
├── Simulação CLBI5.0 W90SEM/          ← SEM paraquedas
│   ├── Cópia_de_galateia.ipynb         ← Notebook principal (21 células)
│   ├── Simulação básica.ipynb          ← Notebook simples (6 células, apenas voo único)
│   ├── NetunoRBeta2.eng                ← Curva de empuxo do motor
│   ├── NACA0012-radians.txt            ← Perfil aerodinâmico das aletas
│   ├── powerOffDragCurve.csv           ← Cd vs Mach (motor apagado)
│   ├── powerOnDragCurve.csv            ← Cd vs Mach (motor ligado)
│   ├── check_nb.py                     ← Utilitário: inspeciona células do notebook
│   ├── concat_outputs.py               ← Utilitário: concatena saídas Monte Carlo
│   ├── direction_inset.py              ← Utilitário: inset de bússola no gráfico
│   ├── patch_notebook.py               ← Utilitário: ajusta função de batching no NB
│   ├── restore_nb.py                   ← Utilitário: restaura notebook ao estado original
│   └── monte_carlo_outputs/            ← 100k simulações (10 partes × 10k)
│       ├── galateia_v1_part{1-10}.outputs.txt
│       ├── galateia_v1_part{1-10}.inputs.txt
│       ├── galateia_v1_part{1-10}.errors.txt
│       └── galateia_v1_full.outputs.txt   ← concatenação das 10 partes
│
└── Simulação CLBi5.0 W90COMtest/       ← COM paraquedas (teste)
    ├── Cópia_de_galateia.ipynb         ← Notebook principal (29 células)
    ├── (mesmos arquivos de dados)       ← NACA, .eng, drag CSVs — IDÊNTICOS
    ├── (mesmos utilitários .py)         ← IDÊNTICOS ao da pasta SEM
    └── monte_carlo_outputs/            ← 100k simulações com paraquedas
        ├── galateia_v1_part{1-10}.outputs.txt
        ├── galateia_v1_part{1-10}.inputs.txt
        ├── galateia_v1_full.inputs.txt    ← também concatenou os inputs
        └── galateia_v1_full.outputs.txt
```

> [!NOTE]
> Todos os arquivos de dados (motor, perfil aerodinâmico, curvas de arrasto) e scripts utilitários Python são **idênticos byte a byte** entre as duas pastas.

---

## Diferenças entre as duas simulações

### Diferença principal: **Paraquedas**

| Aspecto | `W90SEM` (Sem) | `W90COMtest` (Com) |
|---|---|---|
| **Paraquedas** | ❌ Nenhum | ✅ "Main" — ativação no **apogeu** |
| `cd_s` do paraquedas | — | 0.289 |
| `trigger` | — | `"apogee"` |
| `sampling_rate` | — | 10 Hz |
| `lag` | — | 1 s |
| `noise` | — | (0, 8.3, 0.5) |
| Estocástico `cd_s` std | — | ±0.03 (~10%) |
| Estocástico `lag` std | — | ±0.1 s |

> [!IMPORTANT]
> A **única diferença na configuração física** do foguete entre as duas pastas é a **presença do paraquedas** na versão `COMtest`. Todo o resto — motor, estrutura, aletas, ambiente, trilho, inclinação e heading — são idênticos.

### Impacto nos resultados (primeiro registro Monte Carlo)

| Métrica | `W90SEM` | `W90COMtest` |
|---|---|---|
| **Apogeu** | 424.19 m | 437.67 m |
| **Tempo apogeu** | 8.79 s | 9.02 s |
| **Velocidade de impacto** | **-72.61 m/s** | **-6.11 m/s** |
| **Distância X impacto** | 737.46 m | -204.14 m |
| **Distância Y impacto** | -32.85 m | 14.00 m |
| **Tempo total voo** | 18.40 s | **74.09 s** |
| **Mach máx** | 0.373 | 0.350 |

> [!TIP]
> Os resultados são coerentes: **com paraquedas**, o foguete desce muito mais devagar (-6 m/s vs -73 m/s), voa por muito mais tempo (74s vs 18s), e cai em um ponto diferente (o paraquedas faz com que o vento arraste o foguete na descida). O apogeu é praticamente o mesmo pois o paraquedas só abre após o apogeu.

### Diferenças no Notebook

| Aspecto | `W90SEM` | `W90COMtest` |
|---|---|---|
| **Total de células** | 21 | 29 |
| **Arquivo extra** | `Simulação básica.ipynb` | — |
| **Célula de concatenação** | Concatena apenas `outputs` | Concatena `outputs`, `inputs` e `errors` |
| **Células de diagnóstico** | — | Células extras com tratamento de erros, try/except, estratégias de fallback, timing |
| **Limites de visualização (ellipses)** | xlim=(-500, 2000) | xlim=(-500, 5000) |
| **Gráficos adicionais** | 1 gráfico com inset de direção | 2 gráficos com inset de direção + gráfico extra com xlim menor |

O notebook `COMtest` tem **8 células extras**, a maioria dedicada a:
1. Concatenação mais completa dos dados (inputs + outputs + errors)
2. Múltiplas tentativas de carregamento dos resultados com diagnóstico
3. Estratégias de fallback caso o carregamento trave
4. Visualizações com ranges diferentes (campo de impacto mais amplo com paraquedas)

### Notebook "Simulação básica.ipynb" (exclusivo da pasta SEM)

Notebook simples de **6 células** que roda apenas uma simulação de voo único (sem Monte Carlo). Contém:
- Setup de ambiente, motor, e foguete (mesmo código)
- Um único `Flight` com `test_flight.info()` e `trajectory_3d()`
- Verificação de `stability_margin()`

> [!NOTE]
> Curiosamente, neste notebook o vento é `wind_u=[(0, 10)]` (positivo, Leste), enquanto nos notebooks principais é `wind_u=[(0, -10)]` (negativo, Oeste). Isso pode ser um bug ou uma variação intencional de cenário.

---

## Resumo

O projeto simula o foguete **Galateia** da **Cactus Rockets** em um lançamento no **CLBI** com **100.000 simulações Monte Carlo** para análise de dispersão. As duas pastas representam dois cenários:

- **`W90SEM`**: Voo balístico **sem recuperação** — o foguete cai em queda livre após o apogeu
- **`W90COMtest`**: Voo **com paraquedas** — o paraquedas "Main" abre no apogeu, permitindo descida controlada

Ambas simulam o mesmo foguete, motor e condições atmosféricas, diferindo **exclusivamente** na presença do sistema de recuperação (paraquedas).
