# SPDX-License-Identifier: MIT
"""Write a short Libre-inspired DIY perfume recipe to entry.txt."""

import os
from pathlib import Path

ENTRY = """Libre-Inspired Perfume (one 15g bottle)
Original inspired-by blend, not the proprietary formula.
Top: lavender oil 0.40g, mandarin oil 0.30g, blackcurrant bud absolute 0.10g, petitgrain oil 0.20g.
Heart: lavender absolute 0.30g, orange blossom absolute 0.40g, jasmine absolute 0.20g.
Base: white musk oil 0.30g, vanilla absolute 0.40g, cedarwood oil 0.20g, ambergris tincture 0.10g.
Perfumer's alcohol 12.10g. Total: 15.00g.
Mix: Add alcohol to a clean glass bottle on a 0.01g scale; tare/zero it. Fresh pipette each: add base, heart, then top. Cap, shake 30 seconds.
Macerate: Rest dark and cool 14 days, shaking daily. Chill 2 hours, filter into a spray bottle, rest 2 days.
Patch test: Dab one drop inside your elbow, wait 24 hours; do not use if red or itchy. Keep from eyes and flame."""


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
