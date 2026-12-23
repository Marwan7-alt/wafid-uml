"""Loads the data and ranks faculties for a student."""
import csv
from pathlib import Path

from models import Faculty, Student, University

DATA_FILE = Path(__file__).parent / "data" / "faculties.csv"


class Recommender:
    def __init__(self, path: Path = DATA_FILE):
        self.faculties: list[Faculty] = []
        universities: dict[str, University] = {}
        with open(path, newline="", encoding="utf-8-sig") as file:
            for row in csv.DictReader(file):
                uni = universities.setdefault(
                    row["university"],
                    University(row["university"], row["city"],
                               row["housing_areas"].split(";")),
                )
                self.faculties.append(Faculty(
                    row["faculty"], row["major"], float(row["min_percent"]), uni))

    def majors(self) -> list[str]:
        return sorted({f.major for f in self.faculties})

    def recommend(self, student: Student, limit: int = 5) -> list[Faculty]:
        """Faculties the student qualifies for, highest threshold first."""
        matches = [f for f in self.faculties if f.accepts(student)]
        return sorted(matches, key=lambda f: f.min_percent, reverse=True)[:limit]
