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
def day_2(
    input_file: input_file_option,
    verbose: verbose_option = False,
    part: part_option = Part.BOTH
):
    if part.ONE in part.active_parts:
        typer.echo(_solve_part_one(input_file))
    if part.TWO in part.active_parts:
        typer.echo(_solve_part_two(input_file))


class Robot:
    def __init__(self) -> None:
        self.pattern: list[str] = ["r", "o", "y", "g", "b", "v"]
        self.cur_idx: int = 0

    @property
    def current_waypoint(self) -> str:
        return self.pattern[self.cur_idx]

    def move_to_waypoint(self, desired_waypoint: str) -> int:
        print(f"Moving from waypoint {self.current_waypoint} to {desired_waypoint}")
        # If we want to go to the next (same) waypoint, we loop around the list once
        if desired_waypoint == self.current_waypoint:
            return len(self.pattern)

        moved = 0
        while self.current_waypoint != desired_waypoint:
            moved += 1
            self.cur_idx += 1
            if self.cur_idx >= len(self.pattern):
                self.cur_idx = 0
        return moved


def _solve_part_one(input_file: Path) -> int:
    with open(input_file, "r", encoding="utf-8") as f:
        content = f.read().strip()

    robot = Robot()
    sum_moves = 0
    for ch in content:
        num_moves = robot.move_to_waypoint(ch)
        print(f"This move took {num_moves} steps")
        sum_moves += num_moves
    return sum_moves


def _solve_part_two(input_file: Path) -> int:
    with open(input_file, "r", encoding="utf-8") as f:
        content = f.read().strip()

    robot = Robot()
    moved = 0


def main():
    parser = ArgumentParser("AoC - Day 2")
    parser.add_argument("-i", "--input-file", type=Path, help="Path to input file", required=True)
    args = parser.parse_args()

    print(_solve_part_one(args.input_file))
    print(_solve_part_two(args.input_file))


if __name__ == "__main__":
    main()
