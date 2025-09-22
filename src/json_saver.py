import json
from typing import List, Any
from src.abstract_classes import JSONABC
from src.vacancy import Vacancy


class JSONSaver(JSONABC):
    """
    The JSONSaver class implements the JSONABC interface and provides methods for saving,
    retrieving, and deleting job data from a JSON file.
    """

    def __init__(self, path: str = "data/vacancies.json") -> None:
        """
        Initialize the JSONSaver class.
        """
        self.__path: str = path

    def get_vacancies(self) -> list[dict[str, Any]]:
        """
        Retrieve the list of vacancies from the JSON file.
        """
        try:
            with open(self.__path, "r", encoding="utf-8") as f:
                data = json.load(f)
            vacancies: List[Vacancy] = [
                Vacancy(**vacancy) for vacancy in data
            ]  # Convert each dictionary into a Vacancy object
        except FileNotFoundError:
            vacancies = []  # Returns an empty list if the file is not found
        return vacancies

    def save_vacancies(self, vacancies: list[dict]) -> None:
        """
        Save the list of vacancies to the JSON file.
        """
        with open(self.__path, "w", encoding="utf-8") as f:
            json.dump(
                vacancies, f, ensure_ascii=False, indent=4
            )  # Writes JSON data to a file with indents for readability

    def delete_vacancies(self) -> None:
        """Delete the list of vacancies from the JSON file."""
        open(self.__path, "w", encoding="utf-8").close()
