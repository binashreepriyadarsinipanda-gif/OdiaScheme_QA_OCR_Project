
# OCR Experiment Log

## Dataset and Evaluation

**Source:** Odia SUBHADRA Gazette Resolution, page 1.

**Reference:** Manually verified subject line and introductory paragraph.

**Evaluation metrics:** Character Error Rate (CER) and Word Error Rate (WER). Lower values indicate better performance.

## Experiment Configuration and Results

| ID | Image | Languages | PSM | Character errors | Word errors | CER | WER |
|---|---|---|---:|---:|---:|---:|---:|
| E01 | Original RGB | ori+eng | 6 | 16 | 13 | 3.2064% | 17.1053% |
| E02 | Original RGB | ori+eng | 3 | 24 | 15 | 4.8096% | 19.7368% |
| E03 | Grayscale | ori+eng | 6 | 16 | 13 | 3.2064% | 17.1053% |
| E04 | Otsu binary | ori+eng | 6 | 18 | 12 | 3.6072% | 15.7895% |

## Otsu Preprocessing

- Method: OpenCV `THRESH_BINARY + THRESH_OTSU`
- Selected threshold: 139.0

## Observations

1. Original PSM 6 achieved the lowest CER.
2. Grayscale preprocessing produced identical results to the original image.
3. PSM 3 performed worse than PSM 6 on both metrics.
4. Otsu achieved the lowest WER but did not achieve the lowest CER.

## Preliminary Conclusion

Original RGB with Tesseract `ori+eng` and PSM 6 is the best configuration by CER for the evaluated passage.

Otsu preprocessing achieved a lower WER but a higher CER.

These findings are preliminary and limited to one page and one manually verified passage. Additional pages and reference passages are required before making general claims about Odia OCR performance.
