import os
from math import prod

from utils_for_adventofcode.time import measure_time
from utils_for_adventofcode.aoc_challenge import AocChallenge
from utils_for_adventofcode.line_manipulation import transform_to_list_of_int, transform_to_list_of_char


def rotate_columns(data: list[str]) -> list[str]:
    # transpose columns
    cols = list(zip(*data))

    # split into column blocks where column is blank
    blocks = []
    block = []

    for col in cols:
        if all(c == " " for c in col):
            if block:
                blocks.append(block)
                block = []
        else:
            block.append(col)

    if block:
        blocks.append(block)
    return blocks

def eval_cephalopod(block):
    op = block[0][-1]
    nums = []

    for col in block:
        # skip operator row
        digit_col = col[:-1]

        # join chars in list into a string
        num_str = "".join(d.strip() for d in digit_col).strip()
        if num_str:
            nums.append(int(num_str))

    if op == "*":
        return prod(nums)
    else:
        return sum(nums)

@measure_time
def stars(starnumber, data):
    sum_of_values = 0
    if starnumber == 1:
        numbers = transform_to_list_of_int(data[:-1])
        operations = data[-1].replace(" ", "")

        for op, column in zip(operations, zip(*numbers)):
            if op == "*":
                sum_of_values += prod(column)
            else:
                sum_of_values += sum(column)

        return sum_of_values

    elif starnumber == 2:
        blocks = rotate_columns(data)
        for block in blocks:
            sum_of_values += eval_cephalopod(block)
        return sum_of_values


def main():
    day = int(os.path.basename(__file__).split('_')[1].split('.')[0])
    year = 2025
    AocChallenge(
        day=day,
        year=year,
        value_1=4277556,
        value_2=3263827,
        function=stars,
    )


if __name__ == "__main__":
    main()
