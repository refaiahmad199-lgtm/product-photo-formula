"""Entry: a fill-in e-commerce product-photo prompt formula plus one worked example."""

import os
import sys
from pathlib import Path

# Every slot is reusable: product identity, background, angle, lighting,
# lens, style, quality anchors, and an explicit negative list. The example
# fills each slot with a specific small product so the pattern is copyable.
TEXT = (
    "FORMULA: Photograph [product, color, material, size] centered on "
    "[background/surface], [angle: front/45°/top-down], [lighting: source, "
    "direction, soft/hard], [lens: focal length + aperture], [style: "
    "mood/palette], label tack-sharp, colors true, soft natural shadow, "
    "square crop; avoid [negative: hands, props, glare, blur, distortion].\n"
    "EXAMPLE: Matte sage 350 ml steel tumbler on wet limestone, 45° hero "
    "angle, diffused window light from left, 85 mm f/4, calm spa "
    "minimalism, crisp etched logo; no hands, steam, harsh reflections, "
    "or warped lid."
)


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    entry = out_dir / "entry.txt"
    entry.write_text(TEXT + "\n", encoding="utf-8")
    entry.chmod(0o644)
    print(TEXT)
    return 0


if __name__ == "__main__":
    sys.exit(main())
