import os
from utils_for_adventofcode.time import measure_time
from utils_for_adventofcode.aoc_challenge import AocChallenge
from utils_for_adventofcode.line_manipulation import transform_to_list_of_char


def check_neighbors(data: list[list[str]], pos: tuple[int, int]) -> int:
    x, y = pos
    count = 0
    for dx in (-1, 0, 1):
        for dy in (-1, 0, 1):
            if dx == dy == 0:
                continue
            nx, ny = x + dx, y + dy
            if 0 <= nx < len(data) and 0 <= ny < len(data[0]):
                if data[nx][ny] == '@':
                    count += 1
    return count

@measure_time
def stars(starnumber, data):
    data = transform_to_list_of_char(data)
    if starnumber == 1:
        return sum(
            check_neighbors(data, (i, j)) < 4
            for i in range(len(data))
            for j in range(len(data[i]))
            if data[i][j] == '@'
        )

    sum_of_values = 0

    if starnumber == 2:
        data = transform_to_list_of_char(data)
        rolls_collected = True
        while rolls_collected:
            rolls = 0
            for i in range(len(data)):
                for j in range(len(data[i])):
                    if data[i][j] == '@':
                        if check_neighbors(data, (i, j)) < 4:
                            rolls += 1
                            data[i][j] = '.'
            if rolls > 0:
                rolls_collected = True
                sum_of_values += rolls
            else:
                rolls_collected = False
        return sum_of_values


def main():
    day = int(os.path.basename(__file__).split('_')[1].split('.')[0])
    year = 2025
    AocChallenge(
        day=day,
        year=year,
        value_1=13,
        value_2=43,
        function=stars,
    )


if __name__ == "__main__":
    main()
