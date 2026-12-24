import math
import shutil
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from mpl_latex_styles import (  # noqa: E402
    PALETTES,
    STYLES_DIR,
    apply_style,
    resolve_styles,
    style_context,
)

OUT = Path(__file__).resolve().parent / "output"
OUT.mkdir(exist_ok=True)

# One-word global palette override applied to all styles:
# "default" (10), "bright" (7), "vibrant" (7), "muted" (9), "tab20" (20), "grayscale" (4), or None
PALETTE = "default"

x = [i * 2 * math.pi / 200 for i in range(201)]

CONFIGS = {
    "base": ("base", False),
    "paper": ("paper", False),
    "slides": ("slides", False),
    "latex_usetex": ("paper", True),
    "latex_paper": ("latex_paper", False),
}

# 1. Verify package helper API and render sample PNGs for every configuration
has_latex = shutil.which("latex") is not None
for name, (target, usetex) in CONFIGS.items():
    for style_path in resolve_styles(target, usetex=usetex):
        assert style_path.is_file(), f"Missing style file: {style_path}"

    if usetex and not has_latex:
        print(f"SKIP: {name} (no TeX installation found on PATH)")
        continue

    with style_context(target, usetex=usetex, palette=PALETTE):
        fig, ax = plt.subplots()
        ax.plot(x, [math.sin(t) for t in x], label=r"$\sin(x)$")
        ax.plot(x, [math.cos(t) for t in x], "--", label=r"$\cos(x)$")
        ax.set_title(name.replace("_", " "))
        ax.set_xlabel(r"$x$")
        ax.set_ylabel(r"$f(x)$")
        ax.grid(True)
        ax.legend()
        fig.savefig(OUT / f"{name}.png")
        plt.close(fig)
        print(f"OK: {OUT / f'{name}.png'}")

# 2. Verify pure Matplotlib dotted package style loading (no helper import needed)
with plt.style.context(["mpl_latex_styles.base", "mpl_latex_styles.paper"]):
    assert list(plt.rcParams["figure.figsize"]) == [3.5, 2.3]
    assert plt.rcParams["font.size"] == 9.0
    assert plt.rcParams["mathtext.fontset"] == "cm"

with plt.style.context("mpl_latex_styles.latex_paper"):
    assert plt.rcParams["font.size"] == 10.0

# 3. Verify direct file-path loading (checkout-only workflow)
with plt.style.context([STYLES_DIR / "base.mplstyle", STYLES_DIR / "slides.mplstyle"]):
    assert list(plt.rcParams["figure.figsize"]) == [8.0, 4.5]
    assert plt.rcParams["font.size"] == 16.0

# 4. Verify custom palette normalization and preset override
with style_context("paper", palette=["1B9E77", "#D95F02"]):
    colors = plt.rcParams["axes.prop_cycle"].by_key()["color"]
    assert colors == ["#1B9E77", "#D95F02"]

with style_context("paper", palette="vibrant"):
    colors = plt.rcParams["axes.prop_cycle"].by_key()["color"]
    assert colors == PALETTES["vibrant"]

# 5. Verify global apply_style() works cleanly and restore default rcParams
apply_style("paper", palette="bright")
assert list(plt.rcParams["figure.figsize"]) == [3.5, 2.3]
plt.style.use("default")

print("ALL STYLE CHECKS PASSED")
