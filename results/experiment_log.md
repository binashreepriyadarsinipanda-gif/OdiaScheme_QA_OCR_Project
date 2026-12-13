
# OCR Experiment Log

## 1. Dataset and Evaluation

**Document:** Odia SUBHADRA Gazette Resolution  
**Page:** 1  
**Reference:** Manually verified subject line and introductory paragraph.

**OCR engine:** Tesseract 5.5.3  
**Language configuration:** ori+eng

**Evaluation metrics:**
- Character Error Rate (CER)
- Word Error Rate (WER)

Lower values indicate better performance.

Reference text:
- Characters: 499
- Words: 76

## 2. Experiment Configuration and Results

| ID | Image | Languages | PSM | Character Errors | Word Errors | CER | WER |
|---|---|---|---:|---:|---:|---:|---:|
| E01 | Original RGB | ori+eng | 6 | 16 | 13 | 3.2064% | 17.1053% |
| E02 | Original RGB | ori+eng | 3 | 24 | 15 | 4.8096% | 19.7368% |
| E03 | Grayscale | ori+eng | 6 | 16 | 13 | 3.2064% | 17.1053% |
| E04 | Otsu binary | ori+eng | 6 | 18 | 12 | 3.6072% | 15.7895% |

## 3. Preprocessing Details

**Grayscale**
- Converted the original RGB image into grayscale.
- OCR results were identical to the original RGB experiment.

**Otsu Thresholding**
- Method: OpenCV THRESH_BINARY + THRESH_OTSU
- Selected threshold: 139.0
- OCR results showed lower WER but higher CER than the original RGB image.

## 4. Observations

1. Original RGB with PSM 6 achieved the lowest CER, tied with grayscale.
2. Grayscale preprocessing did not improve the measured OCR performance.
3. PSM 3 performed worse than PSM 6 on both metrics.
4. Otsu thresholding achieved the lowest WER.
5. Otsu thresholding did not achieve the lowest CER.

## 5. Preliminary Conclusion

Original RGB with Tesseract ori+eng and PSM 6 achieved the best character-level performance among the four tested configurations.

Otsu binary preprocessing achieved the best word-level performance.

No universal best configuration can be established from these results because the ranking differs between CER and WER.

These findings are preliminary and limited to one page and one manually verified passage. Further experiments on additional pages and passages are necessary before making general claims about Odia OCR performance.

## 6. Reproducibility

Evaluation script: scripts/evaluate_ocr.py

The script normalizes Unicode text using NFC, collapses whitespace, extracts the passage between the subject heading and section ୧., and calculates Levenshtein edit distance for character-level and word-level evaluation.

## 7. Comparative Error Analysis

**Analysis script:** scripts/analyze_ocr_errors.py  
**Output report:** results/ocr_text/all_experiments_error_analysis.txt  
**Method:** Python difflib.SequenceMatcher

| Experiment | Character Difference Blocks | Word Difference Blocks |
|---|---:|---:|
| E01 - Original RGB, PSM 6 | 12 | 10 |
| E02 - Original RGB, PSM 3 | 15 | 11 |
| E03 - Grayscale, PSM 6 | 12 | 10 |
| E04 - Otsu Binary, PSM 6 | 10 | 9 |

**Observations:**
1. E04 produced the fewest character-level and word-level difference blocks.
2. E02 produced the most character-level and word-level difference blocks.
3. E01 and E03 produced identical difference-block counts.
4. Difference blocks represent aligned regions of text differences, not Levenshtein edit counts. CER and WER remain the primary quantitative evaluation metrics.

