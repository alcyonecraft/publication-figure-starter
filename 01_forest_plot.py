"""Free Starter Template 01: Subgroup Hazard Ratio Forest Plot."""

from __future__ import annotations

from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.patches as patches
import matplotlib.pyplot as plt
import numpy as np

from alcyone_starter_style import DUAL_TONE, apply_starter_theme, despine, save_starter_figure


def main() -> None:
    apply_starter_theme(10.0)
    rows = [
        ("Age < 65 years", 412, 0.72, 0.56, 0.93, 0.012, False),
        ("Age >= 65 years", 328, 0.84, 0.65, 1.09, 0.188, False),
        ("Female", 356, 0.69, 0.52, 0.91, 0.009, False),
        ("Male", 384, 0.85, 0.67, 1.08, 0.181, False),
        ("Biomarker high", 295, 0.61, 0.45, 0.82, 0.001, False),
        ("Biomarker low", 445, 0.91, 0.73, 1.13, 0.394, False),
        ("Overall Pooled Cohort", 740, 0.77, 0.65, 0.91, 0.002, True),
    ]
    n = len(rows)
    fig = plt.figure(figsize=(8.6, 4.2))
    gs = fig.add_gridspec(1, 3, width_ratios=[1.55, 2.3, 1.45], wspace=0.04)
    ax_l, ax_m, ax_r = fig.add_subplot(gs[0, 0]), fig.add_subplot(gs[0, 1]), fig.add_subplot(gs[0, 2])
    y_pos = np.arange(n)[::-1].astype(float)
    ink = DUAL_TONE["ink"]

    for i, (lab, sn, hr, lo, hi, pval, pooled) in enumerate(rows):
        y = y_pos[i]
        if i % 2 == 0 and not pooled:
            for ax in (ax_l, ax_m, ax_r):
                ax.axhspan(y - 0.45, y + 0.45, color=DUAL_TONE["gray_tint"], zorder=0)
        w = "bold" if pooled else "normal"
        ax_l.text(0.02, y, lab, va="center", ha="left", fontsize=9.8, fontweight=w, color=ink)
        ax_l.text(0.96, y, str(sn), va="center", ha="right", fontsize=9.5, fontweight=w, color=ink)
        if pooled:
            ax_m.axhline(y + 0.5, color=ink, linewidth=0.75)
            ax_m.add_patch(patches.Polygon([(lo, y), (hr, y + 0.26), (hi, y), (hr, y - 0.26)], closed=True, facecolor=DUAL_TONE["periwinkle_fill"], edgecolor=DUAL_TONE["periwinkle_stroke"], linewidth=1.1, zorder=4))
        else:
            fill = DUAL_TONE["mint_fill"] if hi < 1.0 else DUAL_TONE["gray_fill"]
            stroke = DUAL_TONE["mint_stroke"] if hi < 1.0 else DUAL_TONE["gray_stroke"]
            ax_m.plot([lo, hi], [y, y], color=stroke, linewidth=1.6, zorder=3)
            ax_m.scatter([hr], [y], s=62, facecolor=fill, edgecolor=ink, linewidth=0.8, zorder=4)
        p_txt = "< 0.001" if pval < 0.001 else f"{pval:.3f}"
        ax_r.text(0.04, y, f"{hr:.2f} ({lo:.2f}, {hi:.2f})", va="center", ha="left", fontsize=9.5, fontweight=w, color=ink)
        ax_r.text(0.98, y, p_txt, va="center", ha="right", fontsize=9.5, fontweight=w, color=ink)

    ax_m.axvline(1.0, color=DUAL_TONE["rose_stroke"], linestyle="--", linewidth=1.0)
    for ax in (ax_l, ax_m, ax_r):
        ax.set_ylim(-0.7, n - 0.2)
    ax_l.axis("off")
    ax_l.text(0.02, n - 0.15, "Subgroup", va="bottom", ha="left", fontsize=10.2, fontweight="bold")
    ax_l.text(0.96, n - 0.15, "n", va="bottom", ha="right", fontsize=10.2, fontweight="bold")
    ax_m.set_xscale("log")
    ax_m.set_xlim(0.35, 1.45)
    ax_m.set_xticks([0.4, 0.6, 0.8, 1.0, 1.2])
    ax_m.get_xaxis().set_major_formatter(plt.ScalarFormatter())
    ax_m.set_yticks([])
    despine(ax_m, left=True)
    ax_m.set_xlabel("Hazard Ratio (95% CI, log scale)")
    ax_r.axis("off")
    ax_r.text(0.04, n - 0.15, "HR (95% CI)", va="bottom", ha="left", fontsize=10.2, fontweight="bold")
    ax_r.text(0.98, n - 0.15, "P value", va="bottom", ha="right", fontsize=10.2, fontweight="bold")

    save_starter_figure(fig, Path(__file__).resolve().parent / "examples" / "01_forest_plot")


if __name__ == "__main__":
    main()
