from typing import List, Dict, Set
from models.Row import Row
from models.UserSummary import UserSummary

class ExpenseSplitter:

    def split(self, rows: List[Row], all_users: Set[str]) -> Dict[str, UserSummary]:
        result = {user: UserSummary() for user in all_users}

        for row in rows:
            applicable_users = self._resolve_users(row, all_users)

            if not applicable_users:
                continue

            split_cost = row.price / len(applicable_users)

            for user in applicable_users:
                result[user].add_item(row.item, split_cost)

        return result

    def _resolve_users(self, row: Row, all_users: Set[str]) -> Set[str]:
        if row.users.lower() == "all":
            users = set(all_users)
            self._remove_exceptions(users, row.exceptions)
            return users
        else:
            return {u.strip() for u in row.users.split(",")}

    def _remove_exceptions(self, users: Set[str], exceptions: str):
        if not exceptions:
            return

        for ex in exceptions.split(","):
            users.discard(ex.strip())