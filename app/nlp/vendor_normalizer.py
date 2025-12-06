from rapidfuzz import fuzz

class VendorNormalizer:

    def normalize(self, supplier_name, vendor_list):
        best = None
        score = 0

        for v in vendor_list:
            s = fuzz.ratio(supplier_name.lower(), v.lower())
            if s > score:
                score = s
                best = v

        return best, score
