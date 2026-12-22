"""One late-reply excuse: Leo, we convicted lunch."""

import os

LINE = (
    "Leo, your text buzzed at 9:41 in jury duty, the judge "
    "read 'guilty?' and we convicted lunch."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    assert LINE.count(".") == 1
    assert LINE.startswith("Leo,")
    assert "at 9:41" in LINE and "jury duty" in LINE
    assert LINE.endswith("convicted lunch.")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
