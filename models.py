"""Classes that match the UML class diagram."""
from dataclasses import dataclass, field


@dataclass
class Student:
    name: str
    nationality: str
    percent: float
    major: str

    def __post_init__(self):
        if not 0 <= self.percent <= 100:
            raise ValueError("percent must be between 0 and 100")


@dataclass
class University:
    name: str
    city: str
    housing_areas: list[str] = field(default_factory=list)


@dataclass
class Faculty:
    name: str
    major: str
    min_percent: float
    university: University

    def accepts(self, student: Student) -> bool:
        return student.major == self.major and student.percent >= self.min_percent
