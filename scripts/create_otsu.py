from pathlib import Path
import cv2

ROOT = Path(__file__).resolve().parents[1]
source = ROOT / "data" / "processed" / "odia_page1_grayscale.png"
output = ROOT / "data" / "processed" / "odia_page1_otsu.png"

image = cv2.imread(str(source), cv2.IMREAD_GRAYSCALE)
if image is None:
    raise FileNotFoundError(f"Could not read: {source}")

threshold, binary = cv2.threshold(
    image, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU
)
if not cv2.imwrite(str(output), binary):
    raise RuntimeError(f"Could not save: {output}")

print("Otsu binarization completed")
print("Threshold selected:", threshold)
print("Dimensions:", binary.shape[1], "x", binary.shape[0])
print("Saved:", output)
