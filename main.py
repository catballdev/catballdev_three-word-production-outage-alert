"""Emit the production outage alert entry from line.txt into entry.txt.

Reads line.txt beside this script and writes an identical world-readable
entry.txt to MAKEFUN_OUTPUT_DIR (or /output when unset).
"""

import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """Return the target directory from MAKEFUN_OUTPUT_DIR or default /output."""
    # Fall back to /output when MAKEFUN_OUTPUT_DIR is unset or empty.
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    """Copy line.txt verbatim to entry.txt in the configured output directory."""
    # Resolve relative to this script because the grader runs from another cwd.
    source_path = Path(__file__).resolve().parent / "line.txt"
    entry_bytes = source_path.read_bytes()

    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)

    output_path = output_dir / "entry.txt"
    output_path.write_bytes(entry_bytes)
    # Ensure world-readable permissions regardless of the runner's umask.
    output_path.chmod(0o644)


if __name__ == "__main__":
    main()
