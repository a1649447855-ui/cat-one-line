"""One Line Only: Your Cat's Honest Review of You.

Writes /output/entry.txt: one line, at most 120 characters, the honest
review a cat would give its human, covering the food service, the closed
doors, the laptop that is now a bed, and the 3am zoomies policy.

Standard library only, deterministic, no network.
"""
import os

ENTRY = (
    "Food: five stars. Doors: locked. My laptop-bed: typed on. "
    "Yet he acts shocked when I run 3am zoomies across his chest."
)


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    assert 1 <= len(ENTRY) <= 120, len(ENTRY)
    assert ENTRY.strip()
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
