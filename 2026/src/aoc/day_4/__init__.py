import typer
import itertools
from aoc.shared import *


app = typer.Typer()


INSTRUCTION_SET = ["r", "o", "y", "g", "b", "v"]
WILDCARD = "?"


@app.command()
def day_4(
    input_file: input_file_option,
    verbose: verbose_option = False,
    part: part_option = Part.BOTH
):
    with open(input_file, "r", encoding="utf-8") as f:
        content = f.read().strip()

    if part.ONE in part.active_parts:
        solve_part_one(content)
    if part.TWO in part.active_parts:
        solve_part_two(content)


def _find_permutations(input_list: list[str], length: int) -> list[str]:
    # for instruction in INSTRUCTION_SET:

    return itertools.permutations(iterable=input_list, r=length)


def solve_part_one(input_data: str):
    print("Part one")
    print(list(_find_permutations(input_data, 3)))
    print(list(itertools.pairwise(input_data)))
    print(list(itertools.combinations_with_replacement(INSTRUCTION_SET, 2)))
    return (3, "rgb")


def solve_part_two(input_data: str):
    print("Part two")
