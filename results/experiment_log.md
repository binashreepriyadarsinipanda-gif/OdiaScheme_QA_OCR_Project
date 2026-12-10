# OCR Experiment Log

Reference: manually checked page-1 subject line and introductory paragraph from the Odia SUBHADRA Gazette Resolution. Gold reference contains 500 characters and 76 whitespace-separated words in the previous evaluation.

| ID | Image | Languages | PSM | Character errors | Word errors | CER | WER |
|---|---|---|---:|---:|---:|---:|---:|
| E01 | Original RGB | ori+eng | 6 | 17 | 14 | 3.40% | 18.42% |
| E02 | Original RGB | ori+eng | 3 | 25 | 16 | 5.00% | 21.05% |
| E03 | Grayscale | ori+eng | 6 | 17 | 14 | 3.40% | 18.42% |
| E04 | Otsu binary | ori+eng | 6 | Pending | Pending | Pending | Pending |

Otsu used OpenCV `THRESH_BINARY + THRESH_OTSU`; threshold selected = 139.0. Visual inspection and OCR evaluation remain pending. All results are preliminary and limited to this sample.
