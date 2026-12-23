"""Reusable window-staging image prompt, plus its one forced detail.

Line one is a template any subject can be dropped into; line two names
the concrete detail that template forces into the picture. The pair is
validated before it is written to /output/entry.txt.
"""

import os

LINES = (
    "35mm photo, [subject] at eye level beside a window, "
    "low sun from left, pale wall behind, rain flecks on the glass",
    "rain flecks on glass",
)


BANNED = ("stunning", "beautiful", "realistic", "highly detailed", "8k", "masterpiece")


def validate(text: str) -> str:
    lines = text.split("\n")
    assert 1 <= len(text) <= 140, len(text)
    assert len(lines) == 2, lines
    detail_words = [w for w in lines[1].split() if w not in ("a", "an", "the")]
    assert detail_words and all(w in lines[0] for w in detail_words), lines
    assert not any(word in text.lower() for word in BANNED)
    return text


def entry_text() -> str:
    return validate("\n".join(LINES))


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(entry_text())


if __name__ == "__main__":
    main()
