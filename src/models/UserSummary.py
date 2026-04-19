from dataclasses import dataclass, field
from typing import List

@dataclass
class UserSummary:
    items: List[str] = field(default_factory=list)
    total: float = 0.0

    def add_item(self, item: str, cost: float):
        self.items.append(item)
        self.total += cost