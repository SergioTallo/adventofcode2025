from typing import List

def read_lines(input_file: str, print_flag: bool = False) -> List[str]:
    """
    Read each line of text file and return a list of strings containing the lines of input file
    :param input_file: filepath to read in string format
    :return: list of strings containing the lines of input file
    """
    # Read each line of text file
    try:
        with open(input_file, 'r') as file:
            data = file.read().splitlines()
        if print_flag:
            print(f"Content of input file {input_file}:")
            print(data)
    except:
        print(f"Could not read input file {input_file}")
        data = None
    return data

def transform_to_list_of_int(data: List[str]) -> List[List[int]]:
    """
    Transform a list of strings into a list of lists of int
    :param data:
    :return:
    """
    return [[int(x) for x in line.split()] for line in data]

def transform_to_list_of_char(data: List[str]) -> List[List[str]]:
    """
    Transform a list of strings into a list of lists of characters
    :param data:
    :return:
    """
    return [list(line) for line in data]

def transform_from_comma_separated(data: str) -> List[str]:
    """
    Transform a strings comma separated into a list strings
    :param data: string to transform
    :return: list of strings
    """
    return [item.strip() for item in data.split(",") if item.strip()]

def transform_into_tuple_integers(data: str) -> tuple[int, ...]:
    return tuple(map(int, data.split("-")))

