import os

TEXT = (
    "Ho ho ho — your letter said 'pony,' the elves' scanner read "
    "'phony,' and after last year's glitter incident, the Nice List "
    "only clears you for the fake one."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 200, len(TEXT)
    assert "\n" not in TEXT
    for marker in ("Ho ho ho", "pony", "phony", "Nice List"):
        assert marker in TEXT, marker
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT + "\n")


if __name__ == "__main__":
    main()
