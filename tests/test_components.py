import io
import tempfile
import unittest
from pathlib import Path

from textual.app import ComposeResult
from textual.binding import Binding
from textual.widgets import Footer, Input, OptionList
from textual.widgets._footer import FooterKey

from codename_dolly.app import FramedApp, require_tty, sanitize_text
from codename_dolly.theme import build_theme
from codename_dolly.widgets.markdown import Markdown
from codename_dolly.widgets.panel import Panel
from codename_dolly.widgets.search_list import SearchInput, SearchList
from codename_dolly.widgets.status_panel import StatusPanel
from codename_dolly.widgets.text_area import TextArea
from codename_dolly.widgets.toast import Toast


class _FakeStream(io.StringIO):
    def __init__(self, tty: bool) -> None:
        super().__init__()
        self._tty = tty

    def isatty(self) -> bool:
        return self._tty


class _DemoApp(FramedApp):
    BINDINGS = [
        Binding("ctrl+a", "noop", "Add", priority=True),
        Binding("ctrl+s", "focus_search", "Search", priority=True),
        Binding("ctrl+q", "quit", "Quit", priority=True),
    ]

    def compose(self) -> ComposeResult:
        yield SearchList(
            id="content",
            input_id="search",
            list_id="items",
            search_title="Automations",
        )
        with Panel(title="Tasks", id="tasks"):
            yield StatusPanel(id="panel")
        yield TextArea(id="editor")
        yield Markdown(id="preview")
        yield Toast(title="Status", id="toast")
        yield Footer()

    def on_mount(self) -> None:
        self.set_frame_title("demo", "view", "2 items")
        self.query_one("#content", SearchList).set_options(["alpha", "beta"])
        self.query_one("#items", OptionList).focus()

    def action_noop(self) -> None:
        pass

    def action_focus_search(self) -> None:
        self.query_one("#search", Input).focus()


class TestTextualComponents(unittest.IsolatedAsyncioTestCase):
    def test_require_tty(self) -> None:
        require_tty("demo", stdin=_FakeStream(True), stdout=_FakeStream(True))
        with self.assertRaisesRegex(OSError, "requires an interactive terminal"):
            require_tty("demo", stdin=_FakeStream(False), stdout=_FakeStream(True))

    def test_sanitize_text(self) -> None:
        self.assertEqual(sanitize_text("ok\x1b[31m\n\t!"), "ok[31m\n\t!")

    def test_build_theme_reads_tokens_file(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tokens_path = Path(tmp) / "tokens.css"
            tokens_path.write_text(
                ":root {\n"
                "  --sd-accent: #123456;\n"
                "  --sd-warning: #abcdef;\n"
                "  --sd-success: #654321;\n"
                "  --sd-dark-background: #010101;\n"
                "  --sd-dark-surface: #202020;\n"
                "  --sd-dark-foreground: #fefefe;\n"
                "  --sd-dark-muted: #808080;\n"
                "}\n",
                encoding="utf-8",
            )
            theme = build_theme(tokens_path)
            self.assertEqual(theme.name, "standing-dwarf")
            self.assertEqual(theme.primary, "#123456")
            self.assertEqual(theme.background, "#010101")
            self.assertEqual(theme.surface, "#202020")
            self.assertEqual(theme.warning, "#abcdef")
            self.assertEqual(theme.success, "#654321")

    async def test_framed_app_search_list_and_status_panel(self) -> None:
        app = _DemoApp()
        async with app.run_test(size=(80, 24)) as pilot:
            await pilot.pause()
            self.assertFalse(app.ENABLE_COMMAND_PALETTE)
            self.assertEqual(app.theme, "standing-dwarf")
            self.assertEqual(app.theme_variables["background"], "#181818")
            self.assertEqual(app.theme_variables["surface"], "#242424")
            self.assertEqual(app.theme_variables["foreground"], "#F5F5F5")
            self.assertIn(
                app.theme_variables["primary"].lower(), ("#e74c3c", "#e64c3c")
            )
            self.assertEqual(app.screen.border_title, "demo · view · 2 items")

            footer = app.query_one(Footer)
            keys = [
                k.key
                for k in footer.query(FooterKey)
                if not k.has_class("-command-palette")
            ]
            self.assertEqual(keys, ["ctrl+a", "ctrl+s", "ctrl+q"])

            search_input = app.query_one("#search", SearchInput)
            self.assertEqual(search_input.border_title, "Automations")
            self.assertEqual(search_input.outer_size.height, 3)
            self.assertEqual(search_input.size.height, 1)

            tasks_panel = app.query_one("#tasks", Panel)
            self.assertEqual(tasks_panel.border_title, "Tasks")

            await pilot.press("ctrl+s")
            self.assertEqual(app.focused, search_input)
            keys_after = [
                k.key
                for k in footer.query(FooterKey)
                if not k.has_class("-command-palette")
            ]
            self.assertEqual(keys_after, ["ctrl+a", "ctrl+s", "ctrl+q"])

            panel = app.query_one("#panel", StatusPanel)
            panel.set_status(True, "passed\x1b")
            self.assertTrue(panel.has_class("passed"))
            self.assertFalse(panel.has_class("failed"))
            self.assertEqual(str(panel.render()), "passed")

            panel.set_status(False, "failed")
            self.assertFalse(panel.has_class("passed"))
            self.assertTrue(panel.has_class("failed"))

            editor = app.query_one("#editor", TextArea)
            editor.set_text("hello\nworld", read_only=True)
            self.assertEqual(editor.text, "hello\nworld")
            self.assertTrue(editor.read_only)

            preview = app.query_one("#preview", Markdown)
            preview.set_text("# Title")
            await pilot.pause()
            self.assertEqual(preview.styles.border_top[0], "")
            self.assertEqual(preview.source, "# Title")

            toast = app.query_one("#toast", Toast)
            self.assertEqual(toast.border_title, "Status")
            toast.set_status(True, "ok\x1b")
            self.assertTrue(toast.has_class("passed"))
            self.assertEqual(str(toast.render()), "ok")
            toast.set_status(False, "err")
            self.assertTrue(toast.has_class("failed"))
