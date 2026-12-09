from textual.containers import Vertical
from textual.widget import Widget


class Panel(Vertical):
    """Generic themed container with a rounded outline and top border title."""

    DEFAULT_CSS = """
    Panel {
        border: round $surface-lighten-2;
        border-title-color: $secondary;
        background: transparent;
        padding: 0 1;
        height: auto;
    }
    Panel:focus-within,
    Panel:focus {
        border: round $accent;
        border-title-color: $accent;
    }
    Panel > *,
    Panel > *:focus,
    Panel > DataTable,
    Panel > DataTable:focus,
    Panel > Markdown,
    Panel > Markdown:focus,
    Panel > OptionList,
    Panel > OptionList:focus,
    Panel > TextArea,
    Panel > TextArea:focus {
        border: none;
        background: transparent;
    }
    """

    def __init__(
        self,
        *children: Widget,
        title: str | None = None,
        id: str | None = None,
        classes: str | None = None,
    ) -> None:
        super().__init__(*children, id=id, classes=classes)
        if title is not None:
            self.border_title = title
