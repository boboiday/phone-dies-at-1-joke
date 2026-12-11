from pathlib import Path

LINE = (
    "At 1% I whispered 'stay with me' to my phone — then realised I was "
    "its life support and sprinted for the charger like I was dying."
)


def main() -> None:
    if not 1 <= len(LINE) <= 140:
        raise SystemExit(
            f"Refusing to ship: this joke weighs {len(LINE)} characters, "
            "outside the 1-140 window the contest allows."
        )
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
