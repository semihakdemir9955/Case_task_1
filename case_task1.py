import datetime

def get_day_of_week(date_obj):
    days = ["Понедельник", "Вторник", "Среда", "Четверг", "Пятница", "Суббота", "Воскресенье"]
    return days[date_obj.weekday()]

def is_leap_year(year):
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)

def calculate_age(birth_date):
    today = datetime.date.today()
    age = today.year - birth_date.year - ((today.month, today.day) < (birth_date.month, birth_date.day))
    return age

def print_digital_date(date_str):
    digits = {
        '0': [" *** ", "* *", "* *", "* *", " *** "],
        '1': ["  * ", " ** ", "  * ", "  * ", " *** "],
        '2': [" *** ", "* *", "  ** ", " * ", "*****"],
        '3': [" *** ", "* *", "  ** ", "* *", " *** "],
        '4': ["   * ", "  ** ", " * * ", "*****", "   * "],
        '5': ["*****", "* ", "**** ", "    *", "**** "],
        '6': [" *** ", "* ", "**** ", "* *", " *** "],
        '7': ["*****", "    *", "   * ", "  * ", " * "],
        '8': [" *** ", "* *", " *** ", "* *", " *** "],
        '9': [" *** ", "* *", " ****", "    *", " *** "],
        ' ': ["     ", "     ", "     ", "     ", "     "]
    }
    
    for i in range(5):
        row = ""
        for char in date_str:
            row += digits.get(char, ["     "] * 5)[i] + "  "
        print(row)

def main():
    print("--- Анализатор даты рождения ---")
    try:
        day = int(input("Введите день рождения (ДД): "))
        month = int(input("Введите месяц рождения (ММ): "))
        year = int(input("Введите год рождения (ГГГГ): "))
        
        birth_date = datetime.date(year, month, day)
        
        print("\n--- Результаты ---")
        print(f"День недели: {get_day_of_week(birth_date)}")
        print(f"Високосный год: {'Да' if is_leap_year(year) else 'Нет'}")
        print(f"Возраст: {calculate_age(birth_date)} лет\n")
        
        print("Дата рождения на электронном табло:")
        formatted_date = birth_date.strftime("%d %m %Y")
        print_digital_date(formatted_date)
        
    except ValueError:
        print("Ошибка: Некорректный ввод. Пожалуйста, введите правильные числа.")

if __name__ == "__main__":
    main()