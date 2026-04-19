import pandas as pd
from typing import List, Set
from models.Row import Row

class DataLoader:

    def load(self, file_path: str, all_users: Set[str]) -> List[Row]:
        df = pd.read_csv(file_path)

        # Normalize missing values
        df = df.fillna("")

        rows = []

        for _, r in df.iterrows():
            row = Row(
                item=str(r["item"]).strip(),
                price=float(r["price"]),
                users=str(r["users"]).strip(),
                exceptions=str(r.get("exceptions", "")).strip()
            )

            rows.append(row)

            self._extract_users(row.users, all_users)
            self._extract_users(row.exceptions, all_users)

        return rows

    def _extract_users(self, field: str, users: Set[str]):
        if not field or field.lower() == "all":
            return

        for u in field.split(","):
            users.add(u.strip())