import os
from utils_for_adventofcode.time import measure_time
from utils_for_adventofcode.aoc_challenge import AocChallenge
from utils_for_adventofcode.line_manipulation import transform_into_tuple_integers


def split_into_ranges_and_ids(data: list[str]) -> tuple[list[tuple[int,...]], list[str]]:
    idx = data.index("")
    ranges = data[:idx]
    ids = data[idx+1:]

    nums = [transform_into_tuple_integers(tuple_id) for tuple_id in ranges]

    return nums, ids

def merge_intervals(intervals):
    intervals = sorted(intervals)
    merged = [intervals[0]]

    for start, end in intervals[1:]:
        last_start, last_end = merged[-1]

        if start <= last_end + 1:          # overlap or touching
            merged[-1] = (last_start, max(last_end, end))
        else:
            merged.append((start, end))

    return merged

@measure_time
def stars(starnumber, data):
    sum_of_values = 0
    id_ranges, ingredient_id = split_into_ranges_and_ids(data)

    if starnumber == 1:
        for ingredient in ingredient_id:
            for low, high in id_ranges:
                if low <= int(ingredient) <= high:
                    sum_of_values += 1
                    break
        return sum_of_values

    if starnumber == 2:
        merged = merge_intervals(id_ranges)
        result = sum(b - a + 1 for a, b in merged)
        return result


def main():
    day = int(os.path.basename(__file__).split('_')[1].split('.')[0])
    year = 2025
    AocChallenge(
        day=day,
        year=year,
        value_1=3,
        value_2=14,
        function=stars,
    )


if __name__ == "__main__":
    main()
