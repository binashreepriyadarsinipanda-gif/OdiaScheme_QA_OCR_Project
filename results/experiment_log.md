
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


## 8. Page 2 OCR Evaluation

**Document:** Odia SUBHADRA Gazette Resolution  
**Page:** 2  
**Evaluated passage:** Eligibility criteria  
**Reference:** Manually transcribed and checked against the page 2 source image.

**Reference text statistics:**
- Characters: 1042
- Words: 169

**Evaluation script:** `scripts/evaluate_page2_metrics.py`

### 8.1 Experiment Configuration and Results

| ID | Image | Languages | PSM | Character Errors | Word Errors | CER | WER |
|---|---|---|---:|---:|---:|---:|---:|
| E05 | Original eligibility crop | ori+eng | 6 | 90 | 42 | 8.6372% | 24.8521% |
| E06 | Original eligibility crop | ori+eng | 3 | 87 | 42 | 8.3493% | 24.8521% |
| E07 | Enlarged 2× eligibility crop | ori+eng | 6 | 69 | 37 | 6.6219% | 21.8935% |

### 8.2 Observations

1. E07 achieved the lowest CER and WER among the three tested configurations.
2. Enlarging the eligibility crop to 2× improved both measured error rates compared with E05.
3. E06 achieved a slightly lower CER than E05, while both had identical WER.
4. These results apply only to the evaluated passage and do not establish general performance across the document.

### 8.3 Critical Numeric Error Analysis

The source image was visually inspected to verify the birth-date range in the eligibility criteria.

| Experiment | OCR-recognized birth date | Verification |
|---|---|---|
| E05 | ୦୨.୦୭.୧୯୬୪ | Correct |
| E06 | ୦୨.୦୭.୧୯୬୪ | Correct |
| E07 | ୦୨.୦୭.୧୯୭୪ | Incorrect |

E07 incorrectly recognized the Odia digit ୬ as ୭ in the birth year. This changes the extracted birth year from 1964 to 1974.

This demonstrates that a lower overall CER or WER does not guarantee the correct extraction of important numerical information.

### 8.4 Error Analysis Method

**Analysis script:** `scripts/analyze_page2_errors.py`  
**Output report:** `results/ocr_text/page2_error_analysis.txt`  
**Method:** Python `difflib.SequenceMatcher`

The comparison report identifies character-level and word-level difference blocks. These blocks are diagnostic alignment results and are not equivalent to Levenshtein edit counts.

CER and WER remain the primary quantitative metrics, while critical numeric errors are examined separately.

### 8.5 Preliminary Conclusion

Among the three tested configurations, E07 achieved the best overall CER and WER. However, it also introduced a critical birth-year recognition error that was not observed in E05 and E06.

Therefore, OCR configuration selection should consider both overall text accuracy and the correctness of important numerical information.

These findings are limited to one manually verified eligibility passage. Further evaluation across additional pages and numerical fields is required before drawing broader conclusions about Odia OCR performance.

## 9. Critical Information Extraction Evaluation

### 9.1 Evaluation Objective

In addition to CER and WER, selected numerical and eligibility-related fields were evaluated to determine whether OCR preserved important information in the SUBHADRA scheme document.

The evaluation used the manually transcribed page 2 reference and the OCR outputs from E05, E06 and E07.

### 9.2 Critical Field Comparison

| Critical field | Reference value | E05 | E06 | E07 |
|---|---|---|---|---|
| Financial year | ୨୦୨୪-୨୫ | Correct | Correct | Correct |
| Eligibility cutoff date | ୦୧.୦୭.୨୦୨୪ | Correct | Correct | Correct |
| Minimum age | ୨୧ | Correct | Correct | Correct |
| Maximum age | ୬୦ | Correct | Correct | Correct |
| Earliest eligible birth date | ୦୨.୦୭.୧୯୬୪ | Correct | Correct | Incorrect |
| Latest eligible birth date | ୦୧.୦୭.୨୦୦୩ | Correct | Correct | Correct |
| Annual family income limit | ₹2.50 lakh | Correct | Correct | Correct |
| Annual assistance | ₹10,000 | Correct | Correct | Correct |
| Age in clause (ଙ) | ୨୧ and ୬୦ | Incorrect | Incorrect | Correct |

### 9.3 Identified Critical Errors

**E05 — Original crop, PSM 6**
- Misrecognized the age ୨୧ as ୫୧ in clause (ଙ).

**E06 — Original crop, PSM 3**
- Misrecognized the age ୨୧ as ୫୧ in clause (ଙ).
- Produced additional irrelevant header noise.

**E07 — Enlarged 2× crop, PSM 6**
- Misrecognized the birth year ୧୯୬୪ as ୧୯୭୪.
- Correctly recognized the ages in clause (ଙ).

### 9.4 Interpretation

E07 achieved the lowest CER and WER among the three page 2 configurations. However, it introduced a critical birth-year error.

E05 and E06 correctly recognized the birth-date range but incorrectly recognized the minimum age in clause (ଙ).

Therefore, the configuration with the lowest overall character and word error rates is not necessarily the configuration that preserves every critical eligibility field.

This evaluation highlights the importance of combining text-level OCR metrics with field-level accuracy checks for government document processing.

### 9.5 Limitations

1. The evaluation covers one eligibility passage from page 2.
2. The reference text was manually transcribed and checked against the source image.
3. Only selected numerical and eligibility-related fields were evaluated.
4. The findings cannot establish general Odia OCR performance across other documents or document layouts.
5. Further testing on additional pages and documents is required.