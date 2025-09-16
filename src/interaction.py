from src.json_saver import JSONSaver
from src.classes import HH
from src.vacancy import Vacancy
from src.filters import filter_by_salary_range, filter_by_keyword, filter_by_city
from typing import List, Dict, Any


def user_interaction() -> None:
    """
    Basic user interaction function for searching and filtering vacancies
    using HeadHunter API and JSONSaver functionality for saving/deleting data.
    """
    hh = HH()
    json_saver = JSONSaver()

    print("Welcome to the job search program!")
    search_query: str = input("Enter your search query for vacancies: ")

    try:
        # Receiving vacancies on request and saving them
        vacancies: List[Dict[str, Any]] = hh.load_vacancies(search_query)
        json_saver.save_vacancies(vacancies)
        print(f"Jobs matching the query '{search_query}' have been saved to file.")
    except ConnectionError as e:
        print("Connection error: Unable to retrieve vacancies.")
        print(str(e))
        return

    while True:
        print("\nSelect an option:")
        print("1. Get top vacancies by salary")
        print("2. Get vacancies by keyword in description")
        print("3. Filter vacancies by salary range")
        print("4. Filter vacancies by city")
        print("5. Clear vacancies file")
        print("6. Exit")

        choice: str = input("Enter option number:")

        if choice == "1":
            try:
                # Display top N vacancies by salary
                N: int = int(input("Enter number N for top N vacancies by salary:"))
                sorted_vacancies = sorted(
                    vacancies,
                    key=lambda x: (x.get("salary") or {}).get("from", 0) or 0,
                    reverse=True
                )
                top_vacancies = sorted_vacancies[:N]
                if top_vacancies:
                    for v in top_vacancies:
                        print(Vacancy(**v))
                else:
                    print("There is no data to display.")
            except ValueError:
                print("Please enter a valid number.")

        elif choice == "2":
            # Filter vacancies by keyword
            keyword: str = input("Enter a keyword to search job descriptions: ")
            matching_vacancies = filter_by_keyword(vacancies, keyword)
            if matching_vacancies:
                for v in matching_vacancies:
                    print(Vacancy(**v))
            else:
                print("No matching vacancies found.")

        elif choice == "3":
            try:
                # Filter vacancies by salary range
                min_salary: int = int(input("Enter minimum salary: "))
                max_salary: int = int(input("Enter maximum salary: "))
                salary_filtered_vacancies = filter_by_salary_range(vacancies, min_salary, max_salary)
                if salary_filtered_vacancies:
                    for v in salary_filtered_vacancies:
                        print(Vacancy(**v))
                else:
                    print("No vacancies found matching salary.")
            except ValueError:
                print("Please enter valid numeric values for the salary range.")

        elif choice == "4":
            # Filter vacancies by city
            city: str = input("Enter the city name to filter vacancies:")
            city_filtered_vacancies = filter_by_city(vacancies, city)
            if city_filtered_vacancies:
                for v in city_filtered_vacancies:
                    print(Vacancy(**v))
            else:
                print(f"No vacancies found in {city}.")

        elif choice == "5":
            # Cleaning up the vacancies file
            json_saver.delete_vacancies()
            print("The job posting file has been successfully cleared.")

        elif choice == "6":
            # Ending the program
            print("Exit")
            break

        else:
            print("Please select the correct option.")
