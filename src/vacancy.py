from typing import Optional, Dict


class Vacancy:
    """
    The Vacancy class represents a job opening with basic information such as title,
    description, URL, salary, and location.
    """

    __slots__ = ("vacancy_id", "name", "description", "url", "salary_from", "salary_to", "area")

    def __init__(
        self,
        vacancy_id: str,
        name: str,
        description: str,
        url: str,
        salary: Optional[Dict[str, Optional[int]]],
        area: str,
    ) -> None:
        """
        Initializes a Vacancy object with detailed information.
        """
        self.vacancy_id = vacancy_id
        self.name = name
        self.description = description
        self.url = url
        self.__validate_salary(salary)
        self.area = area

    def __validate_salary(self, salary: Optional[Dict[str, Optional[int]]]) -> None:
        """
        Validation and setting of salary values. If salary is not specified, default values are set.
        """
        if not salary:
            self.salary_from = 0
            self.salary_to = 0
        else:
            self.salary_from = salary.get("from") if salary.get("from") else 0
            self.salary_to = salary.get("to") if salary.get("to") else 0

    def __lt__(self, other: "Vacancy") -> bool:
        """
        Salary comparison based on lower sorting limit.
        """
        return self.salary_from < other.salary_to

    def __str__(self) -> str:
        """
        String representation of Vacancy.
        """
        return f"""Vacancy title: {self.name}
Link to vacancy: {self.url}
Vacancy description: {self.description}
Salary from: {self.salary_from}
Salary to: {self.salary_to}
Location of the vacancy: {self.area}
"""
