"""Write the entry line to /output/entry.txt (and print it). Stdlib only."""

from pathlib import Path

# The one-line entry, exactly as the house judge reads it.
ENTRY = "I didn't drop your call; I promoted it to a buffering experience so you could appreciate the silence."


def main() -> None:
    try:
        out = Path("/output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        out = Path("output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
