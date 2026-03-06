import re


def extract_invoice_ai(text):

    vendor = None
    invoice_number = None
    date = None
    amount = None

    lines = text.split("\n")

    for line in lines:

        line = line.strip()

        # Detect Vendor
        if "vendor" in line.lower():

            parts = line.split(":")

            if len(parts) > 1:
                vendor = parts[1].strip()

        # Detect Invoice Number
        elif "invoice number" in line.lower():

            parts = line.split(":")

            if len(parts) > 1:
                invoice_number = parts[1].strip()

        # Detect Date
        elif "date" in line.lower():

            parts = line.split(":")

            if len(parts) > 1:
                date = parts[1].strip()

        # Detect Amount
        elif "amount" in line.lower() or "total" in line.lower():

            amount_match = re.search(r"\d[\d,]*", line)

            if amount_match:
                amount = amount_match.group().replace(",", "")

    # Fix common OCR mistakes
    if vendor:
        vendor = vendor.replace("Expovters", "Exporters")

    return {
        "vendor": vendor,
        "invoice_number": invoice_number,
        "date": date,
        "amount": amount
    }