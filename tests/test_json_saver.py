import unittest
import os
import json
from src.json_saver import JSONSaver
from src.vacancy import Vacancy


class TestJSONSaver(unittest.TestCase):

    def setUp(self):
        # Используем временный файл для тестов
        self.test_path = 'test_vacancies.json'
        self.json_saver = JSONSaver(path=self.test_path)

    def tearDown(self):
        # Удалить тестовый файл после тестов
        try:
            os.remove(self.test_path)
        except OSError:
            pass

    def test_get_vacancies_file_not_found(self):
        vacancies = self.json_saver.get_vacancies()
        self.assertEqual(vacancies, [], "Должен вернуть пустой список, если файл не найден")

    def test_save_and_get_vacancies(self):
        vacancy_dicts = [
            {"vacancy_id": "1", "name": "Developer", "url": "http://example.com",
             "salary": {"from": 50000, "to": 70000, "currency": "USD", "gross": False}, "description": "Job desc 1",
             "area": "Area 1"},
            {"vacancy_id": "2", "name": "Tester", "url": "http://example.com",
             "salary": {"from": 40000, "to": 60000, "currency": "USD", "gross": False}, "description": "Job desc 2",
             "area": "Area 2"}
        ]
        self.json_saver.save_vacancies(vacancy_dicts)

        # Чтение и проверка сохраненных вакансий
        vacancies = self.json_saver.get_vacancies()
        self.assertEqual(len(vacancies), 2)
        self.assertEqual(vacancies[0].name, "Developer")
        self.assertEqual(vacancies[1].name, "Tester")

    def test_delete_vacancies(self):
        vacancy_dicts = [
            {"vacancy_id": "1", "name": "Developer", "url": "http://example.com",
             "salary": {"from": 50000, "to": 70000, "currency": "USD", "gross": False}, "description": "Job desc 1",
             "area": "Area 1"}
        ]
        self.json_saver.save_vacancies(vacancy_dicts)

        # Удалить данные
        self.json_saver.delete_vacancies()

        # Убедиться, что файл пуст
        with open(self.test_path, "r", encoding="utf-8") as f:
            data = f.read()
        self.assertEqual(data, "", "Файл должен быть пуст после удаления содержимого")


if __name__ == '__main__':
    unittest.main()
