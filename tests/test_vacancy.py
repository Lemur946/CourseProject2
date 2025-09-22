import unittest
from src.vacancy import Vacancy


class TestVacancy(unittest.TestCase):
    """
    Test class to test the functionality of the Vacancy class.
    """

    def test_initialization(self) -> None:
        """
        Tests the correct initialization of the Vacancy object with full salary information.
        """
        vacancy = Vacancy(
            vacancy_id="123",
            name="Developer",
            description="Great job!",
            url="http://example.com",
            salary={"from": 50000, "to": 70000},
            area="New York",
        )
        # Checking if attributes are initialized correctly
        self.assertEqual(vacancy.vacancy_id, "123")
        self.assertEqual(vacancy.name, "Developer")
        self.assertEqual(vacancy.description, "Great job!")
        self.assertEqual(vacancy.url, "http://example.com")
        self.assertEqual(vacancy.salary_from, 50000)
        self.assertEqual(vacancy.salary_to, 70000)
        self.assertEqual(vacancy.area, "New York")

    def test_salary_validation_none(self) -> None:
        """
        Tests salary validation functionality when none is provided.
        """
        vacancy_no_salary = Vacancy(
            vacancy_id="124",
            name="Tester",
            description="Testing job",
            url="http://example.com",
            salary=None,
            area="Los Angeles",
        )

        self.assertEqual(vacancy_no_salary.salary_from, 0)
        self.assertEqual(vacancy_no_salary.salary_to, 0)

    def test_salary_validation_partial(self) -> None:
        """
        Tests salary validation functionality when partial salary is provided.
        """
        vacancy_partial_salary = Vacancy(
            vacancy_id="125",
            name="Designer",
            description="Creative job",
            url="http://example.com",
            salary={"from": 60000},
            area="San Francisco",
        )

        self.assertEqual(vacancy_partial_salary.salary_from, 60000)
        self.assertEqual(vacancy_partial_salary.salary_to, 0)

    def test_lt_operator(self) -> None:
        """
        Tests lt operator functionality.
        """
        vacancy1 = Vacancy(
            vacancy_id="123",
            name="Developer",
            description="Great job!",
            url="http://example.com",
            salary={"from": 40000, "to": 70000},
            area="New York",
        )
        vacancy2 = Vacancy(
            vacancy_id="124",
            name="Tester",
            description="Another job",
            url="http://example.com",
            salary={"from": 50000, "to": 50000},
            area="Los Angeles",
        )

        self.assertTrue(vacancy1 < vacancy2)

    def test_str_representation(self) -> None:
        """
        Tests the string representation of the Vacancy object.
        """
        vacancy = Vacancy(
            vacancy_id="123",
            name="Developer",
            description="Great job!",
            url="http://example.com",
            salary={"from": 50000, "to": 70000},
            area="New York",
        )

        expected_string = (
            "Vacancy title: Developer\n"
            "Link to vacancy: http://example.com\n"
            "Vacancy description: Great job!\n"
            "Salary from: 50000\n"
            "Salary to: 70000\n"
            "Location of the vacancy: New York\n"
        )

        self.assertEqual(str(vacancy), expected_string)


if __name__ == "__main__":
    unittest.main()
