"""Free Starter Template 02: Paired Pre/Post Slopegraph."""

from __future__ import annotations

from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import wilcoxon

from alcyone_starter_style import DUAL_TONE, apply_starter_theme, despine, save_starter_figure


def main() -> None:
    apply_starter_theme(10.5)
    rng = np.random.default_rng(7)
    pre = rng.normal(54.0, 9.5, size=28)
    post = pre + rng.normal(13.5, 5.2, size=28)
    stat = wilcoxon(pre, post)

    fig, ax = plt.subplots(figsize=(6.4, 4.7))
    for a, b in zip(pre, post):
        line_c = DUAL_TONE["mint_stroke"] if b >= a else DUAL_TONE["rose_stroke"]
        fill_c = DUAL_TONE["mint_fill"] if b >= a else DUAL_TONE["rose_fill"]
        ax.plot([0, 1], [a, b], color=line_c, alpha=0.45, linewidth=1.1, zorder=1)
        ax.scatter([0, 1], [a, b], s=28, facecolor=fill_c, edgecolor=line_c, linewidth=0.7, zorder=2)

    m1, m2 = float(np.median(pre)), float(np.median(post))
    q1, q3 = np.percentile(pre, [25, 75])
    r1, r3 = np.percentile(post, [25, 75])
    ax.plot([-0.14, 1.14], [m1, m2], color=DUAL_TONE["ink"], linewidth=2.4, zorder=4)
    ax.errorbar([-0.14, 1.14], [m1, m2], yerr=[[m1 - q1, m2 - r1], [q3 - m1, r3 - m2]], fmt="o", markersize=8, color=DUAL_TONE["ink"], markerfacecolor=DUAL_TONE["periwinkle_fill"], markeredgecolor=DUAL_TONE["ink"], capsize=4, linewidth=1.5, zorder=5, label="Group median & IQR")
    ax.text(-0.18, m1, f"{m1:.1f}", ha="right", va="center", fontweight="bold")
    ax.text(1.18, m2, f"{m2:.1f}", ha="left", va="center", fontweight="bold")

    y_top = max(pre.max(), post.max()) + 4.5
    ax.plot([0, 0, 1, 1], [y_top - 1.5, y_top, y_top, y_top - 1.5], color=DUAL_TONE["ink"], linewidth=0.9)
    p_txt = "Wilcoxon P < 0.001" if stat.pvalue < 0.001 else f"Wilcoxon P = {stat.pvalue:.3f}"
    ax.text(0.5, y_top + 1.0, f"{p_txt} (n = {len(pre)})", ha="center", va="bottom", fontsize=9.8, fontweight="bold")

    ax.set_xticks([0, 1])
    ax.set_xticklabels(["Baseline", "Week 12"])
    ax.set_xlim(-0.42, 1.42)
    ax.set_ylim(min(pre.min(), post.min()) - 4, y_top + 7)
    ax.set_ylabel("Functional Recovery Score")
    ax.legend(loc="lower right")
    despine(ax)
    save_starter_figure(fig, Path(__file__).resolve().parent / "examples" / "02_paired_slope")


if __name__ == "__main__":
    main()
