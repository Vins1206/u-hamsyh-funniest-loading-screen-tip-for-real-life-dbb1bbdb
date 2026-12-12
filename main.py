"""Write one loading-screen tip for surviving everyday adult life."""

import os

TIP = (
    "Tip: Never fight a fitted sheet alone after midnight; "
    "its fourth corner respawns every time you equip the third."
)


def main() -> None:
    # Gate: one sentence, at most 25 words, 1-160 UTF-8 characters.
    assert 1 <= len(TIP) <= 160, len(TIP)
    assert len(TIP.split()) <= 25, len(TIP.split())
    assert TIP.endswith(".") and TIP.count(".") == 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TIP)


if __name__ == "__main__":
    main()
