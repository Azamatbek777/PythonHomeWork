import math
import json
import csv
from abc import ABC, abstractmethod

# =========================
# 1️⃣ VECTOR CLASS
# =========================
class Vector:
    def __init__(self, *components):
        if not components:
            raise ValueError("Vector bo‘sh bo‘lishi mumkin emas")
        self.components = list(components)

    def __str__(self):
        return f"Vector{tuple(self.components)}"

    def _check_dim(self, other):
        if len(self.components) != len(other.components):
            raise ValueError("O‘lchamlar teng emas!")

    def __add__(self, other):
        self._check_dim(other)
        return Vector(*[a + b for a, b in zip(self.components, other.components)])

    def __sub__(self, other):
        self._check_dim(other)
        return Vector(*[a - b for a, b in zip(self.components, other.components)])

    def __mul__(self, other):
        if isinstance(other, Vector):  # dot product
            self._check_dim(other)
            return sum(a * b for a, b in zip(self.components, other.components))
        return Vector(*[a * other for a in self.components])  # scalar

    __rmul__ = __mul__

    def magnitude(self):
        return math.sqrt(sum(a**2 for a in self.components))

    def normalize(self):
        mag = self.magnitude()
        return Vector(*[round(a / mag, 3) for a in self.components])


# =========================
# 2️⃣ EMPLOYEE MANAGER
# =========================
class Employee:
    def __init__(self, emp_id, name, position, salary):
        self.emp_id = emp_id
        self.name = name
        self.position = position
        self.salary = salary

    def __str__(self):
        return f"{self.emp_id}, {self.name}, {self.position}, {self.salary}"


class EmployeeManager:
    FILE = "employees.txt"

    def add_employee(self):
        emp_id = input("ID: ")

        if self.search_employee(emp_id, show=False):
            print("❌ Bu ID mavjud!")
            return

        name = input("Ism: ")
        position = input("Lavozim: ")
        salary = input("Maosh: ")

        with open(self.FILE, "a") as f:
            f.write(f"{emp_id},{name},{position},{salary}\n")

        print("✅ Qo‘shildi")

    def view_all(self):
        try:
            with open(self.FILE) as f:
                print("\nXodimlar ro‘yxati:")
                print(f.read())
        except FileNotFoundError:
            print("Fayl topilmadi")

    def search_employee(self, emp_id=None, show=True):
        if not emp_id:
            emp_id = input("ID kiriting: ")

        try:
            with open(self.FILE) as f:
                for line in f:
                    if line.split(",")[0] == emp_id:
                        if show:
                            print("Topildi:", line)
                        return line
        except:
            pass

        if show:
            print("Topilmadi")

    def delete_employee(self):
        emp_id = input("ID: ")
        lines = []

        with open(self.FILE) as f:
            lines = f.readlines()

        with open(self.FILE, "w") as f:
            for line in lines:
                if not line.startswith(emp_id):
                    f.write(line)

        print("🗑 O‘chirildi")

    def update_employee(self):
        emp_id = input("ID: ")
        lines = []

        with open(self.FILE) as f:
            lines = f.readlines()

        with open(self.FILE, "w") as f:
            for line in lines:
                if line.startswith(emp_id):
                    name = input("Yangi ism: ")
                    pos = input("Yangi lavozim: ")
                    sal = input("Yangi maosh: ")
                    f.write(f"{emp_id},{name},{pos},{sal}\n")
                else:
                    f.write(line)

    def menu(self):
        while True:
            print("""
1.Add
2.View
3.Search
4.Update
5.Delete
6.Exit
""")
            ch = input("Tanlang: ")

            if ch == "1":
                self.add_employee()
            elif ch == "2":
                self.view_all()
            elif ch == "3":
                self.search_employee()
            elif ch == "4":
                self.update_employee()
            elif ch == "5":
                self.delete_employee()
            elif ch == "6":
                break


# =========================
# 3️⃣ TODO APP (STRATEGY)
# =========================
class StorageStrategy(ABC):
    @abstractmethod
    def save(self, tasks): pass

    @abstractmethod
    def load(self): pass


class JSONStorage(StorageStrategy):
    FILE = "tasks.json"

    def save(self, tasks):
        with open(self.FILE, "w") as f:
            json.dump(tasks, f)

    def load(self):
        try:
            with open(self.FILE) as f:
                return json.load(f)
        except:
            return []


class CSVStorage(StorageStrategy):
    FILE = "tasks.csv"

    def save(self, tasks):
        with open(self.FILE, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerows(tasks)

    def load(self):
        try:
            with open(self.FILE) as f:
                return list(csv.reader(f))
        except:
            return []


class TodoApp:
    def __init__(self, storage):
        self.storage = storage
        self.tasks = self.storage.load()

    def add_task(self):
        task = [
            input("ID: "),
            input("Title: "),
            input("Desc: "),
            input("Due date: "),
            input("Status: ")
        ]
        self.tasks.append(task)

    def view_tasks(self):
        for t in self.tasks:
            print(t)

    def delete_task(self):
        tid = input("ID: ")
        self.tasks = [t for t in self.tasks if t[0] != tid]

    def filter_tasks(self):
        status = input("Status: ")
        for t in self.tasks:
            if t[4] == status:
                print(t)

    def menu(self):
        while True:
            print("""
1.Add
2.View
3.Delete
4.Filter
5.Save
6.Load
7.Exit
""")
            ch = input("Tanlang: ")

            if ch == "1":
                self.add_task()
            elif ch == "2":
                self.view_tasks()
            elif ch == "3":
                self.delete_task()
            elif ch == "4":
                self.filter_tasks()
            elif ch == "5":
                self.storage.save(self.tasks)
            elif ch == "6":
                self.tasks = self.storage.load()
            elif ch == "7":
                break


# =========================
# 🚀 DEMO
# =========================
if __name__ == "__main__":
    print("Dasturni tanlang:")
    print("1.Vector demo")
    print("2.Employee Manager")
    print("3.Todo App")

    choice = input(">>> ")

    if choice == "1":
        v1 = Vector(1, 2, 3)
        v2 = Vector(4, 5, 6)
        print(v1 + v2)
        print(v1 * v2)
        print(v1.normalize())

    elif choice == "2":
        EmployeeManager().menu()

    elif choice == "3":
        format_choice = input("1.JSON 2.CSV >>> ")
        storage = JSONStorage() if format_choice == "1" else CSVStorage()
        TodoApp(storage).menu()
