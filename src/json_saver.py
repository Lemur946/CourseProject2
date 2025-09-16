import json

from src.abstract_classes import JSONABC
from src.vacancy import Vacancy


class JSONSaver(JSONABC):
    def __init__(self, path="data/vacancies.json"):
        self.__path = path

    def get_vacancies(self) -> list[Vacancy]:
        try:
            with open(self.__path, "r", encoding="utf-8") as f:
                data = json.load(f)
            vacancies = [Vacancy(**vacancy) for vacancy in data]
        except FileNotFoundError:
            vacancies = []
        return vacancies

    def save_vacancies(self, vacancies: list[dict]):
        with open(self.__path, "w", encoding="utf-8") as f:
            json.dump(vacancies, f, ensure_ascii=False, indent=4)

    def delete_vacancies(self):
        open(self.__path, "w", encoding="utf-8").close()
