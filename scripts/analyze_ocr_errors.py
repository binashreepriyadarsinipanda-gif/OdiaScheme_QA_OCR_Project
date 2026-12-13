
from pathlib import Path
import difflib
import re
import unicodedata

# --------------------------------------------------
# PROJECT PATHS
# --------------------------------------------------

ROOT = Path(__file__).resolve().parents[1]

REFERENCE_PATH = (
    ROOT / "data" / "reference" / "gold_paragraph.txt"
)

REPORT_PATH = (
    ROOT / "results" / "ocr_text" /
    "all_experiments_error_analysis.txt"
)

EXPERIMENTS = [
    (
        "E01 - Original RGB, PSM 6",
        ROOT / "results" / "ocr_text" /
        "odia_page1_ocr_original.txt"
    ),
    (
        "E02 - Original RGB, PSM 3",
        ROOT / "results" / "ocr_text" /
        "odia_page1_psm3.txt"
    ),
    (
        "E03 - Grayscale, PSM 6",
        ROOT / "results" / "ocr_text" /
        "odia_page1_grayscale_ocr.txt"
    ),
    (
        "E04 - Otsu Binary, PSM 6",
        ROOT / "results" / "ocr_text" /
        "odia_page1_otsu.txt"
    ),
]


# --------------------------------------------------
# NORMALIZATION
# --------------------------------------------------

def normalize(text):
    text = unicodedata.normalize("NFC", text)
    return re.sub(r"\s+", " ", text).strip()


# --------------------------------------------------
# OCR PASSAGE EXTRACTION
# --------------------------------------------------

def extract_ocr_sample(path):

    lines = path.read_text(
        encoding="utf-8-sig"
    ).splitlines()

    start = next(
        (
            i for i, line in enumerate(lines)
            if "ବିଷୟ" in line
        ),
        None
    )

    if start is None:
        raise ValueError(
            f"Subject heading not found in {path.name}"
        )

    end = next(
        (
            i for i in range(start + 1, len(lines))
            if re.match(r"^\s*୧\s*[.।]", lines[i])
        ),
        None
    )

    if end is None:
        raise ValueError(
            f"Section boundary ୧. not found in {path.name}"
        )

    return "\n".join(lines[start:end])


# --------------------------------------------------
# DIFFERENCE ANALYSIS
# --------------------------------------------------

def get_differences(reference, prediction, level):

    if level == "CHARACTER":
        reference_units = list(reference)
        prediction_units = list(prediction)

    else:
        reference_units = reference.split()
        prediction_units = prediction.split()

    matcher = difflib.SequenceMatcher(
        None,
        reference_units,
        prediction_units,
        autojunk=False
    )

    differences = []

    for tag, i1, i2, j1, j2 in matcher.get_opcodes():

        if tag != "equal":

            reference_part = "".join(
                reference_units[i1:i2]
            ) if level == "CHARACTER" else " ".join(
                reference_units[i1:i2]
            )

            prediction_part = "".join(
                prediction_units[j1:j2]
            ) if level == "CHARACTER" else " ".join(
                prediction_units[j1:j2]
            )

            differences.append(
                (
                    tag.upper(),
                    reference_part,
                    prediction_part
                )
            )

    return differences


# --------------------------------------------------
# ANALYSE ONE EXPERIMENT
# --------------------------------------------------

def analyse_experiment(label, ocr_path, reference):

    prediction = normalize(
        extract_ocr_sample(ocr_path)
    )

    character_differences = get_differences(
        reference,
        prediction,
        "CHARACTER"
    )

    word_differences = get_differences(
        reference,
        prediction,
        "WORD"
    )

    report = []

    report.append("\n" + "#" * 65)
    report.append(label)
    report.append("#" * 65)

    report.append("\nCHARACTER-LEVEL DIFFERENCES")
    report.append("-" * 45)

    for operation, ref, ocr in character_differences:
        report.append(f"\nOperation: {operation}")
        report.append(f"Reference: {ref!r}")
        report.append(f"OCR:       {ocr!r}")

    report.append(
        f"\nCharacter difference blocks: "
        f"{len(character_differences)}"
    )

    report.append("\nWORD-LEVEL DIFFERENCES")
    report.append("-" * 45)

    for operation, ref, ocr in word_differences:
        report.append(f"\nOperation: {operation}")
        report.append(f"Reference: {ref!r}")
        report.append(f"OCR:       {ocr!r}")

    report.append(
        f"\nWord difference blocks: "
        f"{len(word_differences)}"
    )

    return "\n".join(report)


# --------------------------------------------------
# MAIN
# --------------------------------------------------

def main():

    if not REFERENCE_PATH.exists():
        raise FileNotFoundError(
            f"Reference file not found: {REFERENCE_PATH}"
        )

    reference = normalize(
        REFERENCE_PATH.read_text(
            encoding="utf-8-sig"
        )
    )

    report_sections = []

    report_sections.append(
        "ODIA OCR - COMPARATIVE ERROR ANALYSIS"
    )

    report_sections.append("=" * 65)

    report_sections.append(
        f"Reference characters: {len(reference)}"
    )

    report_sections.append(
        f"Reference words: {len(reference.split())}"
    )

    report_sections.append(
        "Comparison method: Python difflib.SequenceMatcher"
    )

    report_sections.append(
        "Note: Difference blocks are not Levenshtein error counts."
    )

    successful = 0

    for label, ocr_path in EXPERIMENTS:

        if not ocr_path.exists():
            report_sections.append(
                f"\n{label}\nSKIPPED: File not found: {ocr_path.name}"
            )
            continue

        try:
            section = analyse_experiment(
                label,
                ocr_path,
                reference
            )

            report_sections.append(section)
            successful += 1

        except (ValueError, UnicodeError) as error:

            report_sections.append(
                f"\n{label}\nERROR: {error}"
            )

    report_sections.append(
        "\n" + "=" * 65
    )

    report_sections.append(
        f"Experiments successfully analysed: {successful}/4"
    )

    REPORT_PATH.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    REPORT_PATH.write_text(
        "\n".join(report_sections),
        encoding="utf-8"
    )

    print("\n".join(report_sections))

    print("\nCombined report saved to:")
    print(REPORT_PATH)


if __name__ == "__main__":
    main()
