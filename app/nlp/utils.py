def empty_invoice_dict():
    return {
        "invoice_number": None,
        "invoice_date": None,
        "due_date": None,
        "supplier_name": None,
        "supplier_address": None,
        "total_amount": None,
        "currency": None,
        "line_items": [],
        "confidence": {},
        "raw_text": "",
        "entities": []
    }
