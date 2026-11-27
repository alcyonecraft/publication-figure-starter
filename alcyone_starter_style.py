"""Lightweight Alcyone starter style helpers (MIT Licensed)."""

from __future__ import annotations

from pathlib import Path
from typing import Iterable

import matplotlib as mpl
import matplotlib.pyplot as plt

DUAL_TONE = {
    "mint_fill": "#77D6C7",
    "mint_stroke": "#2F868D",
    "periwinkle_fill": "#809ED7",
    "periwinkle_stroke": "#4B6EB0",
    "rose_fill": "#E57C84",
    "rose_stroke": "#C24B56",
    "gray_fill": "#D5D6DC",
    "gray_tint": "#EFEFF2",
    "gray_stroke": "#6C6F78",
    "ink": "#3A3A3A",
}


def apply_starter_theme(base_size: float = 10.5) -> None:
    ink = DUAL_TONE["ink"]
    mpl.rcParams.update(
        {
            "font.family": "sans-serif",
            "font.sans-serif": ["Arial", "Helvetica", "Liberation Sans", "DejaVu Sans", "sans-serif"],
            "font.size": base_size,
            "mathtext.fontset": "stixsans",
            "axes.edgecolor": ink,
            "axes.linewidth": 0.85,
            "axes.labelcolor": ink,
            "axes.labelsize": base_size + 0.5,
            "axes.spines.top": False,
            "axes.spines.right": False,
            "axes.grid": False,
            "xtick.color": ink,
            "ytick.color": ink,
            "xtick.labelsize": base_size - 0.5,
            "ytick.labelsize": base_size - 0.5,
            "legend.frameon": False,
            "pdf.fonttype": 42,
            "ps.fonttype": 42,
            "axes.unicode_minus": False,
            "figure.facecolor": "white",
            "axes.facecolor": "white",
        }
    )


def despine(ax: plt.Axes, left: bool = False) -> None:
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_visible(not left)


def save_starter_figure(fig: plt.Figure, out_stem: str | Path, formats: Iterable[str] = ("png", "pdf"), dpi: int = 400) -> None:
    out_stem = Path(out_stem)
    out_stem.parent.mkdir(parents=True, exist_ok=True)
    for fmt in formats:
        fig.savefig(out_stem.parent / f"{out_stem.name}.{fmt}", dpi=dpi, bbox_inches="tight", pad_inches=0.08, facecolor="white")
    plt.close(fig)
