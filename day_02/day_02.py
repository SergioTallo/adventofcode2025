import os
from utils_for_adventofcode.time import measure_time
from utils_for_adventofcode.aoc_challenge import AocChallenge
from utils_for_adventofcode.line_manipulation import transform_from_comma_separated, transform_into_tuple_integers

def is_double_pattern(n: int) -> bool:
    """
    The number must be even and both half-parts of the number must be equal
    :param n:
    :return:
    """
    s = str(n)
    if len(s) % 2 != 0:
        return False
    half = len(s) // 2
    return s[:half] == s[half:]


def is_repeated_pattern(n: int) -> bool:
    """
    Duplicating the original string and deleting first and last character. If
    the original string is there then there is a pattern in the number.
    :param n:
    :return:
    """
    s = str(n)
    return (s + s)[1:-1].find(s) != -1


@measure_time
def stars(starnumber, data):
    list_tuples = transform_from_comma_separated(data[0])
    sum_id = 0

    if starnumber == 1:
        for value in list_tuples:
            value_tuple = transform_into_tuple_integers(value)
            for num_id in range(value_tuple[0], value_tuple[1] + 1):
                if is_double_pattern(num_id):
                    sum_id += num_id
        return sum_id

    sum_id = 0

    if starnumber == 2:
        for value in list_tuples:
            value_tuple = transform_into_tuple_integers(value)
            for num_id in range(value_tuple[0], value_tuple[1] + 1):
                if is_repeated_pattern(num_id):
                    sum_id += num_id
        return sum_id


def main():
    day = int(os.path.basename(__file__).split('_')[1].split('.')[0])
    year = 2025
    AocChallenge(
        day=day,
        year=year,
        value_1=1227775554,
        value_2=4174379265,
        function=stars,
    )


if __name__ == "__main__":
    main()
