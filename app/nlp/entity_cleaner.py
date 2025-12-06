import re
from datetime import datetime

class EntityCleaner:

    def clean_dates(self, date_text):
        try:
            return str(datetime.strptime(date_text, "%d/%m/%Y").date())
        except:
            return date_text

    def clean_amount(self, amt):
        if amt is None:
            return None
        amt = re.sub(r"[^\d.]", "", amt)
        return float(amt) if amt else None
