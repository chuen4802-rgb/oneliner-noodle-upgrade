"""One Packet, One Genius Upgrade.

Writes one vivid sentence to /output/entry.txt: the single best real-world
upgrade that turns a packet of instant noodles into a restaurant-grade bowl.

The upgrade: finish the noodles in the pan, browning butter until nutty and
emulsifying the seasoning with a splash of the noodles' own starchy cooking
water, so the broth tightens into a golden, glossy sauce that clings to
every strand. Brown butter (beurre noisette) plus mantecatura with starchy
water are both real chef techniques; keeping the cooking water instead of
throwing it away is the part most home cooks never think of.
"""

import os

ENTRY = (
    "Brown butter until nutty, toss the drained noodles with the seasoning "
    "and a splash of their starchy water, and reduce it to a golden, glossy "
    "sauce that clings to every strand."
)


def main() -> None:
    # Gate self-check (mirrors the sealed scorer): one sentence, UTF-8 text
    # of 1 to 180 characters, not only white space.
    text = ENTRY.strip()
    assert 1 <= len(text) <= 180, f"entry is {len(text)} chars, must be 1-180"
    assert text and not text.isspace()
    assert text.count(".") == 1 and text.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
