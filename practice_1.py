from datetime import date as calendar_date
from math import isqrt, sqrt
from pathlib import Path


def arithmetic(first, second, operation):
    if operation == "+":
        return first + second
    if operation == "-":
        return first - second
    if operation == "*":
        return first * second
    if operation == "/":
        return first / second
    return "Неизвестная операция"


def leap_year(year):
    return year % 400 == 0 or (year % 4 == 0 and year % 100 != 0)


def square(side):
    return 4 * side, side ** 2, side * sqrt(2)


def season(month):
    seasons = ("зима", "весна", "лето", "осень")
    return seasons[month % 12 // 3]


def bank(a, years):
    for _ in range(years):
        a += a * 0.1
    return a


def is_prime(number):
    if number < 2:
        return False

    for divisor in range(2, isqrt(number) + 1):
        if number % divisor == 0:
            return False
    return True


def date(day, month, year):
    try:
        calendar_date(year, month, day)
    except ValueError:
        return False
    return True


def cipher(text, key):
    return "".join(chr(ord(character) ^ key) for character in text)


def uncipher(text, key):
    return cipher(text, key)


def less_than_five(numbers):
    return [number for number in numbers if number < 5]


def common_elements(first, second):
    common = []
    for element in first:
        if element in second and element not in common:
            common.append(element)
    return common


def merge_dicts(*dictionaries):
    result = {}
    for dictionary in dictionaries:
        result.update(dictionary)
    return result


def read_numbers(text):
    numbers = [int(part) for part in text.split(",")]
    return numbers, tuple(numbers)


def first_and_last(items):
    return items[0], items[-1]


def file_extension(filename):
    extension = Path(filename).suffix
    if extension and extension != ".":
        return extension[1:]
    return "Unknown file type"


def repeated_sum(number):
    digits = str(abs(number))
    total = int(digits) + int(digits * 2) + int(digits * 3)
    return -total if number < 0 else total


def list_difference(first, second):
    return [element for element in first if element not in second]


def sum_digits(number):
    return sum(int(digit) for digit in str(abs(number)))


def count_character(text, character):
    return text.count(character)


def pascal_triangle(n):
    rows = []
    row = [1]
    for _ in range(n):
        rows.append(row)
        row = [1] + [left + right for left, right in zip(row, row[1:])] + [1]
    return rows


def is_palindrome(text):
    letters_and_digits = "".join(
        character for character in text.lower() if character.isalnum()
    )
    return letters_and_digits == letters_and_digits[::-1]


def convert(seconds):
    hours, seconds_left = divmod(seconds, 3600)
    minutes, seconds_left = divmod(seconds_left, 60)
    return f"{hours:02d}:{minutes:02d}:{seconds_left:02d}"


if __name__ == "__main__":
    a = [1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89]
    b = list(range(1, 14))

    print("Арифметика:", arithmetic(12, 3, "/"))
    print("Високосный год:", leap_year(2024))
    print("Квадрат:", square(4))
    print("Время года:", season(12))
    print("Вклад:", bank(1000, 3))
    print("Простое число:", is_prime(17))
    print("Дата:", date(29, 2, 2024))

    encrypted = cipher("Привет", 7)
    print("XOR:", repr(encrypted), uncipher(encrypted, 7))

    print("1.", *less_than_five(a))
    print("2.", common_elements(a, b))
    print("3.", merge_dicts({1: 10, 2: 20}, {3: 30, 4: 40}, {5: 50, 6: 60}))
    print("4.", read_numbers(input("Введите числа через запятую: ")))
    print("5.", *first_and_last(a))
    print("6.", file_extension("practice_1.py"))
    print("7.", repeated_sum(5))
    print("8.", *list_difference(a, b))
    print("9.", sum_digits(12345))
    print("10.", count_character("молоко", "о"))

    print("Треугольник Паскаля:")
    for row in pascal_triangle(5):
        print(*row)
    print("Палиндром:", is_palindrome(input("Введите слово или фразу: ")))
    print("Время:", convert(3661))
