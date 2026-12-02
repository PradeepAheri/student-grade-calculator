"""A small command-line tool for calculating student grades."""

from dataclasses import dataclass


@dataclass(frozen=True)
class StudentResult:
    """Calculated results for one student's scores."""

    name: str
    scores: tuple[float, ...]
    average: float
    letter_grade: str
    passed: bool


def parse_scores(raw_scores: str) -> list[float]:
    """Parse comma-separated scores and ensure each is between 0 and 100."""
    parts = raw_scores.split(",")
    if not parts or any(not part.strip() for part in parts):
        raise ValueError("Enter one or more scores separated by commas.")

    try:
        scores = [float(part.strip()) for part in parts]
    except ValueError as error:
        raise ValueError("Scores must be numbers.") from error

    if any(score < 0 or score > 100 for score in scores):
        raise ValueError("Each score must be between 0 and 100.")
    return scores


def calculate_average(scores: list[float]) -> float:
    """Return the arithmetic mean of a non-empty list of scores."""
    if not scores:
        raise ValueError("At least one score is required.")
    if any(score < 0 or score > 100 for score in scores):
        raise ValueError("Each score must be between 0 and 100.")
    return sum(scores) / len(scores)


def get_letter_grade(average: float) -> str:
    """Convert an average score to a letter grade."""
    if not 0 <= average <= 100:
        raise ValueError("The average must be between 0 and 100.")
    if average >= 90:
        return "A"
    if average >= 80:
        return "B"
    if average >= 70:
        return "C"
    if average >= 60:
        return "D"
    return "F"


def evaluate_student(name: str, scores: list[float]) -> StudentResult:
    """Calculate a student's average, letter grade, and pass status."""
    clean_name = name.strip()
    if not clean_name:
        raise ValueError("Student name cannot be empty.")

    average = calculate_average(scores)
    return StudentResult(
        name=clean_name,
        scores=tuple(scores),
        average=average,
        letter_grade=get_letter_grade(average),
        passed=average >= 60,
    )


def main() -> None:
    """Collect a student's scores and print their result."""
    print("Student Grade Calculator")
    name = input("Student name: ")

    try:
        scores = parse_scores(input("Scores (comma-separated, 0-100): "))
        result = evaluate_student(name, scores)
    except ValueError as error:
        print(f"Error: {error}")
        return

    print(f"\nStudent: {result.name}")
    print(f"Average: {result.average:.2f}")
    print(f"Letter grade: {result.letter_grade}")
    print(f"Status: {'Pass' if result.passed else 'Fail'}")


if __name__ == "__main__":
    main()
