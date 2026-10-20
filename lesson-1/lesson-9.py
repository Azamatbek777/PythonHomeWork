import csv
import json
from collections import defaultdict

# =========================================================
# 1 - VAZIFA: KUTUBXONA TIZIMI (CUSTOM EXCEPTION + OOP)
# =========================================================

# Maxsus istisnolar
class BookNotFoundException(Exception):
    pass

class BookAlreadyBorrowedException(Exception):
    pass

class MemberLimitExceededException(Exception):
    pass


class Kitob:
    def __init__(self, sarlavha, muallif):
        self.sarlavha = sarlavha
        self.muallif = muallif
        self.is_borrowed = False


class Azo:
    LIMIT = 3

    def __init__(self, ism):
        self.ism = ism
        self.borrowed_books = []

    def borrow_book(self, book):
        if len(self.borrowed_books) >= Azo.LIMIT:
            raise MemberLimitExceededException("3 tadan ortiq kitob olish mumkin emas")

        self.borrowed_books.append(book)
        book.is_borrowed = True

    def return_book(self, book):
        self.borrowed_books.remove(book)
        book.is_borrowed = False


class Kutubxona:
    def __init__(self):
        self.books = []
        self.members = []

    def add_book(self, book):
        self.books.append(book)

    def add_member(self, member):
        self.members.append(member)

    def find_book(self, title):
        for book in self.books:
            if book.sarlavha == title:
                return book
        raise BookNotFoundException("Bunday kitob yo‘q")

    def borrow_book(self, member_name, book_title):
        member = next(m for m in self.members if m.ism == member_name)
        book = self.find_book(book_title)

        if book.is_borrowed:
            raise BookAlreadyBorrowedException("Kitob allaqachon olingan")

        member.borrow_book(book)

    def return_book(self, member_name, book_title):
        member = next(m for m in self.members if m.ism == member_name)
        book = self.find_book(book_title)
        member.return_book(book)


# =========================================================
# 2 - VAZIFA: CSV BAHOLAR
# =========================================================

def create_grades_csv():
    with open("grades.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Name", "Subject", "Grade"])
        writer.writerow(["Alice", "Math", 85])
        writer.writerow(["Bob", "Science", 78])
        writer.writerow(["Carol", "Math", 92])
        writer.writerow(["Dave", "History", 74])


def calculate_averages():
    subjects = defaultdict(list)

    with open("grades.csv") as f:
        reader = csv.DictReader(f)
        for row in reader:
            subjects[row["Subject"]].append(int(row["Grade"]))

    with open("average_grades.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Subject", "Average Grade"])

        for subject, grades in subjects.items():
            avg = sum(grades) / len(grades)
            writer.writerow([subject, avg])


# =========================================================
# 3 - VAZIFA: JSON TASKS
# =========================================================

def create_tasks_json():
    tasks = [
        {"id": 1, "task": "Do laundry", "completed": False, "priority": 3},
        {"id": 2, "task": "Buy groceries", "completed": True, "priority": 2},
        {"id": 3, "task": "Finish homework", "completed": False, "priority": 1},
    ]

    with open("tasks.json", "w") as f:
        json.dump(tasks, f, indent=4)


def load_tasks():
    with open("tasks.json") as f:
        return json.load(f)


def show_tasks(tasks):
    for t in tasks:
        print(t["id"], t["task"], t["completed"], t["priority"])


def task_statistics(tasks):
    total = len(tasks)
    completed = sum(1 for t in tasks if t["completed"])
    pending = total - completed
    avg_priority = sum(t["priority"] for t in tasks) / total

    print("\nSTATISTIKA")
    print("Jami:", total)
    print("Bajarilgan:", completed)
    print("Kutilmoqda:", pending)
    print("O‘rtacha ustuvorlik:", avg_priority)


def save_tasks(tasks):
    with open("tasks.json", "w") as f:
        json.dump(tasks, f, indent=4)


def json_to_csv(tasks):
    with open("tasks.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["ID", "Task", "Completed", "Priority"])

        for t in tasks:
            writer.writerow([t["id"], t["task"], t["completed"], t["priority"]])


# =========================================================
# MAIN TEST QISMI
# =========================================================

if __name__ == "__main__":

    print("===== 1. KUTUBXONA TEST =====")
    kutubxona = Kutubxona()

    b1 = Kitob("Python", "Ali")
    b2 = Kitob("AI", "Vali")

    a1 = Azo("Azamat")

    kutubxona.add_book(b1)
    kutubxona.add_book(b2)
    kutubxona.add_member(a1)

    try:
        kutubxona.borrow_book("Azamat", "Python")
        kutubxona.borrow_book("Azamat", "Python")
    except Exception as e:
        print("Xatolik:", e)

    print("\n===== 2. CSV =====")
    create_grades_csv()
    calculate_averages()
    print("average_grades.csv yaratildi")

    print("\n===== 3. JSON =====")
    create_tasks_json()
    tasks = load_tasks()
    show_tasks(tasks)
    task_statistics(tasks)

    tasks[0]["completed"] = True
    save_tasks(tasks)

    json_to_csv(tasks)
    print("tasks.csv yaratildi")
