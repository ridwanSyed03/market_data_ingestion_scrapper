import json
from pathlib import Path
from datetime import datetime, timezone

class FinancialBuilderFile:
    def __init__(self, base_dir: str):
        self.base_dir = Path(base_dir)

    def build(self):
        financial_map = {}

        for file_path in self.base_dir.glob("*.json"):
            attribute = file_path.stem

            with open(file_path, "r", encoding="utf-8") as f:
                results = json.load(f)

            for item in results:
                legal_entity_id = item.get("legalEntityId")
                date = item.get("timestamp", {}).get("date", {})
                year = date.get("year")

                if not legal_entity_id or not year:
                    continue

                year = str(year)

                values = {
                    currency: obj.get("value")
                    for currency, obj in
                    item.get("data", {}).get("amount", {}).items()
                }

                fiscal_date = datetime(
                    date.get("year"),
                    date.get("month", 1),
                    date.get("day", 1),
                    tzinfo=timezone.utc
                )

                company_ids = item.get("companyIds") or [item.get("companyId")]

                for company_id in company_ids:
                    key = (company_id, legal_entity_id)

                    if key not in financial_map:
                        now = datetime.now(timezone.utc)
                        financial_map[key] = {
                            "companyId": [company_id],
                            "legalEntityId": legal_entity_id,
                            "data": {},
                            "createdAt": now,
                            "updatedAt": now
                        }

                    doc = financial_map[key]
                    doc["data"].setdefault(year, {})
                    doc["data"][year][attribute] = values
                    doc["data"][year]["fiscalDate"] = fiscal_date
                    doc["updatedAt"] = datetime.now(timezone.utc)
        return list(financial_map.values())
