"""Utilities for managing and composing Matplotlib stylesheets."""

from __future__ import annotations

from pathlib import Path
from typing import Iterable, Sequence

import matplotlib as mpl
import matplotlib.pyplot as plt
from cycler import cycler
from matplotlib.figure import Figure

STYLES_DIR = Path(__file__).resolve().parent
TARGETS = ("base", "paper", "slides", "latex_paper")
_STANDALONE_TARGETS = frozenset({"base", "latex_paper"})

PALETTES: dict[str, list[str]] = {
    "default": [
        "#004488", "#BB5566", "#DDAA33", "#009988", "#EE7733",
        "#33BBEE", "#AA3377", "#228833", "#774422", "#555555",
    ],
    "bright": ["#4477AA", "#EE6677", "#228833", "#CCBB44", "#66CCEE", "#AA3377", "#BBBBBB"],
    "vibrant": ["#EE7733", "#0077BB", "#33BBEE", "#EE3377", "#CC3311", "#009988", "#BBBBBB"],
    "muted": ["#332288", "#88CCEE", "#44AA99", "#117733", "#999933", "#DDCC77", "#CC6677", "#882255", "#AA4499"],
    "tab20": [mpl.colors.to_hex(c) for c in mpl.colormaps["tab20"].colors],
    "grayscale": ["#000000", "#555555", "#888888", "#BBBBBB"],
}


def _normalize_color(color: str) -> str:
    """Prepend '#' to bare 6-digit hex strings so both forms are accepted."""
    if len(color) == 6 and all(ch in "0123456789abcdefABCDEF" for ch in color):
        return f"#{color}"
    return color


def palette_rc(palette: str | Sequence[str]) -> dict[str, object]:
    """Build an ``rcParams`` dict overriding ``axes.prop_cycle``.

    ``palette`` may be a preset name from ``PALETTES`` or a sequence of colors
    (named colors or hex strings, with or without leading ``#``).
    """
    if isinstance(palette, str):
        if palette not in PALETTES:
            valid = ", ".join(PALETTES)
            raise ValueError(f"Unknown palette '{palette}'. Options: {valid}.")
        colors = PALETTES[palette]
    else:
        colors = [_normalize_color(c) for c in palette]
        if not colors:
            raise ValueError("Custom palette must contain at least one color.")
    return {"axes.prop_cycle": cycler(color=colors)}


def _build_style_spec(
    target: str,
    *,
    usetex: bool = False,
    palette: str | Sequence[str] | None = None,
    extra: Sequence[str | Path] = (),
) -> list[Path | dict[str, object]]:
    """Combine style file paths with an optional palette override dict."""
    spec: list[Path | dict[str, object]] = list(
        resolve_styles(target, usetex=usetex, extra=extra)
    )
    if palette is not None:
        spec.append(palette_rc(palette))
    return spec


def resolve_styles(
    target: str = "paper",
    *,
    usetex: bool = False,
    extra: Sequence[str | Path] = (),
) -> list[Path]:
    """Return the ordered list of ``.mplstyle`` files to compose."""
    if target not in TARGETS:
        valid = ", ".join(TARGETS)
        raise ValueError(f"Invalid style target '{target}'. Options: {valid}.")

    if target in _STANDALONE_TARGETS:
        paths = [STYLES_DIR / f"{target}.mplstyle"]
    else:
        paths = [
            STYLES_DIR / "base.mplstyle",
            STYLES_DIR / f"{target}.mplstyle",
        ]

    if usetex:
        paths.append(STYLES_DIR / "latex_usetex.mplstyle")

    for item in extra:
        candidate = Path(item)
        if not candidate.exists():
            candidate = STYLES_DIR / f"{item}.mplstyle"
        paths.append(candidate)

    missing = [str(p) for p in paths if not p.is_file()]
    if missing:
        raise FileNotFoundError(f"Style files not found: {', '.join(missing)}")

    return paths


def apply_style(
    target: str = "paper",
    *,
    usetex: bool = False,
    palette: str | Sequence[str] | None = None,
    extra: Sequence[str | Path] = (),
) -> None:
    """Globally apply the composed styles for the given target."""
    plt.style.use(_build_style_spec(target, usetex=usetex, palette=palette, extra=extra))


def style_context(
    target: str = "paper",
    *,
    usetex: bool = False,
    palette: str | Sequence[str] | None = None,
    extra: Sequence[str | Path] = (),
):
    """Context manager applying the style only inside the ``with`` block."""
    return plt.style.context(
        _build_style_spec(target, usetex=usetex, palette=palette, extra=extra)
    )


def create_figure(
    target: str = "paper",
    *,
    usetex: bool = False,
    palette: str | Sequence[str] | None = None,
    extra: Sequence[str | Path] = (),
    nrows: int = 1,
    ncols: int = 1,
    **subplots_kwargs,
) -> tuple[Figure, object]:
    """Create ``(fig, ax)`` using the chosen style.

    To make labels, legends, and ``savefig`` inherit the style as well,
    call ``apply_style(...)`` or wrap the full block in ``style_context(...)``.
    """
    with style_context(target, usetex=usetex, palette=palette, extra=extra):
        return plt.subplots(nrows=nrows, ncols=ncols, **subplots_kwargs)


def save_figure(
    fig: Figure,
    output_path: str | Path,
    *,
    formats: Iterable[str] = ("pdf", "png"),
    **savefig_kwargs,
) -> list[Path]:
    """Save ``fig`` in the requested formats and return the generated paths."""
    base = Path(output_path)
    base.parent.mkdir(parents=True, exist_ok=True)
    saved: list[Path] = []
    for fmt in formats:
        ext = fmt.lstrip(".")
        dest = base.with_suffix(f".{ext}")
        fig.savefig(dest, **savefig_kwargs)
        saved.append(dest)
    return saved
