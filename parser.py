# parser.py
# This file looks through the OCR text and finds the important values:
# - Units consumed
# - Bill amount (in rupees)
# - Sanctioned load (in kW)
#
# We use regex (regular expressions) which is basically pattern matching for text.

import re

def parse_bill(text):
    """
    Takes the raw OCR text string and tries to find the 3 key values.
    If a value can't be found, we use a default so the program doesn't crash.
    
    Returns a dictionary with: units, amount, load
    """

    # --- 1. Extract Units Consumed ---
    # On the bill, units appear after labels like "Units" or near meter readings.
    # We look for a small number (under 1000) that appears near the word "unit"
    units = None

    # Pattern: find a number that appears near "unit" keyword
    unit_match = re.search(r'(?:unit|युनिट|samaa|sama)[^\d]{0,20}(\d{1,4})', text, re.IGNORECASE)
    if unit_match:
        units = int(unit_match.group(1))
    
    # Backup: look for the pattern "current reading - previous reading = units"
    # Bills usually show: "current  previous  multiplier  units"
    if units is None:
        # Try to find a standalone small number that could be units
        # This matches lines with small numbers like "137" or "25"
        small_num_match = re.search(r'\b(\d{1,3})\b(?=\s*\n)', text)
        if small_num_match:
            units = int(small_num_match.group(1))
    
    # Default value if nothing found
    if units is None:
        units = 0

    # --- 2. Extract Bill Amount ---
    # Bill amount is usually a larger number with decimals like "3440.00" or "1460.00"
    amount = None

    # Pattern: look for "amount" or "रक्कम" near a number
    amount_match = re.search(r'(?:amount|रक्कम|Rs\.?|INR)[^\d]{0,10}([\d,]+\.?\d*)', text, re.IGNORECASE)
    if amount_match:
        # Remove commas from numbers like "3,440.00"
        amount_str = amount_match.group(1).replace(',', '')
        amount = float(amount_str)

    # Backup: look for typical bill amounts (4-digit numbers with decimals)
    if amount is None:
        big_num_match = re.search(r'\b(\d{3,5}\.\d{2})\b', text)
        if big_num_match:
            amount = float(big_num_match.group(1))

    # Default value if nothing found
    if amount is None:
        amount = 0.0

    # --- 3. Extract Sanctioned Load ---
    # Load is usually shown as "1.00 KW" or "3.30 KW" on the bill
    load = None

    # Pattern: find a number followed by KW or kW
    load_match = re.search(r'(\d+\.?\d*)\s*(?:KW|kW|Kw|किलोवॅट)', text)
    if load_match:
        load = float(load_match.group(1))

    # Backup: look near "sanctioned" or "मंजूर"
    if load is None:
        sanct_match = re.search(r'(?:sanctioned|मंजूर|manjur)[^\d]{0,30}(\d+\.?\d*)', text, re.IGNORECASE)
        if sanct_match:
            load = float(sanct_match.group(1))

    # Default value if nothing found
    if load is None:
        load = 1.0

    # Build the result dictionary
    result = {
        "units": units,
        "amount": amount,
        "load": load
    }

    print(f"Parsed values: {result}")
    return result
