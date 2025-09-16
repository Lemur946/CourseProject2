import unittest
from unittest.mock import patch, Mock

import requests

from src.classes import HH  # Используйте правильный путь к вашему классу

class TestHH(unittest.TestCase):

    @patch('src.classes.requests.get')  # Импортируйте правильный модуль для имитации
    def test_connect_success(self, mock_get):
        mock_response = Mock()
        mock_response.json.return_value = {"items": [{"id": "123", "name": "Developer", "url": "http://example.com", "salary": {"from": 50000, "to": 70000, "currency": "USD"}, "snippet": {"requirement": "Python"}, "area": {"name": "Area 1"}}]}
        mock_response.raise_for_status = Mock()
        mock_get.return_value = mock_response

        hh = HH()
        result = hh._connect()
        self.assertIn("items", result)

    @patch('src.classes.requests.get')
    def test_connect_failure(self, mock_get):
        mock_get.side_effect = requests.exceptions.RequestException("Network error")
        hh = HH()
        with self.assertRaises(ConnectionError):
            hh._connect()

    @patch('src.classes.HH._connect')
    def test_load_vacancies(self, mock_connect):
        mock_connect.return_value = {
            "items": [
                {"id": "123", "name": "Developer", "url": "http://example.com", "salary": {"from": 50000, "to": 70000, "currency": "USD"}, "snippet": {"requirement": "Python"}, "area": {"name": "Area 1"}}
            ]
        }

        hh = HH()
        vacancies = hh.load_vacancies("Developer")
        self.assertEqual(len(vacancies), 4)
        self.assertEqual(vacancies[0]["name"], "Developer")

    def test_filter_vacancy(self):
        vacancies = [
            {"id": "123", "name": "Developer", "url": "http://example.com", "salary": {"from": 50000, "to": 70000, "currency": "USD"}, "snippet": {"requirement": "Python"}, "area": {"name": "Area 1"}}
        ]
        filtered_vacancies = HH.filter_vacancy(vacancies)
        self.assertEqual(filtered_vacancies[0]["name"], "Developer")
        self.assertEqual(filtered_vacancies[0]["area"], "Area 1")

if __name__ == '__main__':
    unittest.main()