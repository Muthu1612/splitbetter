import pandas as pd
from typing import Dict
from models import UserSummary

class CsvWriter:

    def write(self, data: Dict[str, UserSummary], file_path: str):
        rows = []

        for user, summary in data.items():
            rows.append({
                "user": user,
                "items": ",".join(summary.items),  # flatten list
                "total_cost": round(summary.total, 2)
            })

        df = pd.DataFrame(rows)
        df.to_csv(file_path, index=False)