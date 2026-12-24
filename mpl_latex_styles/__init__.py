"""Matplotlib stylesheets and utilities for publication-ready figures."""

from .plot_utils import (
    PALETTES,
    STYLES_DIR,
    TARGETS,
    apply_style,
    create_figure,
    palette_rc,
    resolve_styles,
    save_figure,
    style_context,
)

__version__ = "0.1.0"

__all__ = [
    "PALETTES",
    "STYLES_DIR",
    "TARGETS",
    "__version__",
    "apply_style",
    "create_figure",
    "palette_rc",
    "resolve_styles",
    "save_figure",
    "style_context",
]
