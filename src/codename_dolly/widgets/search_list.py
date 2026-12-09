from textual.app import ComposeResult
from textual.containers import Vertical
from textual.widgets import Input, OptionList


class SearchInput(Input):
    """Compact, vertically centered search input with rounded outline and optional title."""

    DEFAULT_CSS = """
    SearchInput {
        height: 3;
        border: round $surface-lighten-2;
        border-title-color: $secondary;
        background: transparent;
        padding: 0 1;
    }
    SearchInput:focus {
        border: round $accent;
        border-title-color: $accent;
    }
    """

    def __init__(
        self,
        *,
        placeholder: str = "Search...",
        title: str | None = None,
        id: str | None = None,
        classes: str | None = None,
    ) -> None:
        super().__init__(placeholder=placeholder, id=id, classes=classes)
        if title is not None:
            self.border_title = title


class SearchList(Vertical):
    """Vertical container pairing a search input with a full-height option list."""

    DEFAULT_CSS = """
    SearchList > SearchInput {
        margin-bottom: 1;
    }
    SearchList > OptionList,
    SearchList > OptionList:focus {
        height: 1fr;
        border: none;
        background: transparent;
    }
    """

    def __init__(
        self,
        *,
        placeholder: str = "Search...",
        search_title: str | None = None,
        input_id: str = "search",
        list_id: str = "items",
        id: str | None = None,
        classes: str | None = None,
    ) -> None:
        super().__init__(id=id, classes=classes)
        self._placeholder = placeholder
        self._search_title = search_title
        self._input_id = input_id
        self._list_id = list_id

    def compose(self) -> ComposeResult:
        yield SearchInput(
            placeholder=self._placeholder,
            title=self._search_title,
            id=self._input_id,
        )
        yield OptionList(id=self._list_id)

    @property
    def search_input(self) -> SearchInput:
        return self.query_one(f"#{self._input_id}", SearchInput)

    @property
    def option_list(self) -> OptionList:
        return self.query_one(f"#{self._list_id}", OptionList)

    def set_options(self, items: list[str]) -> None:
        option_list = self.option_list
        option_list.clear_options()
        option_list.add_options(items)
        if items:
            option_list.highlighted = 0
