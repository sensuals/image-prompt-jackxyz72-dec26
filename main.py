"""Write the two-line image-prompt entry to /output/entry.txt."""

import os

PROMPT = (
    "35mm photo, [subject] at eye level beside a window, "
    "low sun from left, pale wall behind, rain flecks on the glass"
)


DETAIL = "rain flecks on glass"

BANNED = ("stunning", "beautiful", "realistic", "highly detailed", "8k", "masterpiece")


def entry_text() -> str:
    text = PROMPT + "\n" + DETAIL
    assert 1 <= len(text) <= 140, len(text)
    assert text.count("\n") == 1
    assert not any(word in text.lower() for word in BANNED)
    return text


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(entry_text())


if __name__ == "__main__":
    main()
