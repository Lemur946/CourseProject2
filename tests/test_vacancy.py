import unittest
from src.vacancy import Vacancy


class TestVacancy(unittest.TestCase):

    def test_initialization(self):
        vacancy = Vacancy(
            vacancy_id='123',
            name='Developer',
            description='Great job!',
            url='http://example.com',
            salary={'from': 50000, 'to': 70000},
            area='New York'
        )

        self.assertEqual(vacancy.vacancy_id, '123')
        self.assertEqual(vacancy.name, 'Developer')
        self.assertEqual(vacancy.description, 'Great job!')
        self.assertEqual(vacancy.url, 'http://example.com')
        self.assertEqual(vacancy.salary_from, 50000)
        self.assertEqual(vacancy.salary_to, 70000)
        self.assertEqual(vacancy.area, 'New York')

    def test_salary_validation_none(self):
        vacancy_no_salary = Vacancy(
            vacancy_id='124',
            name='Tester',
            description='Testing job',
            url='http://example.com',
            salary=None,
            area='Los Angeles'
        )

        self.assertEqual(vacancy_no_salary.salary_from, 0)
        self.assertEqual(vacancy_no_salary.salary_to, 0)

    def test_salary_validation_partial(self):
        vacancy_partial_salary = Vacancy(
            vacancy_id='125',
            name='Designer',
            description='Creative job',
            url='http://example.com',
            salary={'from': 60000},
            area='San Francisco'
        )

        self.assertEqual(vacancy_partial_salary.salary_from, 60000)
        self.assertEqual(vacancy_partial_salary.salary_to, 0)

    def test_lt_operator(self):
        vacancy1 = Vacancy(
            vacancy_id='123',
            name='Developer',
            description='Great job!',
            url='http://example.com',
            salary={'from': 40000, 'to': 70000},  # ниже salary_from
            area='New York'
        )
        vacancy2 = Vacancy(
            vacancy_id='124',
            name='Tester',
            description='Another job',
            url='http://example.com',
            salary={'from': 50000, 'to': 50000},
            area='Los Angeles'
        )

        self.assertTrue(vacancy1 < vacancy2)

    def test_str_representation(self):
        vacancy = Vacancy(
            vacancy_id='123',
            name='Developer',
            description='Great job!',
            url='http://example.com',
            salary={'from': 50000, 'to': 70000},
            area='New York'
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


if __name__ == '__main__':
    unittest.main()
