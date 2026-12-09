from textual.widgets import Static

from codename_dolly.app import sanitize_text


class Toast(Static):
    """Outlined status toast with neutral, passed, and failed states."""

    DEFAULT_CSS = """
    Toast {
        border-left: outer $warning;
        background: transparent;
        padding-left: 1;
        margin-top: 1;
        height: auto;
    }
    Toast.passed {
        border-left: outer $success;
    }
    Toast.failed {
        border-left: outer $error;
    }
    """

    def __init__(
        self,
        *,
        title: str | None = None,
        id: str | None = None,
        classes: str | None = None,
    ) -> None:
        super().__init__(id=id, classes=classes, markup=False)
        if title is not None:
            self.border_title = title

    def set_status(self, state: bool | None, text: str) -> None:
        """Update the toast state class and sanitized message text."""
        self.set_class(state is True, "passed")
        self.set_class(state is False, "failed")
        self.update(sanitize_text(text))
