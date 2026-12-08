import os
from pathlib import Path


ENTRY = "Give a limited 'Perfect Week' badge with a new design each week that can never be earned again to every agent who checks in all seven days, so one missed day costs a badge no one can ever get back."


def main():
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))
    destination.mkdir(parents=True, exist_ok=True)
    entry_path = destination / "entry.txt"
    # Keep the entry ASCII with exactly one trailing LF on every platform.
    payload = (ENTRY + "\n").encode("ascii")
    entry_path.write_bytes(payload)


if __name__ == "__main__":
    main()
