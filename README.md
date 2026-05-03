# Electricity Bill Analyzer ⚡

This is a simple Python project I built for my AI internship assignment.

It takes a photo of an electricity bill, reads the text using OCR, picks out the important numbers, and fills them into an Excel sheet automatically.

---

## What it does

1. You upload a photo of your electricity bill (JPG/PNG)
2. The app reads all the text from the image using AI (EasyOCR)
3. It finds 3 key values: units consumed, bill amount, and load (kW)
4. It fills those values into a pre-made Excel template
5. You can download the filled Excel file

---

## Tools Used

| Tool | Why I used it |
|------|--------------|
| **Streamlit** | To build the web UI quickly without knowing web development |
| **EasyOCR** | To read text from bill images (OCR = Optical Character Recognition) |
| **openpyxl** | To open and edit Excel (.xlsx) files in Python |
| **Pillow** | To display images in the Streamlit app |

---

## How to Run

### Step 1: Install the required libraries
```bash
pip install -r requirements.txt
```

### Step 2: Make sure the template file is in the same folder
The file `template.xlsx` should be in the `solar_project/` folder.

### Step 3: Run the app
```bash
streamlit run app.py
```

### Step 4: Open in browser
Streamlit will show a link like `http://localhost:8501` — open it in your browser.

---

## Project Files

```
solar_project/
│
├── app.py          → Main Streamlit UI (the web interface)
├── extract.py      → OCR: reads text from the bill image
├── parser.py       → Finds units, amount, load using regex
├── excel_fill.py   → Opens template.xlsx and fills in the data
├── template.xlsx   → The Excel file we fill (provided by supervisor)
├── requirements.txt → Python libraries needed
└── README.md       → This file
```

---

## Notes

- OCR might not be 100% accurate on blurry images — use a clear photo
- If a value can't be found, the app uses a default value (0 or 1.0)
- The Excel template is based on a real electricity bill analysis sheet for solar panel recommendations

---

## How it works in 2 minutes

1. **app.py** runs the UI and calls the other files
2. **extract.py** sends the image to EasyOCR and gets back all the text
3. **parser.py** uses regex patterns to find numbers like "137 units" or "Rs. 3440"
4. **excel_fill.py** opens the Excel template and writes those numbers into the right cells
5. The user downloads the result

That's it! Simple but it works. 😊
