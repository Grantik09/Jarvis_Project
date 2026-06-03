from vision.screenshot import capture_screen
from vision.ocr import extract_text


def analyze_screen():

    path = capture_screen()

    text = extract_text(path)

    return text[:3000]