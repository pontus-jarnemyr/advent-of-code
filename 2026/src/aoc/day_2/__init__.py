import typer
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
    return figure_it_out(content)[1]


def figure_it_out(asdf: str) -> tuple[str, int]:
    """Returns the sorted waypoints and total distance traveled for given input."""
    # Starting at 'r',
    # grouping identical colors first takes 6-step full laps when available.
    # Ordering distinct groups backwards maximizes the jump distance
    # (5, 4, 3, 2, or 1 step forward)
    # whenever the robot must switch to a new color.
    sort_key = {'r': 1, 'v': 2, 'b': 3, 'g': 4, 'y': 5, 'o': 6}
    sort_prog = ''.join(sorted(asdf, key=lambda c: sort_key[c]))
    robot = Robot()
    sum_moves = 0
    for wpt in sort_prog:
        sum_moves += robot.move_to_waypoint(wpt)
    return sort_prog, sum_moves
