# codename-dolly

`codename-dolly` is a library for shared Textual components across `standing-dwarf` applications.

## Usage

Install `codename-dolly` in your project and import explicitly from its submodules:

```python
from codename_dolly.app import FramedApp
from codename_dolly.widgets.search_list import SearchList
from codename_dolly.widgets.status_panel import StatusPanel
from codename_dolly.widgets.text_area import TextArea
```

## Quickstart

```python
from textual.app import ComposeResult
from textual.widgets import Footer, Static

from codename_dolly.app import FramedApp
from codename_dolly.widgets.panel import Panel


class ExampleApp(FramedApp):
    BINDINGS = [("q", "quit", "Quit")]

    def compose(self) -> ComposeResult:
        with Panel(title="Hello"):
            yield Static("Welcome to codename-dolly.")
        yield Footer()

    def on_mount(self) -> None:
        self.set_frame_title("Example", "Quickstart")


if __name__ == "__main__":
    ExampleApp().run()
```

## Development

```sh
make setup
make sync-tokens   # pulls assets/css/tokens.css from standing-dwarf.github.io
make test
uv run ruff check src tests scripts
uv run ty check
```
