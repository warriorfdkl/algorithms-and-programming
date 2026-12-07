from math import isfinite


MAX_COMPONENT = 10 ** 6
MIN_DENOMINATOR = 10 ** -12
HISTORY_LIMIT = 10


def valid_values(values):
    if type(values) is not list or len(values) != 4:
        return False

    for value in values:
        if type(value) not in (int, float):
            return False
        if abs(value) > MAX_COMPONENT or not isfinite(value):
            return False
    return True


def summa(values):
    if not valid_values(values):
        return "error"
    a, b, c, d = values
    return [a + c, b + d]


def raznost(values):
    if not valid_values(values):
        return "error"
    a, b, c, d = values
    return [a - c, b - d]


def multi(values):
    if not valid_values(values):
        return "error"
    a, b, c, d = values
    return [a * c - b * d, a * d + b * c]


def divide(values):
    if not valid_values(values):
        return "error"
    a, b, c, d = values
    denominator = c * c + d * d
    if denominator < MIN_DENOMINATOR:
        return "error"
    return [(a * c + b * d) / denominator, (b * c - a * d) / denominator]


def format_number(real, imaginary):
    return f"{real:.2f} {imaginary:+.2f}i"


def main():
    operations = {"add": summa, "sub": raznost, "mul": multi, "div": divide}
    history = []

    print("Комплексный калькулятор")
    print("Команды: add, sub, mul, div, history, clear, quit")

    while True:
        command = input("Команда: ").strip().lower()
        if command == "quit":
            return

        if command == "history":
            if not history:
                print("История пуста.")
            for entry in history:
                print(entry)
            continue

        if command == "clear":
            history.clear()
            print("История очищена.")
            continue

        if command not in operations:
            print("Неизвестная команда.")
            continue

        while True:
            line = input("Введите a b c d через пробел (или quit): ")
            if line.strip().lower() == "quit":
                return

            try:
                values = [float(part) for part in line.split()]
            except ValueError:
                print("Введите четыре числа через пробел.")
                continue

            if not valid_values(values):
                print("Нужны четыре конечных числа от -1000000 до 1000000.")
                continue

            result = operations[command](values)
            if result == "error":
                print("Делитель слишком близок к нулю. Повторите ввод.")
                continue

            formatted = format_number(*result)
            print(f"Результат: {formatted}")

            a, b, c, d = values
            first = format_number(a, b)
            second = format_number(c, d)
            history.append(f"{command} ({first}), ({second}) = {formatted}")
            if len(history) > HISTORY_LIMIT:
                history.pop(0)
            break


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print()
