"""Fortune Cookie Funnies for Engineers — make.fun entry.

Writes one fortune-cookie line for a software engineer to
/output/entry.txt. Deterministic: the same line every run, so the
sealed gate and the judge always see the same text.
"""

FORTUNE = (
    "You will meet a bug that only appears when someone important "
    "is watching \u2014 it has been waiting for you."
)


def main() -> None:
    import os

    text = FORTUNE.strip()
    assert 1 <= len(text) <= 120, f"fortune is {len(text)} chars, must be 1-120"
    assert "\n" not in text, "fortune must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
