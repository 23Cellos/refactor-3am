import os
from pathlib import Path

LINE = (
    "refactor: consolidated twelve helpers into one beautiful helper "
    "that all twelve bugs now proudly share."
)


def write_entry(output_dir: Path, text: str) -> None:
    tmp = output_dir / ".entry.txt.tmp"
    tmp.write_text(text, encoding="utf-8")
    os.chmod(tmp, 0o644)
    tmp.replace(output_dir / "entry.txt")
    os.chmod(output_dir / "entry.txt", 0o644)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    write_entry(output_dir, LINE)


if __name__ == "__main__":
    main()
