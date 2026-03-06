import re

def extract_invoice_data(text):

    vendor = None
    invoice_number = None
    date = None
    amount = None

    # Vendor
    vendor_match = re.search(r"Vendor[:\-]?\s*(.*)", text, re.IGNORECASE)

    # Invoice Number
    invoice_match = re.search(r"Invoice\s*Number[:\-]?\s*(.*)", text, re.IGNORECASE)

    # Date
    date_match = re.search(r"Date[:\-]?\s*(.*)", text, re.IGNORECASE)

    # Amount (more flexible)
    amount_match = re.search(
        r"(Total\s*Amount|Total|Amount)[^\d]*([\d,]{3,})",
        text,
        re.IGNORECASE
    )

    if vendor_match:
        vendor = vendor_match.group(1).strip()

    if invoice_match:
        invoice_number = invoice_match.group(1).strip()

    if date_match:
        date = date_match.group(1).strip()

    if amount_match:
        amount = amount_match.group(2).replace(",", "").strip()

    return {
        "vendor": vendor,
        "invoice_number": invoice_number,
        "date": date,
        "amount": amount
    }