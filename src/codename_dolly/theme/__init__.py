import importlib.resources
import re
from pathlib import Path

from textual.theme import Theme

_COMMENT_RE = re.compile(r"/\*.*?\*/", re.DOTALL)
_VAR_DECL_RE = re.compile(r"(--[a-zA-Z0-9-]+)\s*:\s*([^;]+);")
_VAR_REF_RE = re.compile(r"^var\(\s*(--[a-zA-Z0-9-]+)\s*\)$")


def _resolve_value(tokens: dict[str, str], value: str) -> str:
    match = _VAR_REF_RE.match(value.strip())
    if match:
        return _resolve_value(tokens, tokens[match.group(1)])
    return value.strip()


def parse_color_tokens(css: str) -> dict[str, str]:
    """Parse CSS custom properties (--name: value;) from a tokens.css string."""
    cleaned = _COMMENT_RE.sub("", css)
    raw = {
        match.group(1): match.group(2).strip()
        for match in _VAR_DECL_RE.finditer(cleaned)
    }
    return {name: _resolve_value(raw, value) for name, value in raw.items()}


def load_color_tokens(tokens_path: Path | None = None) -> dict[str, str]:
    """Load color tokens from the packaged tokens.css or an explicit path."""
    if tokens_path is not None:
        return parse_color_tokens(tokens_path.read_text(encoding="utf-8"))
    resource = importlib.resources.files("codename_dolly.theme") / "tokens.css"
    return parse_color_tokens(resource.read_text(encoding="utf-8"))


def build_theme(tokens_path: Path | None = None) -> Theme:
    """Build the Standing Dwarf Textual theme from tokens.css."""
    tokens = load_color_tokens(tokens_path)
    accent = tokens["--sd-accent"]
    return Theme(
        name="standing-dwarf",
        primary=accent,
        secondary=tokens["--sd-dark-muted"],
        accent=accent,
        foreground=tokens["--sd-dark-foreground"],
        background=tokens["--sd-dark-background"],
        surface=tokens["--sd-dark-surface"],
        panel=tokens["--sd-dark-surface"],
        warning=tokens["--sd-warning"],
        success=tokens["--sd-success"],
        error=accent,
        dark=True,
    )


STANDING_DWARF_THEME = build_theme()

__all__ = [
    "STANDING_DWARF_THEME",
    "build_theme",
    "load_color_tokens",
    "parse_color_tokens",
]
