import os

# One line, in the phone's own voice: funny, and true.
LINE = "You named me 'smart,' then ask me for directions to a place you've been to 40 times while I'm at 2% battery."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    with open("/output/entry.txt", "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == LINE, "entry.txt must contain exactly the line"
    assert not written.endswith("\n"), "entry.txt must have no trailing newline"
    assert len(LINE) <= 160, "line must be at most 160 characters"


if __name__ == "__main__":
    main()
