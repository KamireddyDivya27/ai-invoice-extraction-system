import pytesseract
import cv2

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"


def extract_text_with_boxes(image_path):

    image = cv2.imread(image_path)

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    gray = cv2.medianBlur(gray, 3)

    thresh = cv2.threshold(
        gray, 0, 255,
        cv2.THRESH_BINARY + cv2.THRESH_OTSU
    )[1]

    data = pytesseract.image_to_data(
        thresh,
        output_type=pytesseract.Output.DICT
    )

    words = []

    for i in range(len(data["text"])):

        word = data["text"][i].strip()

        if word != "":

            x = data["left"][i]
            y = data["top"][i]
            w = data["width"][i]
            h = data["height"][i]

            words.append({
                "text": word,
                "box": (x, y, w, h)
            })

    # keep original line structure
    extracted_text = pytesseract.image_to_string(thresh)

    return image, words, extracted_text