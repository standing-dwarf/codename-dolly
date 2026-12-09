import tempfile
import unittest
from pathlib import Path

from codename_dolly.theme import build_theme, load_color_tokens
from scripts.sync_tokens import DEFAULT_DEST, sync_tokens


class TestSyncTokens(unittest.TestCase):
    def test_packaged_tokens_contains_brand_variables(self) -> None:
        tokens = load_color_tokens()
        self.assertEqual(tokens["--sd-accent"], "#E74C3C")
        self.assertIn("--sd-dark-background", tokens)
        self.assertTrue(DEFAULT_DEST.is_file())

    def test_sync_tokens_from_local_file(self) -> None:
        css = (
            ":root {\n"
            "  --sd-accent: #123456;\n"
            "  --sd-warning: #abcdef;\n"
            "  --sd-success: #654321;\n"
            "  --sd-dark-background: #010101;\n"
            "  --sd-dark-surface: #202020;\n"
            "  --sd-dark-foreground: #fefefe;\n"
            "  --sd-dark-muted: #808080;\n"
            "}\n"
        )
        with tempfile.TemporaryDirectory() as tmp:
            tmp_dir = Path(tmp)
            src = tmp_dir / "source.css"
            dest = tmp_dir / "out" / "tokens.css"
            src.write_text(css, encoding="utf-8")

            written = sync_tokens(source=str(src), dest=dest)
            self.assertEqual(written, dest)
            self.assertEqual(dest.read_text(encoding="utf-8"), css)

            theme = build_theme(dest)
            self.assertEqual(theme.primary, "#123456")
            self.assertEqual(theme.background, "#010101")

    def test_sync_tokens_rejects_missing_keys_without_clobbering(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_dir = Path(tmp)
            src = tmp_dir / "bad.css"
            dest = tmp_dir / "tokens.css"
            src.write_text(":root { --sd-accent: #E74C3C; }\n", encoding="utf-8")
            dest.write_text("keep-me", encoding="utf-8")

            with self.assertRaises(ValueError):
                sync_tokens(source=str(src), dest=dest)

            self.assertEqual(dest.read_text(encoding="utf-8"), "keep-me")


if __name__ == "__main__":
    unittest.main()
