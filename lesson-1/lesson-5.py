# ================================
# 1-TOPSHIRIQ: Temperature convert
# ================================

def convert_cel_to_far(celsius):
    """Selsiydan Farengeytga o'tkazadi"""
    return celsius * 9/5 + 32


def convert_far_to_cel(fahrenheit):
    """Farengeytdan Selsiyga o'tkazadi"""
    return (fahrenheit - 32) * 5/9


print("===== 1-TOPSHIRIQ =====")
f = float(input("Enter a temperature in degrees F: "))
c_result = round(convert_far_to_cel(f), 2)
print(f"{f} degrees F = {c_result:.2f} degrees C")

c = float(input("\nEnter a temperature in degrees C: "))
f_result = round(convert_cel_to_far(c), 2)
print(f"{c} degrees C = {f_result:.2f} degrees F")


# ================================
# 2-TOPSHIRIQ: Invest hisoblash
# ================================

def invest(amount, rate, years):
    """Investitsiya miqdorini yillar bo'yicha hisoblaydi"""
    for year in range(1, years + 1):
        amount = amount * (1 + rate)
        print(f"year {year}: ${amount:.2f}")


print("\n===== 2-TOPSHIRIQ =====")
principal = float(input("Boshlang'ich summani kiriting: "))
rate = float(input("Yillik foizni kiriting (masalan 0.05): "))
years = int(input("Necha yil uchun hisoblash kerak: "))

invest(principal, rate, years)


# ================================
# 3-TOPSHIRIQ: Faktorlarni topish
# ================================

print("\n===== 3-TOPSHIRIQ =====")
n = int(input("Enter a positive integer: "))

for i in range(1, n + 1):
    if n % i == 0:
        print(f"{i} is a factor of {n}")


# ================================
# 4-TOPSHIRIQ: Universitet statistikasi
# ================================

universities = [
    ['California Institute of Technology', 2175, 37704],
    ['Harvard', 19627, 39849],
    ['Massachusetts Institute of Technology', 10566, 40732],
    ['Princeton', 7802, 37000],
    ['Rice', 5879, 35551],
    ['Stanford', 19535, 40569],
    ['Yale', 11701, 40500]
]


def enrollment_stats(data):
    students = []
    tuitions = []

    for uni in data:
        students.append(uni[1])
        tuitions.append(uni[2])

    return students, tuitions


def mean(numbers):
    return sum(numbers) / len(numbers)


def median(numbers):
    numbers_sorted = sorted(numbers)
    n = len(numbers_sorted)
    middle = n // 2

    if n % 2 == 0:
        return (numbers_sorted[middle - 1] + numbers_sorted[middle]) / 2
    else:
        return numbers_sorted[middle]


print("\n===== 4-TOPSHIRIQ =====")

students, tuitions = enrollment_stats(universities)

total_students = sum(students)
total_tuition = sum(tuitions)

student_mean = mean(students)
student_median = median(students)

tuition_mean = mean(tuitions)
tuition_median = median(tuitions)

print("******************************")
print(f"Total students: {total_students:,}")
print(f"Total tuition: $ {total_tuition:,}")
print()
print(f"Student mean: {student_mean:,.2f}")
print(f"Student median: {student_median:,}")
print()
print(f"Tuition mean: $ {tuition_mean:,.2f}")
print(f"Tuition median: $ {tuition_median:,}")
print("******************************")


# ================================
# 5-TOPSHIRIQ: Tub son tekshirish
# ================================

def is_prime(n):
    """n tub son bo'lsa True, aks holda False qaytaradi"""
    if n <= 1:
        return False

    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False

    return True


print("\n===== 5-TOPSHIRIQ =====")
num = int(input("Son kiriting (tub sonligini tekshiramiz): "))

if is_prime(num):
    print(f"{num} tub son.")
else:
    print(f"{num} tub son emas.")
