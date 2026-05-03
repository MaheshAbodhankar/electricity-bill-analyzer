# excel_fill.py
# This file takes the extracted values and puts them into the Excel template.
# We use openpyxl to open and edit .xlsx files.

import openpyxl
import shutil
import os
from datetime import datetime

# Path to the original template (we never modify this directly)
TEMPLATE_PATH = "template.xlsx"

def fill_excel(data: dict, consumer_name: str = "New Consumer") -> str:
    """
    Fills the Excel template with extracted bill data.
    
    Args:
        data: dict with keys 'units', 'amount', 'load'
        consumer_name: name label for the new entry (optional)
    
    Returns:
        Path to the filled Excel file so the user can download it.
    """

    # Step 1: Make a copy of the template so we don't overwrite it
    output_filename = f"filled_bill_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
    shutil.copy(TEMPLATE_PATH, output_filename)
    print(f"Created copy of template: {output_filename}")

    # Step 2: Open the copied file
    wb = openpyxl.load_workbook(output_filename)
    ws = wb.active  # Get the first (and only) sheet

    # Step 3: Find the next empty row in the data table
    # The bill data starts at row 9 and goes down.
    # We'll add a new row after the last filled row (before row 21 which is empty).
    # For simplicity, we write the new data into row 21 (next blank data row).
    
    # Actually, let's fill a simple summary block at the top right (a clean approach)
    # We'll use a separate section - rows 1-6 already have consumer info.
    # The cleanest beginner approach: add data to the next available row in col D/H.

    # Find next empty row in column D (units column for consumer 1)
    # Rows 9-20 are data rows; row 21 is empty (B21=14 is the Sr.No placeholder)
    # We'll write new data into the "13th entry" slot at row 20 or the next open slot.

    # Simple approach: just write into 3 specific cells in a "NEW BILL" section
    # We'll put it at a clearly marked spot so it's obvious in the spreadsheet.

    # Write a small "Newly Extracted Bill Data" block starting at row 32
    ws['B32'] = "--- Newly Extracted Bill Data ---"
    ws['B33'] = "Units Consumed"
    ws['C33'] = data['units']

    ws['B34'] = "Bill Amount (Rs.)"
    ws['C34'] = data['amount']

    ws['B35'] = "Sanctioned Load (kW)"
    ws['C35'] = data['load']

    ws['B36'] = "Consumer"
    ws['C36'] = consumer_name

    # Also update the latest month entry in the main table
    # Row 20 is the January 2026 row (last data row) - update the right-side consumer (H column)
    # This matches Ranjana's bill which shows 137 units, Rs 3440
    ws['H20'] = data['units']     # Units for latest month
    ws['I20'] = data['amount']    # Bill amount for latest month

    # Step 4: Save the file
    wb.save(output_filename)
    print(f"Excel saved: {output_filename}")

    return output_filename
