import unittest
import os
from src.json_saver import JSONSaver
from src.vacancy import Vacancy
from typing import List, Dict


class TestJSONSaver(unittest.TestCase):
    """
    Class for testing the functionality of JSONSaver, which saves, loads and deletes job data in JSON format.
    """

    def setUp(self) -> None:
        """
        Setup performed before each test. Uses a temporary file to store test data.
        """
        self.test_path: str = "test_vacancies.json"
        self.json_saver = JSONSaver(path=self.test_path)

    def tearDown(self) -> None:
        """
        Deletes the temporary file after each test, so that tests do not interfere with each other.
        """
        try:
            os.remove(self.test_path)
        except OSError:
            pass  # Ignore errors if the file does not exist

    def test_get_vacancies_file_not_found(self) -> None:
        """
        Checks that the get_vacancies method returns an empty list if the vacancies file is not found.
        """
        vacancies: List[Vacancy] = self.json_saver.get_vacancies()
        self.assertEqual(vacancies, [], "Should return an empty list if the file is not found.")

    def test_save_and_get_vacancies(self) -> None:
        """
        Checks saving and reading the list of vacancies via JSONSaver.
        Make sure that the data is saved and loaded correctly.
        """
        vacancy_dicts: List[Dict] = [
            {
                "vacancy_id": "1",
                "name": "Developer",
                "url": "http://example.com",
                "salary": {"from": 50000, "to": 70000, "currency": "USD", "gross": False},
                "description": "Job desc 1",
                "area": "Area 1",
            },
            {
                "vacancy_id": "2",
                "name": "Tester",
                "url": "http://example.com",
                "salary": {"from": 40000, "to": 60000, "currency": "USD", "gross": False},
                "description": "Job desc 2",
                "area": "Area 2",
            },
        ]
        self.json_saver.save_vacancies(vacancy_dicts)

        # Reading and checking saved vacancies
        vacancies = self.json_saver.get_vacancies()
        self.assertEqual(len(vacancies), 2)
        self.assertEqual(vacancies[0].name, "Developer")
        self.assertEqual(vacancies[1].name, "Tester")

    def test_delete_vacancies(self) -> None:
        """
        Checks that the delete_vacancies method clears the file data.
        """
        vacancy_dicts: List[Dict] = [
            {
                "vacancy_id": "1",
                "name": "Developer",
                "url": "http://example.com",
                "salary": {"from": 50000, "to": 70000, "currency": "USD", "gross": False},
                "description": "Job desc 1",
                "area": "Area 1",
            }
        ]
        self.json_saver.save_vacancies(vacancy_dicts)
        self.json_saver.delete_vacancies()  # Delete data

        # Make sure the file is empty
        with open(self.test_path, "r", encoding="utf-8") as f:
            data: str = f.read()
        self.assertEqual(data, "", "The file should be empty after deleting the contents.")


if __name__ == "__main__":
    unittest.main()
