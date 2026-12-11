"""BTC Tomorrow: The Sharpest One-Line Call."""

from os import environ
from pathlib import Path


ENTRY = (
    "BTC/USD closes lower at $45,520 tomorrow (Dec 12, 2026 UTC) "
    "as a break of Friday's $45,649 low triggers stop-loss selling."
)


def write_entry() -> None:
    """Write the fixed call into the configured output directory."""
    output_dir = Path(environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    write_entry()
