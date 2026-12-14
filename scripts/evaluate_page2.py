from pathlib import Path
import re
import unicodedata

# --------------------------------------------------
# PROJECT PATHS
# --------------------------------------------------

ROOT = Path(__file__).resolve().parents[1]

GOLD_PATH = ROOT / "data" / "reference" / "gold_page2_eligibility.txt"

INTRO_START = "ଏହି ଯୋଜନାର ଲାଭ ପାଇବା"


# --------------------------------------------------
# TEXT NORMALIZATION
# --------------------------------------------------

def normalize(text):
    text = unicodedata.normalize("NFC", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()


# --------------------------------------------------
# COMMON PASSAGE EXTRACTION
# --------------------------------------------------

def extract_common_passage(text, source_name):

    start = text.find(INTRO_START)

    if start == -1:
        raise ValueError(
            f"Introductory paragraph not found in {source_name}"
        )

    return normalize(text[start:])


# --------------------------------------------------
# EDIT DISTANCE
# --------------------------------------------------

def edit_distance(reference, prediction):

    previous = list(range(len(prediction) + 1))

    for i, ref_item in enumerate(reference, 1):

        current = [i]

        for j, pred_item in enumerate(prediction, 1):

            insertion = current[j - 1] + 1
            deletion = previous[j] + 1

            substitution = (
                previous[j - 1]
                + (ref_item != pred_item)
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

    print("\n" + "=" * 60)
    print(label)
    print("=" * 60)

    if not ocr_path.exists():
        print("OCR file not found:", ocr_path.name)
        return

    ocr_text = ocr_path.read_text(encoding="utf-8-sig")

    prediction = extract_common_passage(
        ocr_text,
        ocr_path.name
    )

    char_errors = edit_distance(
        reference,
        prediction
    )

    reference_words = reference.split()
    prediction_words = prediction.split()

    word_errors = edit_distance(
        reference_words,
        prediction_words
    )

    cer = char_errors / len(reference)
    wer = word_errors / len(reference_words)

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

    print("\nPAGE 2 ODIA OCR EVALUATION")
    print("==========================")

    if not GOLD_PATH.exists():
        raise FileNotFoundError(GOLD_PATH)

    gold_text = GOLD_PATH.read_text(encoding="utf-8-sig")

    reference = extract_common_passage(
        gold_text,
        GOLD_PATH.name
    )

    print("\nReference:", GOLD_PATH.name)
    print("Reference characters:", len(reference))
    print("Reference words:", len(reference.split()))

    candidates = [
        (
            "E05 - Eligibility Crop, PSM 6",
            ROOT / "results/ocr_text/page2_eligibility_crop_psm6.txt"
        ),
        (
            "E06 - Eligibility Crop, PSM 3",
            ROOT / "results/ocr_text/page2_eligibility_crop_psm3.txt"
        ),
    ]

    for label, ocr_path in candidates:

        try:
            evaluate(label, ocr_path, reference)

        except (ValueError, UnicodeError) as error:
            print("\nERROR:", error)

    print("\n" + "=" * 60)
    print("PAGE 2 EVALUATION FINISHED")
    print("=" * 60)