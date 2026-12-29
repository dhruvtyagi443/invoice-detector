import cv2
import numpy as np
from rapidocr_onnxruntime import RapidOCR

ocr = RapidOCR()


def check_invoice(pil_img):
    # Resize image if too big
    img = np.array(pil_img.convert("RGB"))
    h, w = img.shape[:2]
    if max(h, w) > 800:
        scale = 800 / max(h, w)
        img = cv2.resize(img, (int(w * scale), int(h * scale)))

    # Read text using OCR
    result, _ = ocr(img)
    text = ""
    if result:
        for line in result:
            text = text + " " + line[1].lower()

    # 4 simple checks
    has_total = ("total" in text) or ("subtotal" in text) or ("pagar" in text)
    has_footer = ("iva" in text) or ("obrigado" in text) or ("troco" in text)
    not_page_1 = ("1/2" not in text) and ("pag 1" not in text)
    has_footer = (
        ("obrigado" in text)
        or ("troco" in text)
        or ("multibanco" in text)
        or ("processado" in text)
        or ("dinheiro" in text)
    )
    not_page_1 = ("1/2" not in text) and ("pag 1" not in text)

    # OpenCV edge check: smooth table = no edges; cut-off text = many sharp edges
    gray = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)
    edges = cv2.Canny(gray, 100, 200)
    bottom_edges = edges[-20:, :]
    clean_bottom = np.mean(bottom_edges > 0) < 0.03

    # OpenCV check: look at bottom 20 pixel rows for dark cut-off ink
    gray = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)
    bottom_strip = gray[-20:, :]
    dark_ratio = np.mean(bottom_strip < 120)
    clean_bottom = dark_ratio < 0.25

    # Add 1 point for each passed check (max 4)
    score = 0
    reasons = []

    if has_total:
        score += 1
    else:
        reasons.append("Missing total word")

    if has_footer:
        score += 1
    else:
        reasons.append("Missing footer (IVA / Obrigado / Troco)")

    if not_page_1:
        score += 1
    else:
        reasons.append("Looks like Page 1 of 2")

    if clean_bottom:
        score += 1
    else:
        reasons.append("Bottom edge looks cut off")

    return score, reasons
