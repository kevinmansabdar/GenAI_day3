from dataclasses import dataclass, asdict


@dataclass
class Task:
    id: int
    title: str
    done: bool = False

    def to_dict(self) -> dict:
        return asdict(self)

    @staticmethod
    def from_dict(d: dict) -> "Task":
        return Task(
            id=int(d.get("id")),
            title=str(d.get("title", "")).strip(),
            done=bool(d.get("done", False)),
        )
