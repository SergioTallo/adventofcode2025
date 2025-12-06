import os
from utils_for_adventofcode.time import measure_time
from utils_for_adventofcode.aoc_challenge import AocChallenge


@measure_time
def stars(starnumber, data):
    sum_of_values = 0

    if starnumber == 1:
        return sum_of_values

    elif starnumber == 2:
        return sum_of_values


def main():
    day = int(os.path.basename(__file__).split('_')[1].split('.')[0])
    year = 2025
    AocChallenge(
        day = day,
        year = year,
        value_1 = 142,
        value_2 = 281,
        function = stars,
        test_file1 = 'test_1.txt',
        test_file2 = 'test_2.txt')


if __name__ == "__main__":
    main()
