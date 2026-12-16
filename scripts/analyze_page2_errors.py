
from pathlib import Path
import difflib
import re
import unicodedata

# --------------------------------------------------
# PROJECT PATHS
# --------------------------------------------------

ROOT = Path(__file__).resolve().parents[1]

GOLD_PATH = ROOT / "data/reference/gold_page2_eligibility.txt"
OUTPUT_PATH = ROOT / "results/ocr_text/page2_error_analysis.txt"

INTRO_START = "ଏହି ଯୋଜନାର ଲାଭ ପାଇବା"


# --------------------------------------------------
# OCR EXPERIMENT FILES
# --------------------------------------------------

OCR_FILES = {
    "E05 - Original crop, PSM 6":
        ROOT / "results/ocr_text/page2_eligibility_crop_psm6.txt",

    "E06 - Original crop, PSM 3":
        ROOT / "results/ocr_text/page2_eligibility_crop_psm3.txt",

    "E07 - Enlarged 2x crop, PSM 6":
        ROOT / "results/ocr_text/page2_eligibility_crop_2x_psm6.txt",
}


# --------------------------------------------------
# TEXT NORMALIZATION
# --------------------------------------------------

def normalize(text):
    text = unicodedata.normalize("NFC", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()


# --------------------------------------------------
# PASSAGE EXTRACTION
# --------------------------------------------------

def extract_passage(text, filename):
    start = text.find(INTRO_START)

    if start == -1:
        raise ValueError(
            f"Common passage not found in {filename}"
        )

    return normalize(text[start:])


# --------------------------------------------------
# ERROR ANALYSIS
# --------------------------------------------------

def analyze(reference, prediction):

    char_matcher = difflib.SequenceMatcher(
        None,
        reference,
        prediction,
        autojunk=False
    )

    word_reference = reference.split()
    word_prediction = prediction.split()

    word_matcher = difflib.SequenceMatcher(
        None,
        word_reference,
        word_prediction,
        autojunk=False
    )

    char_blocks = []
    word_blocks = []

    # Character-level differences
    for tag, i1, i2, j1, j2 in char_matcher.get_opcodes():

        if tag != "equal":
            char_blocks.append(
                f"[{tag.upper()}]\n"
                f"REFERENCE: {reference[i1:i2]}\n"
                f"OCR      : {prediction[j1:j2]}\n"
            )

    # Word-level differences
    for tag, i1, i2, j1, j2 in word_matcher.get_opcodes():

        if tag != "equal":
            word_blocks.append(
                f"[{tag.upper()}]\n"
                f"REFERENCE: {' '.join(word_reference[i1:i2])}\n"
                f"OCR      : {' '.join(word_prediction[j1:j2])}\n"
            )

    return char_blocks, word_blocks


# --------------------------------------------------
# MAIN PROGRAM
# --------------------------------------------------

def main():

    if not GOLD_PATH.exists():
        raise FileNotFoundError(
            f"Gold reference not found: {GOLD_PATH}"
        )

    gold_text = GOLD_PATH.read_text(
        encoding="utf-8-sig"
    )

    reference = extract_passage(
        gold_text,
        GOLD_PATH.name
    )

    report = []

    report.append("PAGE 2 ODIA OCR ERROR ANALYSIS")
    report.append("=" * 60)
    report.append(f"Reference file: {GOLD_PATH.name}")
    report.append(f"Reference characters: {len(reference)}")
    report.append(f"Reference words: {len(reference.split())}")
    report.append("")

    # Evaluate all OCR experiments
    for label, ocr_path in OCR_FILES.items():

        report.append("=" * 60)
        report.append(label)
        report.append("=" * 60)

        if not ocr_path.exists():
            report.append(
                f"FILE NOT FOUND: {ocr_path}"
            )
            report.append("")
            continue

        ocr_text = ocr_path.read_text(
            encoding="utf-8-sig"
        )

        prediction = extract_passage(
            ocr_text,
            ocr_path.name
        )

        char_blocks, word_blocks = analyze(
            reference,
            prediction
        )

        report.append(
            f"Character difference blocks: {len(char_blocks)}"
        )

        report.append(
            f"Word difference blocks: {len(word_blocks)}"
        )

        report.append("")
        report.append("CHARACTER-LEVEL DIFFERENCES")
        report.append("-" * 60)

        report.extend(char_blocks)

        report.append("")
        report.append("WORD-LEVEL DIFFERENCES")
        report.append("-" * 60)

        report.extend(word_blocks)
        report.append("")

    # Save report
    OUTPUT_PATH.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    OUTPUT_PATH.write_text(
        "\n".join(report),
        encoding="utf-8"
    )

    print("\n".join(report))

    print("\n" + "=" * 60)
    print("ERROR ANALYSIS COMPLETED")
    print("Report saved to:", OUTPUT_PATH)
    print("=" * 60)


if __name__ == "__main__":
    main()
