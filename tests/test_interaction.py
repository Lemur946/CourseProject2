import unittest
from unittest.mock import patch, MagicMock
from io import StringIO
from src.interaction import user_interaction


class TestUserInteraction(unittest.TestCase):
    @patch('builtins.input', side_effect=[
        'developer',  # Поисковый запрос
        '6'  # Опция выхода
    ])
    @patch('builtins.print')
    @patch('src.interaction.HH')
    @patch('src.interaction.JSONSaver')
    def test_interaction_exit(self, MockJSONSaver, MockHH, mock_print, mock_input):
        # Настройка моков
        mock_hh_instance = MockHH.return_value
        mock_json_saver_instance = MockJSONSaver.return_value

        mock_hh_instance.load_vacancies.return_value = [
            {"vacancy_id": "1", "name": "Developer", "url": "http://example.com",
             "salary": {"from": 50000, "to": 70000, "currency": "USD"}, "description": "Requirements", "area": "City 1"}
        ]

        mock_json_saver_instance.save_vacancies.return_value = None

        # Запуск тестируемого кода
        user_interaction()

        # Проверка правильной последовательности вызовов
        mock_input.assert_any_call("Введите поисковый запрос для вакансий: ")
        mock_print.assert_any_call("Вас приветствует программа поиска вакансий!")
        mock_print.assert_any_call("Вакансии по запросу 'developer' сохранены в файле.")
        mock_input.assert_any_call("Введите номер опции: ")
        mock_print.assert_any_call("Выход")


if __name__ == '__main__':
    unittest.main()
