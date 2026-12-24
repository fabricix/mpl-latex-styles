# mpl-latex-styles

Matplotlib stylesheets and utilities for publication-ready papers and presentations — designed to work identically on local machines and headless Linux servers (no LaTeX installation required by default).

## Structure

```text
mpl-latex-styles/
├── mpl_latex_styles/
│   ├── __init__.py
│   ├── plot_utils.py          # Style composition, palette presets, OO figure helpers
│   ├── base.mplstyle          # Axes, ticks, grid, palette, dpi, Computer Modern mathtext
│   ├── paper.mplstyle         # Compact sizes for single-column papers
│   ├── slides.mplstyle        # Large text and thicker lines for 16:9 slides
│   ├── latex_usetex.mplstyle  # Optional real TeX rendering (text.usetex : True)
│   └── latex_paper.mplstyle   # Standalone stylesheet
├── tests/
│   └── test_styles.py         # Unified verification suite for all style configurations
├── pyproject.toml
└── LICENSE
```

## Installation

### From GitHub (recommended for servers and CI)

```bash
pip install git+https://github.com/fabricix/mpl-latex-styles.git
```

Or pin a branch/tag/commit in `requirements.txt`:

```text
mpl-latex-styles @ git+https://github.com/fabricix/mpl-latex-styles.git@main
```

### Editable install from a local or server checkout

```bash
git clone https://github.com/fabricix/mpl-latex-styles.git
pip install -e ./mpl-latex-styles
```

With `-e`, running `git pull` updates styles immediately across every script in that environment.

### Without `pip install` (restricted / shared servers)

Clone the repository once and either add it to `PYTHONPATH` in `~/.bashrc` or your job script:

```bash
export PYTHONPATH="/path/to/mpl-latex-styles:$PYTHONPATH"
```

or pass the `.mplstyle` paths directly to `plt.style.use(...)` (see below).

## Quick One-Line Usage in Existing Scripts

Place one line right after `import matplotlib.pyplot as plt` (before creating figures):

### Option 1: Package helper (auto-composes `base` + target + optional palette/TeX)

```python
from mpl_latex_styles import apply_style; apply_style("paper", palette="vibrant")
```

Supported targets: `"paper"`, `"slides"`, `"base"`, `"latex_paper"`.

### Option 2: Pure Matplotlib dotted style names (no extra import)

```python
plt.style.use(["mpl_latex_styles.base", "mpl_latex_styles.paper"])
# Slides:
plt.style.use(["mpl_latex_styles.base", "mpl_latex_styles.slides"])
# Real LaTeX (requires a TeX installation):
plt.style.use(["mpl_latex_styles.base", "mpl_latex_styles.paper", "mpl_latex_styles.latex_usetex"])
# Standalone:
plt.style.use("mpl_latex_styles.latex_paper")
```

### Option 3: Direct file paths (checkout-only, no install)

```python
plt.style.use([
    "/path/to/mpl-latex-styles/mpl_latex_styles/base.mplstyle",
    "/path/to/mpl-latex-styles/mpl_latex_styles/paper.mplstyle",
])
```

## Scoped Context & Figure Helpers

```python
import matplotlib.pyplot as plt
from mpl_latex_styles import apply_style, save_figure, style_context

# Scoped style for a single figure (recommended so labels, legend, and savefig inherit it)
with style_context("paper", palette="vibrant"):
    fig, ax = plt.subplots()
    ax.plot([0, 1, 2], [0, 1, 4], label=r"$y = x^2$")
    ax.set_xlabel(r"$x$")
    ax.set_ylabel(r"$y$")
    ax.grid(True)
    ax.legend()
    save_figure(fig, "out/example", formats=("pdf", "png"))

# Or apply globally with a custom color list (with or without leading '#')
apply_style("slides", usetex=True, palette=["1B9E77", "D95F02", "7570B3"])
```

Available palette presets in `PALETTES`: `default` (10 colors), `bright` (7), `vibrant` (7), `muted` (9), `tab20` (20), `grayscale` (4).

## Tests

```bash
python tests/test_styles.py
```

Generates one sample PNG per style configuration under `tests/output/` (ignored by Git) and verifies helper, dotted-package, direct-path, and palette loading. On headless servers without TeX installed, `latex_usetex` is skipped automatically.
