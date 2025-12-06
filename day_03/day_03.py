import os
from utils_for_adventofcode.time import measure_time
from utils_for_adventofcode.aoc_challenge import AocChallenge

def get_joltage(bank: str) -> int:
    first_digit = 0
    second_digit = 0

    for n in range(len(bank) - 1):
        if int(bank[n]) > first_digit:
            first_digit = int(bank[n])
            second_digit = 0
        if int(bank[n + 1]) > second_digit:
            second_digit = int(bank[n + 1])
    return first_digit * 10 + second_digit

def get_large_joltage(bank: str) -> int:
    digits = [0,0,0,0,0,0,0,0,0,0,0,0]

    for n in range(len(bank) - 11):
        for k in range(len(digits)):
            if int(bank[n + k]) > digits[k]:
                digits[k] = int(bank[n + k])
                if k != (len(digits) - 1):
                    digits[k + 1:] = [0] * len(digits[k + 1:])

    final_joltage = 0
    for k in range(len(digits)):
        exponent = len(digits) - k - 1
        final_joltage += digits[k] * (10 ** exponent)
    return final_joltage

@measure_time
def stars(starnumber, data):
    sum_of_values = 0

    if starnumber == 1:
        for bank in data:
            sum_of_values += get_joltage(bank)
        return sum_of_values

    sum_of_values = 0
    if starnumber == 2:
        for bank in data:
            sum_of_values += get_large_joltage(bank)
        return sum_of_values


def main():
    day = int(os.path.basename(__file__).split('_')[1].split('.')[0])
    year = 2025
    AocChallenge(
        day=day,
        year=year,
        value_1=357,
        value_2=3121910778619,
        function=stars,
    )


if __name__ == "__main__":
    main()
