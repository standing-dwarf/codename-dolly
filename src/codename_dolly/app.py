import sys
from typing import TextIO

from textual.app import App
from textual.binding import ActiveBinding, Binding
from textual.screen import Screen

from codename_dolly.theme import STANDING_DWARF_THEME

SHELL_CSS = """
Screen {
    border: round $surface-lighten-2;
}
#content {
    padding: 1 2;
}
.heading {
    text-style: bold;
    color: $accent;
    margin-top: 1;
}
.notice {
    text-style: bold;
    color: $warning;
    margin-top: 1;
}
"""


def require_tty(
    command: str,
    *,
    stdin: TextIO | None = None,
    stdout: TextIO | None = None,
) -> None:
    """Raise OSError if stdin or stdout is not an interactive terminal."""
    in_stream = stdin if stdin is not None else sys.stdin
    out_stream = stdout if stdout is not None else sys.stdout
    if not in_stream.isatty() or not out_stream.isatty():
        raise OSError(f"{command} requires an interactive terminal")


def sanitize_text(text: str) -> str:
    """Strip non-printable control characters while keeping newlines and tabs."""
    return "".join(ch if ch in "\n\t" or ch.isprintable() else "" for ch in text)


def format_border_title(*parts: str) -> str:
    """Join non-empty title parts with middle-dot separators."""
    return " · ".join(part for part in parts if part)


class FramedScreen(Screen[None]):
    """Default screen that keeps footer bindings in app declaration order."""

    @property
    def active_bindings(self) -> dict[str, ActiveBinding]:
        bindings = super().active_bindings
        order = {
            binding.key: index
            for index, binding in enumerate(type(self.app).BINDINGS)
            if isinstance(binding, Binding)
        }
        return dict(
            sorted(
                bindings.items(),
                key=lambda item: order.get(item[0], len(order)),
            )
        )


class FramedApp(App[None]):
    """Base Textual app with shared frame styling and title helper."""

    ENABLE_COMMAND_PALETTE = False
    DEFAULT_CSS = SHELL_CSS

    def __init__(self) -> None:
        super().__init__()
        self.register_theme(STANDING_DWARF_THEME)
        self.theme = STANDING_DWARF_THEME.name

    def get_default_screen(self) -> Screen[None]:
        return FramedScreen(id="_default")

    def set_frame_title(self, *parts: str) -> None:
        self.screen.border_title = format_border_title(*parts)
