from typing import List, Dict, Any


def filter_by_salary_range(vacancies: List[Dict[str, Any]], min_salary: int, max_salary: int) -> List[Dict[str, Any]]:
    """
    Filters vacancies by a specified salary range.
    """
    return [
        v for v in vacancies
        if v.get("salary") and
           (v["salary"].get("from", 0) or 0) >= min_salary and
           (v["salary"].get("from", 0) or 0) <= max_salary
    ]


def filter_by_keyword(vacancies: List[Dict[str, Any]], keyword: str) -> List[Dict[str, Any]]:
    """
    Filters vacancies by a specified keyword.
    """
    return [
        v for v in vacancies
        if v["description"] and keyword.lower() in v["description"].lower()
    ]


def filter_by_city(vacancies: List[Dict[str, Any]], city: str) -> List[Dict[str, Any]]:
    """
    Filters vacancies by a specified city.
    """
    return [
        v for v in vacancies
        if v.get("area", "").lower() == city.lower()
    ]
