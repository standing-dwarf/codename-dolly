from textual.widgets import TextArea as _BaseTextArea


class TextArea(_BaseTextArea):
    """Multi-line text area component with full-height default sizing."""

    DEFAULT_CSS = """
    TextArea {
        height: 1fr;
        border: none;
        background: transparent;
    }
    TextArea:focus {
        border: none;
        background: transparent;
    }
    """

    def __init__(
        self,
        text: str = "",
        *,
        read_only: bool = False,
        soft_wrap: bool = True,
        show_line_numbers: bool = False,
        id: str | None = None,
        classes: str | None = None,
    ) -> None:
        super().__init__(
            text,
            read_only=read_only,
            soft_wrap=soft_wrap,
            show_line_numbers=show_line_numbers,
            id=id,
            classes=classes,
        )

    def set_text(self, text: str, *, read_only: bool | None = None) -> None:
        """Replace the text area contents, optionally updating read-only state."""
        if read_only is not None:
            self.read_only = read_only
        self.load_text(text)
