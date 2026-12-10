# OdiaScheme-QA — OCR Experiment Workspace

This package organizes the initial Odia OCR experiments for the SUBHADRA Gazette Resolution pair:
- `1636 Gazette Resolution ODIA.pdf` (6 pages)
- `1637 Gazette Resolution ENGLISH.pdf` (5 pages)

## Important: original source assets are not included
The PDFs, page images, and OCR outputs remain in your Windows Downloads folder. They were not attached to this chat as files, so they could not be copied into this ZIP. Copy them into the folders below when opening the project in VS Code.

| Existing Windows file | Put it in this project |
|---|---|
| `1636 Gazette Resolution ODIA.pdf` | `data/raw/` |
| `1637 Gazette Resolution ENGLISH.pdf` | `data/raw/` |
| `odia_page1.png` | `data/raw/` |
| `odia_page1_ocr_original.txt` | `results/ocr_text/` |
| `odia_page1_psm3.txt` | `results/ocr_text/` |
| `odia_page1_grayscale.png` | `data/processed/` |
| `odia_page1_grayscale_ocr.txt` | `results/ocr_text/` |
| `odia_page1_otsu.png` | `data/processed/` |

## Verified Windows environment
- Windows; Python 3.9
- Tesseract OCR 5.5.3.20260724 at `C:\Program Files\Tesseract-OCR\tesseract.exe`
- Tesseract languages: `eng`, `ori`, `osd`
- Pillow 11.3.0; OpenCV headless 5.1.0.95; NumPy 2.0.2
- pypdf 6.21.4; PyMuPDF 1.26.5

## OCR results so far

| Experiment | CER | WER | Character errors | Word errors |
|---|---:|---:|---:|---:|
| Original RGB, `ori+eng`, PSM 6 | 3.40% | 18.42% | 17 | 14 |
| Original RGB, `ori+eng`, PSM 3 | 5.00% | 21.05% | 25 | 16 |
| Grayscale, `ori+eng`, PSM 6 | 3.40% | 18.42% | 17 | 14 |
| Otsu binary, PSM 6 | Pending | Pending | Pending | Pending |

The evaluation used one manually checked page-1 passage, with a 500-character, 76-word reference sample. These are preliminary results only; they do not establish accuracy across the complete PDF or other Odia documents.

## Technical investigation
The Odia PDF has unreliable direct text extraction. Its legacy embedded font `AkrutiOriChandra-99` uses WinAnsiEncoding and has no `/ToUnicode` map. The PDF page image was visually readable, so OCR was chosen for the initial experiment.

## Exact stopping point
- Page 1 was rendered at 3x (1836 × 2376).
- PSM 6 and PSM 3 OCR were run and evaluated.
- Grayscale conversion and PSM 6 OCR were run; no measured improvement.
- Otsu thresholding was performed on the grayscale image. OpenCV selected threshold 139.0 and saved a 1836 × 2376 image.
- **Otsu image has not yet been visually inspected.**
- **OCR has not yet been run on the Otsu image.**

Next action: open this folder in VS Code, copy the existing Otsu image into `data/processed/`, and visually inspect it before running OCR.

## Workflow rules
1. Work one step at a time; wait for the user's output or screenshot after each instruction.
2. Preserve original files; use separate processed copies.
3. Compare OCR variants against the same gold sample and same boundaries.
4. Report unchanged or worse results honestly.
5. Do not generalize a one-page sample result to the full document.

## Suggested folder layout
```text
OdiaScheme_QA_OCR_Project/
├── README.md
├── requirements.txt
├── .gitignore
├── data/
│   ├── raw/
│   ├── processed/
│   └── reference/
├── scripts/
└── results/
    └── ocr_text/
```

The official WCD Odisha circulars/guidelines page was identified as a candidate source. These two PDFs are the SUBHADRA Gazette Resolution pair, not the SUBHADRA Guidelines pair. The final benchmark corpus has not yet been frozen.
