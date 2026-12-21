import math
from pathlib import Path

from cycler import cycler
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent.parent
OUT = Path(__file__).resolve().parent / "output"
OUT.mkdir(exist_ok=True)

# Optional global palette override applied to all styles (set to None to keep base.mplstyle colors)
PALETTE = None  # e.g. ["#1B9E77", "#D95F02", "#7570B3", "#E7298A"]
PALETTE_RC = [{"axes.prop_cycle": cycler(color=PALETTE)}] if PALETTE else []

x = [i * 2 * math.pi / 200 for i in range(201)]

CONFIGS = {
    "base": [ROOT / "styles/base.mplstyle"],
    "paper": [ROOT / "styles/base.mplstyle", ROOT / "styles/paper.mplstyle"],
    "slides": [ROOT / "styles/base.mplstyle", ROOT / "styles/slides.mplstyle"],
    "latex_usetex": [
        ROOT / "styles/base.mplstyle",
        ROOT / "styles/paper.mplstyle",
        ROOT / "styles/latex_usetex.mplstyle",
    ],
    "latex_paper": [ROOT / "latex_paper.mplstyle"],
}

for name, styles in CONFIGS.items():
    for style in styles:
        assert style.exists(), f"Missing style file: {style}"

    with plt.style.context([*styles, *PALETTE_RC]):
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
