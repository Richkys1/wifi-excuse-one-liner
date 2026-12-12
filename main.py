"""Write the router's one-line excuse for dropping the connection."""

import os

EXCUSE = (
    "In my defense, I was carrying 38 devices, the microwave was "
    "screaming on my channel, and you called me 'the slow one' "
    "— so I blinked orange and quit."
)


def check(line: str) -> str:
    """Gate guard: exactly one line, 1-200 characters, not blank."""
    assert "\n" not in line, "excuse must stay on one line"
    assert 1 <= len(line) <= 200, f"excuse is {len(line)} chars, cap is 200"
    assert line.strip(), "excuse must not be blank"
    return line


def main() -> None:
    line = check(EXCUSE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(f"wrote {len(line)}-char excuse to entry.txt")


if __name__ == "__main__":
    main()
