# SPDX-License-Identifier: MIT
"""Write an original inspired-by Libre perfume recipe to /output/entry.txt."""

import os

ENTRY = """Lavender Liberty, original inspired-by perfume (30 g bottle, all grams)
Top: mandarin oil 0.90, blackcurrant bud absolute 0.30, petitgrain oil 0.50
Heart: lavender oil 1.20, orange blossom absolute 0.60, jasmine absolute 0.40
Base: musk accord 0.40, vanilla absolute 0.30, cedarwood oil 0.10, ambergris accord (ambroxan) 0.10
Perfumer's alcohol 25.20. Total 30.00 g.
1. Weigh alcohol into a clean 30 ml spray bottle (0.01 g scale).
2. Add base, heart, top, taring each time; cap, roll gently 1 minute.
3. Macerate cool/dark 14 days, rolling daily 7 days; rest 2 days, then spray.
Tart blackcurrant/mandarin sparkle over clean lavender; orange blossom/jasmine soften it; musk, vanilla, cedar, ambergris dry down warm, polished.
Patch test inner elbow 24 hours; skip if irritated. Keep from flames.
"""


def main() -> None:
    assert 1 <= len(ENTRY) <= 800, len(ENTRY)
    assert ENTRY.strip()
    for word in ("lavender", "mandarin", "blackcurrant", "petitgrain",
                 "orange blossom", "jasmine", "musk", "vanilla", "cedar",
                 "ambergris", "patch test"):
        assert word in ENTRY.lower()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
