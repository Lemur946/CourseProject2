from src.json_saver import JSONSaver
from src.classes import HH
from src.vacancy import Vacancy
from src.filters import filter_by_salary_range, filter_by_keyword, filter_by_city


def user_interaction():
    hh = HH()
    json_saver = JSONSaver()

    print("Вас приветствует программа поиска вакансий!")
    search_query = input("Введите поисковый запрос для вакансий: ")

    try:
        vacancies = hh.load_vacancies(search_query)
        json_saver.save_vacancies(vacancies)
        print(f"Вакансии по запросу '{search_query}' сохранены в файле.")
    except ConnectionError as e:
        print("Ошибка подключения: Не удалось получить вакансии.")
        print(str(e))
        return

    while True:
        print("\nВыберите опцию:")
        print("1. Получить топ N вакансий по зарплате")
        print("2. Получить вакансии по ключевому слову в описании")
        print("3. Фильтрация вакансий по диапазону зарплат")
        print("4. Фильтрация вакансий по городам")
        print("5. Очистить файл вакансий")
        print("6. Выход")

        choice = input("Введите номер опции: ")

        if choice == "1":
            try:
                N = int(input("Введите число N для топ N вакансий по зарплате: "))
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
                    print("Нет данных для отображения.")
            except ValueError:
                print("Пожалуйста, введите корректное число.")

        elif choice == "2":
            keyword = input("Введите ключевое слово для поиска в описаниях вакансий: ")
            matching_vacancies = filter_by_keyword(vacancies, keyword)
            if matching_vacancies:
                for v in matching_vacancies:
                    print(Vacancy(**v))
            else:
                print("Подходящих вакансий не найдено.")

        elif choice == "3":
            try:
                min_salary = int(input("Введите минимальную зарплату: "))
                max_salary = int(input("Введите максимальную зарплату: "))
                salary_filtered_vacancies = filter_by_salary_range(vacancies, min_salary, max_salary)
                if salary_filtered_vacancies:
                    for v in salary_filtered_vacancies:
                        print(Vacancy(**v))
                else:
                    print("Вакансий, подходящих по зарплате, не найдено.")
            except ValueError:
                print("Пожалуйста, введите корректные числовые значения для диапазона зарплат.")

        elif choice == "4":
            city = input("Введите название города для фильтрации вакансий: ")
            city_filtered_vacancies = filter_by_city(vacancies, city)
            if city_filtered_vacancies:
                for v in city_filtered_vacancies:
                    print(Vacancy(**v))
            else:
                print(f"Вакансий в городе {city} не найдено.")

        elif choice == "5":
            json_saver.delete_vacancies()
            print("Файл с вакансиями успешно очищен.")

        elif choice == "6":
            print("Выход")
            break

        else:
            print("Пожалуйста, выберите корректный вариант.")
