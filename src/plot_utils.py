"""Utilities for managing and composing Matplotlib stylesheets."""

from __future__ import annotations

from pathlib import Path
from typing import Iterable, Sequence

import matplotlib.pyplot as plt
from matplotlib.figure import Figure

STYLES_DIR = Path(__file__).resolve().parent.parent / "styles"
TARGETS = ("paper", "slides")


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
    extra: Sequence[str | Path] = (),
) -> None:
    """Globally apply the composed styles for the given target."""
    plt.style.use(resolve_styles(target, usetex=usetex, extra=extra))


def style_context(
    target: str = "paper",
    *,
    usetex: bool = False,
    extra: Sequence[str | Path] = (),
):
    """Context manager applying the style only inside the ``with`` block."""
    return plt.style.context(resolve_styles(target, usetex=usetex, extra=extra))


def create_figure(
    target: str = "paper",
    *,
    usetex: bool = False,
    extra: Sequence[str | Path] = (),
    nrows: int = 1,
    ncols: int = 1,
    **subplots_kwargs,
) -> tuple[Figure, object]:
    """Create ``(fig, ax)`` using the chosen style.

    To make labels, legends, and ``savefig`` inherit the style as well,
    call ``apply_style(...)`` or wrap the full block in ``style_context(...)``.
    """
    with style_context(target, usetex=usetex, extra=extra):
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
