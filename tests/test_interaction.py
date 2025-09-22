import unittest
from unittest.mock import patch, MagicMock
from src.interaction import user_interaction


class TestUserInteraction(unittest.TestCase):
    """
    Test class for checking user interaction with the user_interaction function.
    """

    @patch("builtins.input", side_effect=["developer", "6"])  # Search query  # Exit option
    @patch("builtins.print")
    @patch("src.interaction.HH")
    @patch("src.interaction.JSONSaver")
    def test_interaction_exit(
        self, MockJSONSaver: MagicMock, MockHH: MagicMock, mock_print: MagicMock, mock_input: MagicMock
    ) -> None:
        """
        Tests the scenario where the user enters a search query and then exits the program.
        """
        # Setting up mocks
        mock_hh_instance = MockHH.return_value
        mock_json_saver_instance = MockJSONSaver.return_value

        mock_hh_instance.load_vacancies.return_value = [
            {
                "vacancy_id": "1",
                "name": "Developer",
                "url": "http://example.com",
                "salary": {"from": 50000, "to": 70000, "currency": "USD"},
                "description": "Requirements",
                "area": "City 1",
            }
        ]

        mock_json_saver_instance.save_vacancies.return_value = None

        # Run the code under test
        user_interaction()

        # Check the correct call sequence
        mock_input.assert_any_call("Enter your search query for vacancies: ")
        mock_print.assert_any_call("Welcome to the job search program!")
        mock_print.assert_any_call("Jobs matching the query 'developer' have been saved to file.")
        mock_input.assert_any_call("Enter option number: ")
        mock_print.assert_any_call("Exit")


if __name__ == "__main__":
    unittest.main()
