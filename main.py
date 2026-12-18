import os
from pathlib import Path

MESSAGE = "Motion carried unanimously: whoever replies next organises it, pays for it, and explains it to Mum over Sunday lunch."


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    entry = out_dir / "entry.txt"
    entry.write_text(MESSAGE + "\n", encoding="utf-8")
    os.chmod(entry, 0o644)


if __name__ == "__main__":
    main()
