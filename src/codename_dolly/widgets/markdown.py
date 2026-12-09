from textual.widgets import Markdown as _BaseMarkdown


class Markdown(_BaseMarkdown):
    """Markdown display widget with transparent background and no inner border."""

    DEFAULT_CSS = """
    Markdown {
        height: 1fr;
        border: none;
        background: transparent;
    }
    Markdown:focus {
        border: none;
        background: transparent;
    }
    """

    def __init__(
        self,
        markdown: str = "",
        *,
        id: str | None = None,
        classes: str | None = None,
    ) -> None:
        super().__init__(markdown, id=id, classes=classes)

    def set_text(self, text: str) -> None:
        """Replace the rendered markdown content."""
        self.update(text)
