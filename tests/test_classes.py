import unittest
from unittest.mock import patch, Mock
import requests

from src.classes import HH


class TestHH(unittest.TestCase):
    """
    Tests to check the functionality of the HH class working with the HeadHunter API.
    """

    @patch("src.classes.requests.get")
    def test_connect_success(self, mock_get: Mock) -> None:
        """
        Test to connect to the HeadHunter API.
        """
        mock_response = Mock()
        mock_response.json.return_value = {
            "items": [
                {
                    "id": "123",
                    "name": "Developer",
                    "url": "http://example.com",
                    "salary": {"from": 50000, "to": 70000, "currency": "USD"},
                    "snippet": {"requirement": "Python"},
                    "area": {"name": "Area 1"},
                }
            ]
        }
        mock_response.raise_for_status = Mock()
        mock_get.return_value = mock_response

        hh = HH()
        result = hh._connect()
        self.assertIn("items", result)

    @patch("src.classes.requests.get")
    def test_connect_failure(self, mock_get: Mock) -> None:
        """
        Checks error handling when trying to connect to the HH API.
        """
        mock_get.side_effect = requests.exceptions.RequestException("Network error")
        hh = HH()
        with self.assertRaises(ConnectionError):
            hh._connect()

    @patch("src.classes.HH._connect")
    def test_load_vacancies(self, mock_connect: Mock) -> None:
        """
        Test to load the list of vacancies from the JSON file.
        """
        mock_connect.return_value = {
            "items": [
                {
                    "id": "123",
                    "name": "Developer",
                    "url": "http://example.com",
                    "salary": {"from": 50000, "to": 70000, "currency": "USD"},
                    "snippet": {"requirement": "Python"},
                    "area": {"name": "Area 1"},
                }
            ]
        }

        hh = HH()
        vacancies = hh.load_vacancies("Developer")
        self.assertEqual(len(vacancies), 4)  # Checking results
        self.assertEqual(vacancies[0]["name"], "Developer")

    def test_filter_vacancy(self) -> None:
        """
        Test to filter the list of vacancies from the JSON file.
        """
        vacancies = [
            {
                "id": "123",
                "name": "Developer",
                "url": "http://example.com",
                "salary": {"from": 50000, "to": 70000, "currency": "USD"},
                "snippet": {"requirement": "Python"},
                "area": {"name": "Area 1"},
            }
        ]
        filtered_vacancies = HH.filter_vacancy(vacancies)
        # Checking filtered data
        self.assertEqual(filtered_vacancies[0]["name"], "Developer")
        self.assertEqual(filtered_vacancies[0]["area"], "Area 1")


if __name__ == "__main__":
    unittest.main()
