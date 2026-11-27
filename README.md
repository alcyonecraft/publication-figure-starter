# Alcyone Publication Figure Starter (Free MIT Edition)

Restrained, print-calibrated Matplotlib figure templates designed for peer-reviewed papers.

![Before vs After Subgroup Forest Plot](assets/compare_forest.png)

## Included in This Free Starter

- `alcyone_starter_style.py` — Sans-serif Arial/Helvetica defaults, TrueType PDF embedding (`pdf.fonttype = 42`), Soft-Academic Dual-Tone palette, and 400 dpi PNG + vector PDF export.
- `01_forest_plot.py` — Subgroup Hazard Ratio forest plot with pooled diamond and aligned statistics.
- `02_paired_slope.py` — Pre/post paired slopegraph with individual trajectories, group median/IQR, and Wilcoxon test annotation.

## Quickstart

```bash
pip install -r requirements.txt
python3 01_forest_plot.py
python3 02_paired_slope.py
```

## Full 8-Template Kit + Automated Figure QA

Looking for ranked lollipop charts, ridgeline KDE distributions, hierarchically clustered heatmaps, marginal regression scatters, dual ROC/PR curves with bootstrap CI bands, raincloud plots, and the automated bounding-box / print-size QA checker (`alcyone_style.qa`)?

Get the complete **Alcyone Publication Figure Kit** at: https://alcyonecraft.gumroad.com/l/publication-figure-kit
