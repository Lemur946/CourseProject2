import unittest
from src.filters import filter_by_salary_range, filter_by_keyword, filter_by_city


class TestFilters(unittest.TestCase):

    def setUp(self):
        self.vacancies = [
            {
                "id": "1",
                "name": "Developer",
                "url": "http://example.com",
                "salary": {"from": 50000, "to": 70000, "currency": "USD"},
                "description": "Python developer",
                "area": "New York"
            },
            {
                "id": "2",
                "name": "Designer",
                "url": "http://example.com",
                "salary": {"from": 40000, "to": 60000, "currency": "USD"},
                "description": "Graphic designer",
                "area": "Los Angeles"
            },
            {
                "id": "3",
                "name": "Manager",
                "url": "http://example.com",
                "salary": None,
                "description": "Team manager",
                "area": "New York"
            }
        ]

    def test_filter_by_salary_range(self):
        # Case with specified salary range
        filtered_vacancies = filter_by_salary_range(self.vacancies, 45000, 65000)
        self.assertEqual(len(filtered_vacancies), 1)

        # Case where no vacancies fall within the range
        filtered_vacancies = filter_by_salary_range(self.vacancies, 80000, 100000)
        self.assertEqual(len(filtered_vacancies), 0)

    def test_filter_by_keyword(self):
        # Case where keyword matches in description
        filtered_vacancies = filter_by_keyword(self.vacancies, "Python")
        self.assertEqual(len(filtered_vacancies), 1)
        self.assertEqual(filtered_vacancies[0]['name'], "Developer")

        # Case with no matching keyword
        filtered_vacancies = filter_by_keyword(self.vacancies, "Nonexistent")
        self.assertEqual(len(filtered_vacancies), 0)

    def test_filter_by_city(self):
        # Case with city matching
        filtered_vacancies = filter_by_city(self.vacancies, "New York")
        self.assertEqual(len(filtered_vacancies), 2)

        # Case where no vacancies are found for a given city
        filtered_vacancies = filter_by_city(self.vacancies, "Chicago")
        self.assertEqual(len(filtered_vacancies), 0)


if __name__ == '__main__':
    unittest.main()
