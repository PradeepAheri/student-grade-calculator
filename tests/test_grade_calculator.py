import unittest

from grade_calculator import (
    calculate_average,
    evaluate_student,
    get_letter_grade,
    parse_scores,
)


class ParseScoresTests(unittest.TestCase):
    def test_parses_comma_separated_scores(self):
        self.assertEqual(parse_scores("80, 90.5, 100"), [80.0, 90.5, 100.0])

    def test_rejects_empty_or_incomplete_input(self):
        for raw_scores in ("", "80,,90", ",80", "80,"):
            with self.subTest(raw_scores=raw_scores):
                with self.assertRaises(ValueError):
                    parse_scores(raw_scores)

    def test_rejects_non_numeric_scores(self):
        with self.assertRaisesRegex(ValueError, "must be numbers"):
            parse_scores("80, absent")

    def test_rejects_scores_outside_valid_range(self):
        for raw_scores in ("-1", "101"):
            with self.subTest(raw_scores=raw_scores):
                with self.assertRaisesRegex(ValueError, "between 0 and 100"):
                    parse_scores(raw_scores)


class GradeCalculationTests(unittest.TestCase):
    def test_calculates_average(self):
        self.assertEqual(calculate_average([80, 90, 100]), 90)

    def test_average_requires_scores(self):
        with self.assertRaisesRegex(ValueError, "At least one score"):
            calculate_average([])

    def test_maps_grade_boundaries(self):
        expected_grades = {
            90: "A",
            80: "B",
            70: "C",
            60: "D",
            59.99: "F",
        }
        for average, expected in expected_grades.items():
            with self.subTest(average=average):
                self.assertEqual(get_letter_grade(average), expected)

    def test_rejects_average_outside_valid_range(self):
        for average in (-1, 101):
            with self.subTest(average=average):
                with self.assertRaises(ValueError):
                    get_letter_grade(average)

    def test_evaluates_student_and_trims_name(self):
        result = evaluate_student("  Alex  ", [70, 80, 90])
        self.assertEqual(result.name, "Alex")
        self.assertEqual(result.average, 80)
        self.assertEqual(result.letter_grade, "B")
        self.assertTrue(result.passed)

    def test_student_fails_when_average_is_below_60(self):
        result = evaluate_student("Sam", [50, 59])
        self.assertFalse(result.passed)

    def test_rejects_blank_student_name(self):
        with self.assertRaisesRegex(ValueError, "name cannot be empty"):
            evaluate_student("  ", [80])


if __name__ == "__main__":
    unittest.main()
