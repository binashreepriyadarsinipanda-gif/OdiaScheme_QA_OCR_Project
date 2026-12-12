
from pathlib import Path
import re
import unicodedata

ROOT = Path(__file__).resolve().parents[1]
GOLD_PATH = ROOT / "data" / "reference" / "gold_paragraph.txt"

def normalize(text):
    return re.sub(
        r"\s+",
        " ",
        unicodedata.normalize("NFC", text)
    ).strip()

def extract_sample(path):
    lines = path.read_text(encoding="utf-8-sig").splitlines()

    start = next(
        (i for i, line in enumerate(lines) if "ବିଷୟ" in line),
        None
    )

    if start is None:
        raise ValueError(f"Subject line not found in {path.name}")

    end = next(
        (
            i for i in range(start + 1, len(lines))
            if re.match(r"^\s*୧\s*[.।]", lines[i])
        ),
        len(lines)
    )

    return "\n".join(lines[start:end])

def edit_distance(a, b):
    previous = list(range(len(b) + 1))

    for i, x in enumerate(a, 1):
        current = [i]

        for j, y in enumerate(b, 1):
            current.append(
                min(
                    current[-1] + 1,
                    previous[j] + 1,
                    previous[j - 1] + (x != y)
                )
            )

        previous = current

    return previous[-1]

def evaluate(label, ocr_path):
    reference = normalize(
        GOLD_PATH.read_text(encoding="utf-8-sig")
    )
    prediction = normalize(extract_sample(ocr_path))

    char_errors = edit_distance(reference, prediction)
    word_errors = edit_distance(
        reference.split(),
        prediction.split()
    )

    print(f"\n{label}")
    print("Character errors:", char_errors)
    print("Word errors:", word_errors)
    print(f"CER: {char_errors / len(reference):.4%}")
    print(f"WER: {word_errors / len(reference.split()):.4%}")

if __name__ == "__main__":
    if not GOLD_PATH.exists():
        raise FileNotFoundError(
            f"Approved gold text missing: {GOLD_PATH}"
        )

    candidates = [
        ("Original PSM 6", ROOT / "results/ocr_text/odia_page1_ocr_original.txt"),
        ("Original PSM 3", ROOT / "results/ocr_text/odia_page1_psm3.txt"),
        ("Grayscale PSM 6", ROOT / "results/ocr_text/odia_page1_grayscale_ocr.txt"),
        ("Otsu PSM 6", ROOT / "results/ocr_text/odia_page1_otsu.txt"),
    ]

    for label, path in candidates:
        if path.exists():
            evaluate(label, path)
        else:
            print(f"\nMissing file: {path.name}")
