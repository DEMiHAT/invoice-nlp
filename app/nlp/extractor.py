# extractor.py

class NLPExtractor:
    def extract(self, ocr_result: dict):
        """
        Extract structured information from OCR output.
        ocr_result is a dict with:
        - text (full text)
        - entities (list of dicts)
        - pages (int)
        """
        entities = ocr_result.get("entities", [])

        data = {
            "invoice_type": "",
            "supplier_name": "",
            "line_items": [],
            "raw_text": ocr_result.get("text", ""),
            "pages": ocr_result.get("pages", 1)
        }

        for e in entities:
            field = e.get("type", "").lower()
            text = e.get("text", "")

            if field == "invoice_type":
                data["invoice_type"] = text

            elif field == "supplier_name":
                data["supplier_name"] = text

            elif field == "line_item":
                data["line_items"].append(text)

        return data
