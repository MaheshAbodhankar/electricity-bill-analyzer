# extract.py
# This file handles reading text from the electricity bill image using OCR.
# We use EasyOCR which works well with images that have mixed text (English + numbers).

import easyocr

# We create the reader once so it doesn't reload the model every time.
# ['en'] means we only need English language recognition.
reader = easyocr.Reader(['en'])

def extract_text(image_path):
    """
    Takes the path to an image file and returns all the text found in it.
    
    EasyOCR returns a list of results, each containing:
    - bounding box coordinates
    - the detected text
    - confidence score
    
    We just need the text part, so we join them all into one big string.
    """
    print(f"Running OCR on: {image_path}")
    
    # Run OCR - this might take a few seconds
    results = reader.readtext(image_path)
    
    # Extract just the text from each result and join with newlines
    lines = []
    for (bbox, text, confidence) in results:
        lines.append(text)
    
    full_text = "\n".join(lines)
    print("OCR done! Text extracted successfully.")
    return full_text
