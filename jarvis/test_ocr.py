from vision.screenshot import capture_screen
from vision.ocr import extract_text

path = capture_screen()

text = extract_text(path)

print(text)