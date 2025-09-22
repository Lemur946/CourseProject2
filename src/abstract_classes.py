from abc import ABC, abstractmethod
from typing import Any, List, Dict


class AbstractAPIHH(ABC):
    """
    Abstract class for interacting with HeadHunter API.
    """

    @abstractmethod
    def _connect(self) -> Any:
        """
        Establishes a connection to the API.
        """
        pass

    @abstractmethod
    def load_vacancies(self, text: str) -> List[Dict[str, Any]]:
        """
        Loads vacancies from the API based on a given text query.
        """
        pass


class JSONABC(ABC):
    """
    Abstract class for interacting with HeadHunter JSON API.
    """

    @abstractmethod
    def get_vacancies(self) -> List[Dict[str, Any]]:
        """
        Gets vacancies from the API based on a given text query.
        """
        pass

    @abstractmethod
    def save_vacancies(self, vacancies: List[Dict[str, Any]]) -> None:
        """
        Saves vacancies from the API based on a given text query.
        """
        pass

    @abstractmethod
    def delete_vacancies(self) -> None:
        """
        Deletes vacancies from the API based on a given text query.
        """
        pass
