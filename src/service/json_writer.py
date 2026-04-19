import json
from typing import Dict
from models.UserSummary import UserSummary

class JsonWriter:

    def write(self, data: Dict[str, UserSummary], file_path: str):
        serializable = {
            user: {
                "items": summary.items,
                "total": round(summary.total, 2)
            }
            for user, summary in data.items()
        }

        with open(file_path, "w") as f:
            json.dump(serializable, f, indent=2)