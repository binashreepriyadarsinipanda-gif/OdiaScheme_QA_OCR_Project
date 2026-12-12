
from pathlib import Path
import re
import unicodedata

# --------------------------------------------------
# PROJECT PATHS
# --------------------------------------------------

ROOT = Path(__file__).resolve().parents[1]

GOLD_PATH = ROOT / "data" / "reference" / "gold_paragraph.txt"


# --------------------------------------------------
# TEXT NORMALIZATION
# --------------------------------------------------

def normalize(text):
    """
    Normalize Unicode text and whitespace
    before calculating OCR error rates.
    """
    text = unicodedata.normalize("NFC", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()


# --------------------------------------------------
# OCR SAMPLE EXTRACTION
# --------------------------------------------------

def extract_sample(path):
    """
    Extract the subject line and introductory paragraph.

    The sample starts at the line containing 'ବିଷୟ'
    and ends immediately before section '୧.'.

    If either boundary is missing, stop evaluation
    rather than silently evaluating the wrong text.
    """

    lines = path.read_text(encoding="utf-8-sig").splitlines()

    # Find the beginning of the required passage.
    start = next(
        (
            i for i, line in enumerate(lines)
            if "ବିଷୟ" in line
        ),
        None
    )

    if start is None:
        raise ValueError(
            f"Subject line not found in OCR file: {path.name}"
        )

    # Find the next section marker: ୧. or ୧।
    end = next(
        (
            i for i in range(start + 1, len(lines))
            if re.match(r"^\s*୧\s*[.।]", lines[i])
        ),
        None
    )

    if end is None:
        raise ValueError(
            f"Section boundary '୧.' not found in OCR file: {path.name}. "
            "Check the OCR output and section-marker recognition."
        )

    return "\n".join(lines[start:end])


# --------------------------------------------------
# EDIT DISTANCE
# --------------------------------------------------

def edit_distance(reference, prediction):
    """
    Calculate Levenshtein edit distance.

    Counts the minimum number of:
    - Insertions
    - Deletions
    - Substitutions
    required to transform one sequence into another.
    """

    previous = list(range(len(prediction) + 1))

    for i, ref_char in enumerate(reference, 1):

        current = [i]

        for j, pred_char in enumerate(prediction, 1):

            insertion = current[j - 1] + 1
            deletion = previous[j] + 1

            substitution = (
                previous[j - 1]
                + (ref_char != pred_char)
            )

            current.append(
                min(insertion, deletion, substitution)
            )

        previous = current

    return previous[-1]


# --------------------------------------------------
# OCR EVALUATION
# --------------------------------------------------

def evaluate(label, ocr_path, reference):

    if not ocr_path.exists():
        print(f"\nSkipping {label}: file not found.")
        return

    # Extract and normalize OCR prediction.
    prediction = normalize(
        extract_sample(ocr_path)
    )

    # Calculate character-level errors.
    char_errors = edit_distance(
        reference,
        prediction
    )

    # Calculate word-level errors.
    reference_words = reference.split()
    prediction_words = prediction.split()

    word_errors = edit_distance(
        reference_words,
        prediction_words
    )

    # Calculate CER and WER.
    cer = char_errors / len(reference)
    wer = word_errors / len(reference_words)

    # Display results.
    print("\n" + "=" * 55)
    print(label)
    print("=" * 55)

    print("OCR file:", ocr_path.name)

    print("Reference characters:", len(reference))
    print("Predicted characters:", len(prediction))

    print("Reference words:", len(reference_words))
    print("Predicted words:", len(prediction_words))

    print("Character errors:", char_errors)
    print("Word errors:", word_errors)

    print(f"CER: {cer:.4%}")
    print(f"WER: {wer:.4%}")


# --------------------------------------------------
# MAIN PROGRAM
# --------------------------------------------------

if __name__ == "__main__":

    print("\nODIA OCR EVALUATION")
    print("===================")

    # Check the manually verified reference file.
    if not GOLD_PATH.exists():
        raise FileNotFoundError(
            f"Approved reference file not found: {GOLD_PATH}"
        )

    reference_text = GOLD_PATH.read_text(
        encoding="utf-8-sig"
    )

    reference = normalize(reference_text)

    if not reference:
        raise ValueError("Reference text is empty.")

    print("\nReference file:", GOLD_PATH.name)
    print("Reference characters:", len(reference))
    print("Reference words:", len(reference.split()))

    # OCR experiment files.
    candidates = [

        (
            "E01 - Original RGB, PSM 6",
            ROOT / "results/ocr_text/odia_page1_ocr_original.txt"
        ),

        (
            "E02 - Original RGB, PSM 3",
            ROOT / "results/ocr_text/odia_page1_psm3.txt"
        ),

        (
            "E03 - Grayscale, PSM 6",
            ROOT / "results/ocr_text/odia_page1_grayscale_ocr.txt"
        ),

        (
            "E04 - Otsu Binary, PSM 6",
            ROOT / "results/ocr_text/odia_page1_otsu.txt"
        ),

    ]

    # Evaluate each available OCR output.
    for label, ocr_path in candidates:

        try:
            evaluate(
                label,
                ocr_path,
                reference
            )

        except (ValueError, UnicodeError) as error:

            print("\nERROR:", label)
            print(error)

    print("\n" + "=" * 55)
    print("EVALUATION FINISHED")
    print("=" * 55)
