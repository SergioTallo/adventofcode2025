import os
from utils_for_adventofcode.time import measure_time
from utils_for_adventofcode.aoc_challenge import AocChallenge


def calculate_rotation(line: str, position: int) -> tuple[int, int]:
    """
    :param line: e.g. 'L68' or 'R48'
    :param position: current dial position (0–99)
    :return: (new_position, times_dial_hit_zero_during_this_rotation)
    """
    line = line.strip()
    if not line:
        return position, 0

    direction = -1 if line[0] == 'L' else 1
    num = int(line[1:])
    N = 100

    # Find when we first land on 0
    if direction == 1:          # R
        i0 = (N - position) % N  # pos + i ≡ 0
    else:                        # L
        i0 = position % N        # pos - i ≡ 0 → i ≡ pos

    # First *positive* step index that hits 0
    first = N if i0 == 0 else i0

    if num < first:
        hits = 0
    else:
        hits = 1 + (num - first) // N

    new_position = (position + direction * num) % N
    return new_position, hits


@measure_time
def stars(starnumber, data):
    position = 50
    zeros = 0

    for line in data:
        new_pos, hits = calculate_rotation(line, position)

        if starnumber == 1:
            # Part 1: only count times the dial is at 0 at the *end* of a rotation
            if new_pos == 0:
                zeros += 1

        elif starnumber == 2:
            # Part 2: count *every click* that lands on 0,
            # including the final one if the rotation ends on 0.
            zeros += hits

        position = new_pos

    return zeros


def main():
    day = int(os.path.basename(__file__).split('_')[1].split('.')[0])
    year = 2025
    AocChallenge(
        day=day,
        year=year,
        value_1=3,
        value_2=6,
        function=stars,
    )


if __name__ == "__main__":
    main()
