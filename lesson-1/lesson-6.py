import os
import string
from collections import Counter


# =====================================================
# 1-TOPSHIRIQ: Zero Check Decorator
# =====================================================

def check(func):
    """
    Dekorator:
    Agar maxraj (b) 0 bo'lsa xatolik chiqaradi,
    aks holda funksiyani ishlatadi.
    """
    def wrapper(a, b):
        if b == 0:
            return "Denominator can't be zero"
        return func(a, b)
    return wrapper


@check
def div(a, b):
    return a / b


print("===== 1-TOPSHIRIQ: DECORATOR =====")
print("div(6,2) =", div(6, 2))
print("div(6,0) =", div(6, 0))


# =====================================================
# 2-TOPSHIRIQ: Employee Records Manager
# =====================================================

FILENAME = "employees.txt"


def add_employee():
    with open(FILENAME, "a") as file:
        emp_id = input("Employee ID: ")
        name = input("Name: ")
        position = input("Position: ")
        salary = input("Salary: ")
        file.write(f"{emp_id}, {name}, {position}, {salary}\n")
    print("Xodim qo'shildi.\n")


def view_employees():
    if not os.path.exists(FILENAME):
        print("Fayl mavjud emas.\n")
        return

    with open(FILENAME, "r") as file:
        data = file.readlines()

        if not data:
            print("Xodimlar ro'yxati bo'sh.\n")
        else:
            print("\n--- Xodimlar ro'yxati ---")
            for line in data:
                print(line.strip())
            print()


def search_employee():
    emp_id = input("Qidirilayotgan Employee ID: ")

    with open(FILENAME, "r") as file:
        found = False
        for line in file:
            if line.startswith(emp_id + ","):
                print("Topildi:", line.strip())
                found = True
        if not found:
            print("Xodim topilmadi.\n")


def update_employee():
    emp_id = input("Yangilanadigan Employee ID: ")

    if not os.path.exists(FILENAME):
        print("Fayl mavjud emas.\n")
        return

    lines = []
    found = False

    with open(FILENAME, "r") as file:
        lines = file.readlines()

    with open(FILENAME, "w") as file:
        for line in lines:
            if line.startswith(emp_id + ","):
                print("Yangi ma'lumotlarni kiriting:")
                name = input("Name: ")
                position = input("Position: ")
                salary = input("Salary: ")
                file.write(f"{emp_id}, {name}, {position}, {salary}\n")
                found = True
            else:
                file.write(line)

    if found:
        print("Ma'lumot yangilandi.\n")
    else:
        print("Xodim topilmadi.\n")


def delete_employee():
    emp_id = input("O'chiriladigan Employee ID: ")

    if not os.path.exists(FILENAME):
        print("Fayl mavjud emas.\n")
        return

    lines = []
    found = False

    with open(FILENAME, "r") as file:
        lines = file.readlines()

    with open(FILENAME, "w") as file:
        for line in lines:
            if not line.startswith(emp_id + ","):
                file.write(line)
            else:
                found = True

    if found:
        print("Xodim o'chirildi.\n")
    else:
        print("Xodim topilmadi.\n")


def employee_menu():
    while True:
        print("===== 2-TOPSHIRIQ: EMPLOYEE MANAGER =====")
        print("1. Add new employee record")
        print("2. View all employee records")
        print("3. Search employee by ID")
        print("4. Update employee")
        print("5. Delete employee")
        print("6. Exit")

        choice = input("Tanlov: ")

        if choice == "1":
            add_employee()
        elif choice == "2":
            view_employees()
        elif choice == "3":
            search_employee()
        elif choice == "4":
            update_employee()
        elif choice == "5":
            delete_employee()
        elif choice == "6":
            break
        else:
            print("Noto'g'ri tanlov.\n")


# =====================================================
# 3-TOPSHIRIQ: Word Frequency Counter
# =====================================================

def word_frequency():
    filename = "sample.txt"

    # Agar fayl yo'q bo'lsa yaratish
    if not os.path.exists(filename):
        print("sample.txt mavjud emas.")
        text = input("Matn kiriting: ")
        with open(filename, "w") as file:
            file.write(text)

    # Faylni o'qish
    with open(filename, "r") as file:
        text = file.read().lower()

    # Punktuatsiyani olib tashlash
    for char in string.punctuation:
        text = text.replace(char, "")

    words = text.split()
    total_words = len(words)

    counter = Counter(words)

    top_n = int(input("Nechta eng ko'p ishlatilgan so'z kerak? "))
    most_common = counter.most_common(top_n)

    print("\n===== 3-TOPSHIRIQ: WORD FREQUENCY =====")
    print("Total words:", total_words)
    print(f"Top {top_n} most common words:")

    for word, count in most_common:
        print(f"{word} - {count}")

    # Hisobotni saqlash
    with open("word_count_report.txt", "w") as report:
        report.write("Word Count Report\n")
        report.write(f"Total Words: {total_words}\n")
        report.write(f"Top {top_n} Words:\n")
        for word, count in most_common:
            report.write(f"{word} - {count}\n")

    print("\nHisobot word_count_report.txt fayliga saqlandi.\n")


# =====================================================
# ASOSIY MENU
# =====================================================

def main_menu():
    while True:
        print("===== ASOSIY MENU =====")
        print("1. Decorator test")
        print("2. Employee Manager")
        print("3. Word Frequency Counter")
        print("4. Exit")

        choice = input("Tanlang: ")

        if choice == "1":
            print("div(6,2) =", div(6, 2))
            print("div(6,0) =", div(6, 0))
        elif choice == "2":
            employee_menu()
        elif choice == "3":
            word_frequency()
        elif choice == "4":
            break
        else:
            print("Noto'g'ri tanlov.\n")


if __name__ == "__main__":
    main_menu()
