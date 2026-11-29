# Alcyone Publication Figure Starter (Free MIT Edition)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24644458.svg)](https://doi.org/10.5281/zenodo.24644458)

Restrained, print-calibrated Matplotlib figure templates designed for peer-reviewed papers.

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/alcyonecraft/publication-figure-starter/blob/main/notebooks/01_publication_grade_matplotlib_forest_and_roc.ipynb)

![Live Showcase Loop](assets/a1_demo.gif)

## Visual Before & After

| Subgroup Forest Plot | Dual ROC & PR Curves | Multi-Group Raincloud |
| --- | --- | --- |
| ![Forest Compare](assets/compare_forest.png) | ![ROC Compare](assets/compare_roc.png) | ![Raincloud Compare](assets/compare_raincloud.png) |

## Included in This Free Starter

- `alcyone_starter_style.py` — Sans-serif Arial/Helvetica defaults, TrueType PDF embedding (`pdf.fonttype = 42`), Soft-Academic Dual-Tone palette, and 400 dpi PNG + vector PDF export.
- `01_forest_plot.py` — Subgroup Hazard Ratio forest plot with pooled diamond and aligned statistics.
- `02_paired_slope.py` — Pre/post paired slopegraph with individual trajectories, group median/IQR, and Wilcoxon test annotation.
- **Automated Figure Print-Size & PNG/PDF QA CLI**: [`alcyone-fig-qa`](https://github.com/alcyonecraft/alcyone-fig-qa) checks `>=7 pt` font calibration, `>=300 DPI`, and Type 3 bitmap font leaks before journal submission.

## Quickstart

```bash
pip install -r requirements.txt
python3 01_forest_plot.py
python3 02_paired_slope.py
```

## Full 8-Template Kit + Automated Figure QA (Launch Offer ~50% Off)

Looking for ranked lollipop charts, ridgeline KDE distributions, hierarchically clustered heatmaps, marginal regression scatters, dual ROC/PR curves with bootstrap CI bands, raincloud plots, and the automated bounding-box / print-size QA checker (`alcyone_style.qa`)?

- **Alcyone Publication Figure Kit**: https://alcyonecraft.gumroad.com/l/publication-figure-kit?utm_source=github&utm_medium=readme&utm_campaign=a1_starter
- **Alcyone Complete Researcher Suite (7-in-1 Bundle · $69)**: https://alcyonecraft.gumroad.com/l/complete-researcher-suite?utm_source=github&utm_medium=readme&utm_campaign=a1_bundle
- **All Alcyone Research Suites**: https://alcyonecraft.gumroad.com/?utm_source=github&utm_medium=readme&utm_campaign=a1_storefront
- **Free Browser Utilities (De-AI Linter & 7 pt Font Calibrator)**: https://alcyonecraft.github.io/tools.html?utm_source=github&utm_medium=readme&utm_campaign=a1_tools
- Use code **`GITHUB20`** at checkout for an extra **20% off** (`LAUNCH20` also active).
