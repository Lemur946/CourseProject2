import requests
from typing import List, Dict, Any
from src.abstract_classes import AbstractAPIHH
from requests.exceptions import RequestException


class HH(AbstractAPIHH):
    """
    The HH class implements the AbstractAPIHH interface to connect to the HeadHunter API
    and download vacancies from the site according to specified criteria.
    """

    def __init__(self) -> None:
        """
        Initialize the HH class.
        """
        self.__url: str = "https://api.hh.ru/vacancies"
        self.__params: Dict[str, Any] = {"text": "", "per_page": 50, "page": 0}

    def _connect(self) -> Dict:
        """
        Connect to the HeadHunter API.
        """
        try:
            response = requests.get(self.__url, params=self.__params)
            response.raise_for_status()  # Raises an exception on HTTP error status (e.g. 404, 500)
            return response.json()
        except RequestException as e:
            raise ConnectionError(f"Failed to connect to the HH API: {e}")

    def load_vacancies(self, text: str) -> List[Dict]:
        """
        Load the vacancies from the JSON file.
        """
        self.__params["text"] = text
        all_vacancies: List[Dict] = []
        while self.__params["page"] < 4:  # Gets up to 4 pages of results
            vacancies = self._connect()["items"]
            all_vacancies.extend(self.filter_vacancy(vacancies))
            self.__params["page"] += 1
        return all_vacancies

    @staticmethod
    def filter_vacancy(vacancies: List[Dict]) -> List[Dict]:
        """
        Filter vacancies according to specified criteria.
        """
        all_vacancies: List[Dict] = []
        for vacancy in vacancies:
            all_vacancies.append(
                {
                    "vacancy_id": vacancy["id"],
                    "name": vacancy["name"],
                    "url": vacancy["url"],
                    "salary": vacancy["salary"],
                    "description": vacancy["snippet"]["requirement"],
                    "area": vacancy["area"]["name"],
                }
            )
        return all_vacancies
