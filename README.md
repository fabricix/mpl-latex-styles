# Styles

Matplotlib stylesheets and utilities for publication-ready and presentation figures.

## Structure

```text
Styles/
├── styles/
│   ├── base.mplstyle          # Axes, ticks, grid, palette, dpi, mathtext
│   ├── latex_usetex.mplstyle  # Real TeX rendering (text.usetex : True)
│   ├── paper.mplstyle         # Small sizes for single-column papers
│   └── slides.mplstyle        # Large text and thicker lines for slides
├── src/
│   └── plot_utils.py          # Style composition and OO figure helpers
├── tests/
│   └── test_styles.py         # Unified test suite for all style configurations
└── latex_paper.mplstyle       # Initial standalone stylesheet
```

## Tests

```bash
python tests/test_styles.py
```

Generates one sample PNG per style configuration under `tests/output/` (ignored by Git).

## Usage

### Composing styles directly

```python
import matplotlib.pyplot as plt

plt.style.use(["styles/base.mplstyle", "styles/paper.mplstyle"])
# Add "styles/latex_usetex.mplstyle" when a TeX installation is available.
```

### Using `src/plot_utils.py`

```python
import matplotlib.pyplot as plt
from src.plot_utils import apply_style, save_figure, style_context

# Scoped style for a single figure (recommended so labels, legend and savefig inherit it)
with style_context("paper"):
    fig, ax = plt.subplots()
    ax.plot([0, 1, 2], [0, 1, 4], label=r"$y = x^2$")
    ax.set_xlabel(r"$x$")
    ax.set_ylabel(r"$y$")
    ax.grid(True)
    ax.legend()
    save_figure(fig, "out/example", formats=("pdf", "png"))

# Or apply globally for a whole script/notebook (optionally enabling real LaTeX)
apply_style("slides", usetex=True)
```
