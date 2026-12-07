import typer
import itertools
from aoc.shared import *


app = typer.Typer()


INSTRUCTION_SET = ["r", "o", "y", "g", "b", "v"]
WILDCARD = "?"


@app.command()
def day_6(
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


def solve_part_one(input_data: str):
    print("part one")


def solve_part_two(input_data: str):
    print("Part two")
