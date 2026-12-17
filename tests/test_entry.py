# SPDX-License-Identifier: MIT
import os
import re
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from main import ENTRY, main  # noqa: E402

NOTES = [
    "lavender", "mandarin", "blackcurrant", "petitgrain",
    "orange blossom", "jasmine", "musk", "vanilla", "cedar", "ambergris",
]


def test_length_gate():
    assert 1 <= len(ENTRY) <= 800
    assert ENTRY.strip()


def test_all_notes_and_grams():
    low = ENTRY.lower()
    for note in NOTES:
        assert note in low, note
    # Exclude the "0.01g scale" mention; it is equipment, not an ingredient.
    amounts = [float(x) for x in re.findall(r"(\d+\.\d+)g", ENTRY.replace("0.01g scale", "scale"))]
    # 11 fragrance materials + alcohol + stated total
    assert len(amounts) == 13
    assert abs(sum(amounts[:-1]) - amounts[-1]) < 1e-9
    assert abs(amounts[-1] - 15.00) < 1e-9


def test_structure_and_safety():
    for marker in ("Top:", "Heart:", "Base:", "Mix:", "Macerate:", "Patch test:"):
        assert marker in ENTRY
    assert "not the proprietary formula" in ENTRY
    assert "24 hours" in ENTRY


def test_writes_entry_file():
    with tempfile.TemporaryDirectory() as tmp:
        os.environ["MAKEFUN_OUTPUT_DIR"] = tmp
        try:
            main()
        finally:
            del os.environ["MAKEFUN_OUTPUT_DIR"]
        written = (Path(tmp) / "entry.txt").read_text(encoding="utf-8")
        assert written == ENTRY


if __name__ == "__main__":
    test_length_gate()
    test_all_notes_and_grams()
    test_structure_and_safety()
    test_writes_entry_file()
    print(f"all tests pass; entry is {len(ENTRY)} characters")
