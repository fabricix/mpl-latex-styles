"""Utilidades para gestionar y componer estilos de Matplotlib."""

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
    """Devuelve la lista ordenada de archivos ``.mplstyle`` a componer."""
    if target not in TARGETS:
        valid = ", ".join(TARGETS)
        raise ValueError(f"Estilo '{target}' no válido. Opciones: {valid}.")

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
        raise FileNotFoundError(f"No se encontraron los estilos: {', '.join(missing)}")

    return paths


def apply_style(
    target: str = "paper",
    *,
    usetex: bool = False,
    extra: Sequence[str | Path] = (),
) -> None:
    """Aplica de forma global los estilos compuestos para el destino indicado."""
    plt.style.use(resolve_styles(target, usetex=usetex, extra=extra))


def style_context(
    target: str = "paper",
    *,
    usetex: bool = False,
    extra: Sequence[str | Path] = (),
):
    """Context manager que aplica el estilo solo dentro del bloque ``with``."""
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
    """Crea ``(fig, ax)`` bajo el estilo elegido.

    Para que etiquetas, leyendas y ``savefig`` también hereden el estilo,
    llama ``apply_style(...)`` o envuelve todo el bloque con ``style_context(...)``.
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
    """Guarda ``fig`` en los formatos indicados y devuelve las rutas generadas."""
    base = Path(output_path)
    base.parent.mkdir(parents=True, exist_ok=True)
    saved: list[Path] = []
    for fmt in formats:
        ext = fmt.lstrip(".")
        dest = base.with_suffix(f".{ext}")
        fig.savefig(dest, **savefig_kwargs)
        saved.append(dest)
    return saved
