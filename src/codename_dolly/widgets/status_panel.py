from textual.widgets import Static

from codename_dolly.app import sanitize_text


class StatusPanel(Static):
    """Left-bordered status panel with neutral, passed, and failed states."""

    DEFAULT_CSS = """
    StatusPanel {
        border-left: outer $warning;
        padding-left: 1;
        margin-top: 1;
    }
    StatusPanel.passed {
        border-left: outer $success;
    }
    StatusPanel.failed {
        border-left: outer $error;
    }
    """

    def __init__(self, *, id: str | None = None, classes: str | None = None) -> None:
        super().__init__(id=id, classes=classes, markup=False)

    def set_status(self, state: bool | None, text: str) -> None:
        self.set_class(state is True, "passed")
        self.set_class(state is False, "failed")
        self.update(sanitize_text(text))
