import argparse
import urllib.request
from pathlib import Path

from codename_dolly.theme import parse_color_tokens

REPO_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_SOURCE = (
    "https://raw.githubusercontent.com/"
    "standing-dwarf/standing-dwarf.github.io/main/assets/css/tokens.css"
)
DEFAULT_DEST = REPO_ROOT / "src" / "codename_dolly" / "theme" / "tokens.css"

_REQUIRED_TOKENS = (
    "--sd-accent",
    "--sd-warning",
    "--sd-success",
    "--sd-dark-background",
    "--sd-dark-surface",
    "--sd-dark-foreground",
    "--sd-dark-muted",
)


def _validate_tokens(css: str) -> None:
    """Validate that CSS contains all required --sd-* custom properties."""
    tokens = parse_color_tokens(css)
    missing = [name for name in _REQUIRED_TOKENS if not tokens.get(name)]
    if missing:
        raise ValueError(f"Missing required CSS tokens: {', '.join(missing)}")


def _read_source(source: str) -> str:
    if source.startswith(("http://", "https://")):
        with urllib.request.urlopen(source, timeout=15) as response:
            return response.read().decode("utf-8")
    return Path(source).read_text(encoding="utf-8")


def sync_tokens(source: str = DEFAULT_SOURCE, dest: Path = DEFAULT_DEST) -> Path:
    """Fetch, validate, and write tokens.css to dest."""
    css = _read_source(source)
    _validate_tokens(css)
    dest.parent.mkdir(parents=True, exist_ok=True)
    normalized = css if css.endswith("\n") else css + "\n"
    dest.write_text(normalized, encoding="utf-8")
    return dest


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Sync tokens.css from standing-dwarf.github.io"
    )
    parser.add_argument("--source", default=DEFAULT_SOURCE, help="URL or file path")
    parser.add_argument("--dest", type=Path, default=DEFAULT_DEST, help="Output path")
    args = parser.parse_args()
    written = sync_tokens(source=args.source, dest=args.dest)
    print(written)


if __name__ == "__main__":
    main()
