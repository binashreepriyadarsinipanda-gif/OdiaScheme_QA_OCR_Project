from pathlib import Path
import re
import unicodedata

ROOT = Path(__file__).resolve().parents[1]

GOLD_PATH = ROOT / "data/reference/gold_page2_eligibility.txt"

INTRO_START = "ଏହି ଯୋଜନାର ଲାଭ ପାଇବା"


def normalize(text):
    text = unicodedata.normalize("NFC", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def extract_passage(text, filename):
    start = text.find(INTRO_START)

    if start == -1:
        raise ValueError(
            f"Common passage not found in {filename}"
        )

    return normalize(text[start:])


def edit_distance(reference, prediction):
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


def evaluate(label, ocr_path, reference):

    if not ocr_path.exists():
        print(f"\nSkipping {label}: file not found.")
        return

    ocr_text = ocr_path.read_text(encoding="utf-8-sig")
    prediction = extract_passage(ocr_text, ocr_path.name)

    char_errors = edit_distance(reference, prediction)

    reference_words = reference.split()
    prediction_words = prediction.split()

    word_errors = edit_distance(
        reference_words,
        prediction_words
    )

    cer = char_errors / len(reference)
    wer = word_errors / len(reference_words)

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


def main():

    print("\nPAGE 2 ODIA OCR EVALUATION")
    print("==========================")

    gold_text = GOLD_PATH.read_text(encoding="utf-8-sig")
    reference = extract_passage(gold_text, GOLD_PATH.name)

    print("Reference file:", GOLD_PATH.name)
    print("Reference characters:", len(reference))
    print("Reference words:", len(reference.split()))

    candidates = [
        (
            "E05 - Original crop, PSM 6",
            ROOT / "results/ocr_text/page2_eligibility_crop_psm6.txt"
        ),
        (
            "E06 - Original crop, PSM 3",
            ROOT / "results/ocr_text/page2_eligibility_crop_psm3.txt"
        ),
        (
            "E07 - Enlarged 2x crop, PSM 6",
            ROOT / "results/ocr_text/page2_eligibility_crop_2x_psm6.txt"
        ),
    ]

    for label, ocr_path in candidates:
        try:
            evaluate(label, ocr_path, reference)
        except (ValueError, UnicodeError) as error:
            print("\nERROR:", label)
            print(error)

    print("\n" + "=" * 55)
    print("PAGE 2 EVALUATION FINISHED")
    print("=" * 55)


if __name__ == "__main__":
    main()