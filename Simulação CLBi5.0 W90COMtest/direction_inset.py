"""
direction_inset.py
==================
Adiciona um inset de direcao (azimute de lancamento + vento) ao grafico
de elipses Monte Carlo gerado pelo RocketPy.

Suporta o caso em que az e vento apontam na mesma direcao:
as setas sao desenhadas paralelas com um leve deslocamento perpendicular.
"""

import numpy as np
import matplotlib.pyplot as plt


def add_direction_inset(
    ax,
    heading_deg,
    wind_u,
    wind_v,
    loc="lower left",
    size=0.14,
    pad=0.015,
    az_color="steelblue",
    wind_color="saddlebrown",
    offset_frac=0.25,   # separacao perpendicular entre as setas (em unidades do inset)
):
    """
    Adiciona um inset de bussola com setas de azimute e vento.

    Parametros
    ----------
    ax          : matplotlib Axes onde o inset sera inserido
    heading_deg : azimute de lancamento em graus (Norte=0, clockwise)
    wind_u      : componente Leste do vento (m/s)  — wind_u do RocketPy
    wind_v      : componente Norte do vento (m/s)  — wind_v do RocketPy
    loc         : 'lower left' | 'lower right' | 'upper left' | 'upper right'
    size        : fracao do tamanho dos axes para o inset
    pad         : padding do canto (em fracao de figura)
    az_color    : cor da seta de azimute
    wind_color  : cor da seta do vento
    offset_frac : separacao perpendicular entre as duas setas
    """
    fig = ax.get_figure()
    pos = ax.get_position()

    w_in = pos.width  * size
    h_in = pos.height * size

    corners = {
        "lower left":  (pos.x0 + pad,          pos.y0 + pad),
        "lower right": (pos.x1 - w_in - pad,   pos.y0 + pad),
        "upper left":  (pos.x0 + pad,          pos.y1 - h_in - pad),
        "upper right": (pos.x1 - w_in - pad,   pos.y1 - h_in - pad),
    }
    x0, y0 = corners[loc]

    ax_in = fig.add_axes([x0, y0, w_in, h_in])
    ax_in.set_xlim(-1.8, 1.8)
    ax_in.set_ylim(-1.8, 1.8)
    ax_in.set_aspect("equal")
    ax_in.patch.set_facecolor("white")
    ax_in.patch.set_alpha(0.88)
    ax_in.set_xticks([])
    ax_in.set_yticks([])
    for spine in ax_in.spines.values():
        spine.set_linewidth(0.7)
        spine.set_color("gray")

    # ── Vetores unitarios ─────────────────────────────────────────────────────
    az_rad = np.radians(heading_deg)
    az     = np.array([np.sin(az_rad), np.cos(az_rad)])  # (East, North)

    wind_mag = np.hypot(wind_u, wind_v)
    wd = np.array([wind_u, wind_v]) / wind_mag if wind_mag > 0 else np.array([0.0, 0.0])

    # Perpendicular a az (rotacao 90 graus anti-horario)
    perp = np.array([-az[1], az[0]])

    # Deslocamento: az fica "acima" (+ perp) e w "abaixo" (- perp)
    az_origin = +perp * offset_frac
    wd_origin = -perp * offset_frac

    arrow_len = 0.85
    arrow_kw = dict(
        length_includes_head=True,
        head_width=0.20,
        head_length=0.20,
        lw=1.4,
    )

    ax_in.arrow(
        az_origin[0], az_origin[1],
        az[0] * arrow_len, az[1] * arrow_len,
        fc=az_color, ec=az_color, **arrow_kw,
    )
    ax_in.arrow(
        wd_origin[0], wd_origin[1],
        wd[0] * arrow_len, wd[1] * arrow_len,
        fc=wind_color, ec=wind_color, **arrow_kw,
    )

    # ── Rotulos ───────────────────────────────────────────────────────────────
    lbl_r = 1.45
    az_tip = az_origin + az * lbl_r
    wd_tip = wd_origin + wd * lbl_r

    ax_in.text(az_tip[0], az_tip[1], "az",
               ha="center", va="center", fontsize=7.5,
               color=az_color, fontweight="bold")
    ax_in.text(wd_tip[0], wd_tip[1], "w",
               ha="center", va="center", fontsize=7.5,
               color=wind_color, fontweight="bold")

    return ax_in
