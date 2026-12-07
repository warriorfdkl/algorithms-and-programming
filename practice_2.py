import sys

from practice_1 import cipher, uncipher


def read_matrix():
    matrix = []
    for line in sys.stdin:
        line = line.strip()
        if line == "end":
            break
        matrix.append(list(map(int, line.split())))
    return matrix


def neighbour_sums(matrix):
    if not matrix:
        return []

    height = len(matrix)
    width = len(matrix[0])
    result = []
    for row in range(height):
        result_row = []
        for column in range(width):
            above = matrix[(row - 1) % height][column]
            below = matrix[(row + 1) % height][column]
            left = matrix[row][(column - 1) % width]
            right = matrix[row][(column + 1) % width]
            result_row.append(above + below + left + right)
        result.append(result_row)
    return result


def spiral(n):
    matrix = [[0] * n for _ in range(n)]
    directions = ((0, 1), (1, 0), (0, -1), (-1, 0))
    direction = 0
    row, column = 0, 0

    for number in range(1, n * n + 1):
        matrix[row][column] = number
        dr, dc = directions[direction]
        next_row, next_column = row + dr, column + dc

        if (
            not (0 <= next_row < n and 0 <= next_column < n)
            or matrix[next_row][next_column] != 0
        ):
            direction = (direction + 1) % 4
            dr, dc = directions[direction]
            next_row, next_column = row + dr, column + dc

        row, column = next_row, next_column

    return matrix


def football_table(matches):
    table = {}
    for first, first_goals, second, second_goals in matches:
        first_stats = table.setdefault(first, [0, 0, 0])
        second_stats = table.setdefault(second, [0, 0, 0])
        if first_goals > second_goals:
            first_stats[0] += 1
            second_stats[2] += 1
        elif first_goals < second_goals:
            first_stats[2] += 1
            second_stats[0] += 1
        else:
            first_stats[1] += 1
            second_stats[1] += 1

    results = {}
    for team, (wins, draws, losses) in table.items():
        results[team] = (wins + draws + losses, wins, draws, losses, wins * 3 + draws)
    return results


def substitution(source, target, original, encrypted):
    encode = str.maketrans(source, target)
    decode = str.maketrans(target, source)
    return original.translate(encode), encrypted.translate(decode)


def print_matrix(matrix):
    for row in matrix:
        print(*row)


def main(task):
    if task == "1":
        print_matrix(neighbour_sums(read_matrix()))
    elif task == "2":
        print_matrix(spiral(int(input())))
    elif task == "3":
        matches = []
        for _ in range(int(input())):
            first, first_goals, second, second_goals = input().split(";")
            matches.append((first, int(first_goals), second, int(second_goals)))

        for team, stats in football_table(matches).items():
            print(f"{team}:" + " ".join(map(str, stats)))
    elif task == "4":
        encoded, decoded = substitution(input(), input(), input(), input())
        print(encoded)
        print(decoded)
    elif task == "5":
        original = input()
        key = int(input())
        encrypted = cipher(original, key)
        print(repr(encrypted))
        print(uncipher(encrypted, key))
    else:
        raise SystemExit("Запуск: python practice_2.py НОМЕР_ЗАДАНИЯ (1–5)")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) == 2 else "")
