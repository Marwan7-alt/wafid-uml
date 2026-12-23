"""Run this file in Visual Studio Code."""
from models import Student
from recommender import Recommender


def main():
    recommender = Recommender()
    majors = recommender.majors()

    print("International Students in Egypt")
    print("NOTE: thresholds are SAMPLE values, not official Tansik data.\n")
    name = input("Name: ").strip()
    nationality = input("Nationality: ").strip()
    for number, major in enumerate(majors, 1):
        print(f"  {number}. {major}")
    try:
        choice = int(input("Choose a major (number): "))
        if not 1 <= choice <= len(majors):
            raise ValueError("there is no major with that number")
        percent = float(input("High school percentage: ").replace("%", ""))
        student = Student(name, nationality, percent, majors[choice - 1])
    except ValueError as error:
        print(f"Invalid input: {error}")
        return

    results = recommender.recommend(student)
    if not results:
        print("No faculty matches this percentage. Try another major.")
        return
    for rank, f in enumerate(results, 1):
        print(f"\n{rank}. {f.name} - {f.university.name} ({f.university.city})")
        print(f"   Minimum: {f.min_percent}%")
        print(f"   Housing: {', '.join(f.university.housing_areas)}")


if __name__ == "__main__":
    main()
