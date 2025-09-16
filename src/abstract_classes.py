from abc import ABC, abstractmethod


class AbstractAPIHH(ABC):
    @abstractmethod
    def _connect(self):
        pass

    @abstractmethod
    def load_vacancies(self, text):
        pass


class JSONABC(ABC):
    @abstractmethod
    def get_vacancies(self):
        pass

    @abstractmethod
    def save_vacancies(self, vacancies):
        pass

    @abstractmethod
    def delete_vacancies(self):
        pass
