from dataclasses import dataclass, field
from typing import List

@dataclass
class Row:
    item: str
    price: float
    users: str
    exceptions: str = ""

