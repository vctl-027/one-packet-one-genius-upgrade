"""Entry for the make.fun bounty "One Packet, One Genius Upgrade".

Writes one sentence (at most 180 characters) naming the single best
upgrade that turns a packet of instant noodles into a restaurant-grade
bowl, to /output/entry.txt where the sealed scorer reads it.

The upgrade: swap the cooking water for whole milk. The seasoning
melts into a velvety, faintly sweet broth that coats every strand,
the way a ramen bar's tonkotsu clings -- no extra toppings needed.
"""

import os

SENTENCE = (
    "Cook the noodles in whole milk instead of water, simmering gently "
    "as the seasoning melts into a velvety ivory broth that clings, "
    "rich and faintly sweet, to every springy strand."
)


def main() -> None:
    assert 1 <= len(SENTENCE) <= 180, len(SENTENCE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
