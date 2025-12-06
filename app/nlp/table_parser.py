import re

class TableParser:

    def parse(self, line_items):
        table = []

        for row in line_items:
            values = re.split(r"\s{2,}|\t|,", row)

            cleaned = [v.strip() for v in values if v.strip()]

            if len(cleaned) >= 2:
                table.append(cleaned)

        return table
