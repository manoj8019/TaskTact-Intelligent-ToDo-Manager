from dataclasses import dataclass
from datetime import date

@dataclass
class Task:
    id: int
    title: str
    description: str = ""
    category: str = "General"
    priority: str = "Medium"
    difficulty: str = "Medium"
    estimated_minutes: int = 30
    deadline: date | None = None
    energy: str = "Medium"
    status: str = "Pending"
    created_at: str = ""
    completed_at: str | None = None

    @classmethod
    def from_row(cls, row):
        values = dict(row)
        if values.get("deadline"):
            values["deadline"] = date.fromisoformat(values["deadline"])
        return cls(**values)
