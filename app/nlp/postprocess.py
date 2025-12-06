# postprocess.py
from .extractor import NLPExtractor

class NLPProcessor:
    def __init__(self):
        self.extractor = NLPExtractor()

    def process(self, ocr_result):
        """
        Accepts dict returned by OCR service
        Returns cleaned + structured invoice fields
        """
        extracted = self.extractor.extract(ocr_result)

        # Example cleanup
        extracted["supplier_name"] = extracted["supplier_name"].strip()

        return extracted
