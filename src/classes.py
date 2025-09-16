from abc import ABC

import requests

from src.abstract_classes import AbstractAPIHH
from requests.exceptions import RequestException

class HH(AbstractAPIHH):
    def __init__(self):
        self.__url = "https://api.hh.ru/vacancies"
        self.__params = {"text": "", "per_page": 50, "page": 0}

    def _connect(self):
        try:
            response = requests.get(self.__url, params=self.__params)
            response.raise_for_status()  # Возбуждает исключение при ошибочном статусе HTTP (например, 404, 500)
            return response.json()
        except RequestException as e:
            raise ConnectionError(f"Failed to connect to the HH API: {e}")

    def load_vacancies(self, text):
        self.__params["text"] = text
        all_vacancies = []
        while self.__params["page"] < 4:
            vacancies = self._connect()["items"]
            all_vacancies.extend(self.filter_vacancy(vacancies))
            self.__params["page"] += 1
        return all_vacancies

    @staticmethod
    def filter_vacancy(vacancies):
        all_vacancies = []
        for vacancy in vacancies:
            all_vacancies.append({"vacancy_id": vacancy["id"], "name": vacancy["name"], "url": vacancy["url"], "salary": vacancy["salary"],
                                  "description": vacancy["snippet"]["requirement"], "area": vacancy["area"]["name"]})
        return all_vacancies
