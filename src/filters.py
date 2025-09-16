def filter_by_salary_range(vacancies, min_salary, max_salary):
    return [
        v for v in vacancies
        if v.get("salary") and
           (v["salary"].get("from", 0) or 0) >= min_salary and
           (v["salary"].get("from", 0) or 0) <= max_salary
    ]


def filter_by_keyword(vacancies, keyword):
    return [
        v for v in vacancies
        if v["description"] and keyword.lower() in v["description"].lower()
    ]


def filter_by_city(vacancies, city):
    return [
        v for v in vacancies
        if v.get("area", "").lower() == city.lower()
    ]
