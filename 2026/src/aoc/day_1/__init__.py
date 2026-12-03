import collections
import typer
from argparse import ArgumentParser
from pathlib import Path

from aoc.shared import (
    verbose_option,
    input_file_option,
    part_option,
    Part
)


app = typer.Typer()


@app.command()
def day_1(
    input_file: input_file_option,
    verbose: verbose_option = False,
    part: part_option = Part.BOTH
):
    if part.ONE in part.active_parts:
        typer.echo(_solve_part_one(input_file))
    if part.TWO in part.active_parts:
        typer.echo(_solve_part_two(input_file))


def _solve_part_one(input_file: Path) -> int:
    with open(input_file, "r", encoding="utf-8") as f:
        content = f.read().splitlines()
    counter = collections.Counter(content)
    most_common = dict(counter.most_common(3))
    res = 1
    for item in most_common.keys():
        res *= int(item)
    return res


def _solve_part_two(input_file: Path) -> int:
    with open(input_file, "r", encoding="utf-8") as f:
        content = f.read().splitlines()
    counter = collections.Counter(content)
    most_common = dict(counter.most_common())
    res = 1
    for i, item in enumerate(reversed(most_common.items()), start=1):
        res *= int(item[0])
        if i >= 3:
            break
    return res
